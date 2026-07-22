import os
import requests
from azure_graph import get_graph_token

SHAREPOINT_SITE_ID = os.getenv("SHAREPOINT_SITE_ID")
EMPLOYEE_DOCS_DRIVE_ID = os.getenv("EMPLOYEE_DOCS_DRIVE_ID")
INACTIVE_DOCS_DRIVE_ID = os.getenv("INACTIVE_DOCS_DRIVE_ID") # Required for offboarding move

def create_employee_folder(first_name, last_name):
    if not EMPLOYEE_DOCS_DRIVE_ID:
        print("SharePoint Configuration Missing: EMPLOYEE_DOCS_DRIVE_ID is not set.")
        return None

    token = get_graph_token()
    folder_name = f"{last_name}, {first_name}"
    headers = {"Authorization": f"Bearer {token}", "Content-Type": "application/json"}
    
    # 1. Create Main Folder
    url = f"https://graph.microsoft.com/v1.0/drives/{EMPLOYEE_DOCS_DRIVE_ID}/root/children"
    payload = {"name": folder_name, "folder": {}, "@microsoft.graph.conflictBehavior": "fail"}

    try:
        resp = requests.post(url, headers=headers, json=payload)
        if resp.status_code == 409: return "Exists"
        resp.raise_for_status()
        folder_id = resp.json().get("id")

        # 2. Create Sub-folders (Interview Forms, Agreements, Write-ups)
        subfolders = ["Interview Forms", "Agreements", "Write-ups"]
        for sub in subfolders:
            requests.post(f"https://graph.microsoft.com/v1.0/drives/{EMPLOYEE_DOCS_DRIVE_ID}/items/{folder_id}/children", 
                          headers=headers, json={"name": sub, "folder": {}})

        return resp.json().get("webUrl")
    except Exception as e:
        print(f"SharePoint folder creation failed: {e}")
        return None

def move_employee_folder_to_inactive(first_name, last_name):
    """
    Moves the folder from the active drive to the inactive drive (or an 'Inactive' subfolder).
    """
    if not EMPLOYEE_DOCS_DRIVE_ID or not INACTIVE_DOCS_DRIVE_ID:
        return False

    token = get_graph_token()
    headers = {"Authorization": f"Bearer {token}", "Content-Type": "application/json"}
    folder_name = f"{last_name}, {first_name}"

    try:
        # Find original folder ID
        search_url = f"https://graph.microsoft.com/v1.0/drives/{EMPLOYEE_DOCS_DRIVE_ID}/root://{folder_name}"
        folder_data = requests.get(search_url, headers=headers).json()
        folder_id = folder_data.get('id')

        if not folder_id: return False

        # Move/Patch logic (Microsoft Graph requires a specific parentReference to move across locations)
        move_url = f"https://graph.microsoft.com/v1.0/drives/{EMPLOYEE_DOCS_DRIVE_ID}/items/{folder_id}"
        payload = {"parentReference": {"driveId": INACTIVE_DOCS_DRIVE_ID}}
        
        resp = requests.patch(move_url, headers=headers, json=payload)
        resp.raise_for_status()
        return True
    except Exception as e:
        print(f"SharePoint move failed: {e}")
        return False