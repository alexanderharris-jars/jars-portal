import os
import requests
import json
from dotenv import load_dotenv

load_dotenv()

CLICKUP_API_KEY = os.getenv("CLICKUP_API_KEY")
ONBOARDING_LIST_ID = os.getenv("CLICKUP_ONBOARDING_LIST_ID", "").strip()
OFFBOARDING_LIST_ID = os.getenv("CLICKUP_OFFBOARDING_LIST_ID", "").strip()
BASE_URL = "https://api.clickup.com/api/v2"

def get_headers():
    return {
        "Authorization": CLICKUP_API_KEY,
        "Content-Type": "application/json"
    }

def set_custom_field(task_id, field_id, value):
    """
    Sets a custom field value (e.g., Department) for a specific task.
    """
    url = f"{BASE_URL}/task/{task_id}/field/{field_id}"
    # For dropdowns or labels, ClickUp often expects the UUID of the option,
    # but for text/short text, it takes the string. Adjust based on field type.
    payload = {"value": value}
    try:
        resp = requests.post(url, headers=get_headers(), json=payload)
        return resp.status_code in [200, 204]
    except Exception as e:
        print(f"Failed to set custom field: {e}")
        return False

def create_clickup_task(list_id, name, description='', assignees=None, priority=None, custom_fields=None):
    """
    Core task creation logic with custom field support.
    """
    if not CLICKUP_API_KEY:
        print("ClickUp API Key missing.")
        return None

    url = f"{BASE_URL}/list/{list_id}/task"
    payload = {
        "name": name,
        "description": description
    }
    
    if assignees: payload["assignees"] = assignees
    if priority: payload["priority"] = priority

    try:
        resp = requests.post(url, headers=get_headers(), json=payload)
        if resp.status_code in [200, 201]:
            task_id = resp.json().get("id")
            # If custom fields are provided as a dict {field_id: value}
            if custom_fields and task_id:
                for fid, val in custom_fields.items():
                    set_custom_field(task_id, fid, val)
            return task_id
        else:
            print(f"Failed to create ClickUp task: {resp.text}")
            return None
    except Exception as e:
        print(f"ClickUp API Error: {e}")
        return None

def trigger_workflow_tasks(action_type, employee_data, upn, role_id=None, dept_id=None, platform_id=None):
    from db import get_db_connection
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    
    # Fetch specific Platform Department mapping
    DEPT_FIELD_ID = os.getenv("CLICKUP_DEPARTMENT_FIELD_ID")
    
    platforms_to_process = []
    if platform_id:
        cursor.execute("""
            SELECT p.*, d.name as owner_dept, d.clickup_option_id 
            FROM platforms p 
            LEFT JOIN departments d ON p.department_id = d.id 
            WHERE p.id = %s
        """, (platform_id,))
        platforms_to_process = cursor.fetchall()
    elif role_id:
        cursor.execute("""
            SELECT p.*, d.name as owner_dept, d.clickup_option_id 
            FROM platforms p
            JOIN role_platform_mapping m ON p.id = m.platform_id
            LEFT JOIN departments d ON p.department_id = d.id
            WHERE m.role_id = %s
        """, (role_id,))
        platforms_to_process = cursor.fetchall()

    created_ids = []
    default_list = OFFBOARDING_LIST_ID if action_type == 'offboard' else ONBOARDING_LIST_ID

    # 1. Create separate tasks for each platform
    for p in platforms_to_process:
        verb = "Provision" if action_type in ['onboard', 'provision'] else "Revoke"
        name = f"{verb} {p['name']} Access: {employee_data.get('firstName')} {employee_data.get('lastName')} ({upn})"
        desc = (f"Action required for {p['name']}.\n\n"
                f"User: {employee_data.get('firstName')} {employee_data.get('lastName')}\n"
                f"UPN: {upn}\n"
                f"Job Title: {employee_data.get('jobTitle')}\n"
                f"Primary Department: {employee_data.get('department')}")
        
        c_fields = {}
        if DEPT_FIELD_ID and p.get('clickup_option_id'):
            c_fields[DEPT_FIELD_ID] = p['clickup_option_id']
            
        tid = create_clickup_task(default_list, name, desc, custom_fields=c_fields)
        if tid: created_ids.append(tid)

    # 2. Process General Templates (Fingerprints, Hardware, etc.)
    cursor.execute("CREATE TABLE IF NOT EXISTS task_template_roles (template_id INT NOT NULL, role_id INT NOT NULL, PRIMARY KEY (template_id, role_id))")
    query = """
        SELECT t.* FROM task_templates t
        LEFT JOIN task_template_roles tr ON t.id = tr.template_id
        WHERE t.action_type = %s 
        AND (t.condition_state IS NULL OR t.condition_state = %s)
        AND (t.condition_department_id IS NULL OR t.condition_department_id <=> %s)
        AND t.condition_platform_id IS NULL
        AND (
            (t.condition_role_id IS NULL AND tr.role_id IS NULL)
            OR t.condition_role_id <=> %s
            OR tr.role_id = %s
        )
        GROUP BY t.id
    """
    cursor.execute(query, (action_type, employee_data.get('state'), dept_id, role_id, role_id))
    templates = cursor.fetchall()
    
    for t in templates:
        list_id = t['clickup_list_id'] or default_list
        name = f"{t['task_name']}: {employee_data.get('firstName')} {employee_data.get('lastName')} ({upn})"
        desc = f"{t['task_description']}\n\nUPN: {upn}\nDept: {employee_data.get('department')}"
        
        tid = create_clickup_task(list_id, name, desc)
        if tid: created_ids.append(tid)
            
    cursor.close()
    conn.close()
    return created_ids