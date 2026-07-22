import os
from flask import Flask, jsonify, request
from flask_cors import CORS
from dotenv import load_dotenv
# Load environment variables before any local imports that use them
load_dotenv()

from auth_middleware import require_auth
from db import get_db_connection
import json
from azure_graph import create_ad_user
from email_utils import send_welcome_email
from sharepoint_utils import create_employee_folder
from ai_utils import generate_sql_from_query

app = Flask(__name__)

@app.route('/api/task-templates/roles', methods=['GET', 'OPTIONS'])
def get_all_task_roles():
    if request.method == 'OPTIONS': return jsonify({'status': 'ok'}), 200
    @require_auth
    def handle():
        conn = get_db_connection()
        if not conn: return jsonify({'error': 'DB fail'}), 500
        try:
            cursor = conn.cursor(dictionary=True)
            cursor.execute('CREATE TABLE IF NOT EXISTS task_template_roles (template_id INT NOT NULL, role_id INT NOT NULL, PRIMARY KEY (template_id, role_id))')
            cursor.execute('SELECT template_id, role_id FROM task_template_roles')
            return jsonify(cursor.fetchall())
        except Exception as e: return jsonify({'error': str(e)}), 500
        finally: cursor.close(); conn.close()
    return handle()

@app.route('/api/task-templates/<int:template_id>/roles', methods=['POST', 'OPTIONS'])
def update_task_roles(template_id):
    if request.method == 'OPTIONS': return jsonify({'status': 'ok'}), 200
    @require_auth
    def handle():
        conn = get_db_connection()
        try:
            cursor = conn.cursor()
            cursor.execute('CREATE TABLE IF NOT EXISTS task_template_roles (template_id INT NOT NULL, role_id INT NOT NULL, PRIMARY KEY (template_id, role_id))')
            role_ids = request.json.get('role_ids', [])
            cursor.execute('DELETE FROM task_template_roles WHERE template_id = %s', (template_id,))
            if role_ids:
                cursor.executemany('INSERT INTO task_template_roles (template_id, role_id) VALUES (%s, %s)', [(template_id, r) for r in role_ids])
            conn.commit()
            return jsonify({'status': 'success'})
        finally: cursor.close(); conn.close()
    return handle()


@app.route('/api/login', methods=['POST'])
@app.route('/login', methods=['POST'])
def login():
    import traceback
    try:
        import bcrypt
        import jwt as pyjwt
        import datetime
    except ImportError as e:
        print(f"IMPORT ERROR: {e}. Make sure to run 'pip install bcrypt'")
        return jsonify({"error": f"Server misconfiguration: {e}"}), 500

    data = request.json or {}
    email = data.get('email')
    password = data.get('password')
    
    if not email or not password:
        return jsonify({"error": "Missing email or password"}), 400

    conn = get_db_connection()
    if not conn: return jsonify({"error": "DB Connection failed"}), 500
    
    try:
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT * FROM portal_admins WHERE email = %s AND is_active = 1", (email,))
        admin = cursor.fetchone()
        
        if admin and bcrypt.checkpw(str(password).encode('utf-8'), admin['password_hash'].encode('utf-8')):
            secret = os.getenv("JWT_SECRET")
            if not secret:
                print("ERROR: Server is missing JWT_SECRET in environment variables.")
                return jsonify({"error": "Server missing JWT_SECRET"}), 500
                
            token_payload = {
                "sub": admin['id'],
                "email": admin['email'],
                "upn": admin['email'],
                "name": admin['name'],
                "role": admin['access_level'],
                "exp": datetime.datetime.utcnow() + datetime.timedelta(hours=24)
            }
            token = pyjwt.encode(token_payload, secret, algorithm="HS256")
            
            return jsonify({
                "token": token,
                "user": {
                    "id": admin['id'],
                    "email": admin['email'],
                    "name": admin['name'],
                    "role": admin['access_level']
                }
            })
        else:
            return jsonify({"error": "Invalid email or password"}), 401
    except Exception as e:
        print("\n--- LOGIN ROUTE EXCEPTION ---")
        traceback.print_exc()
        print("-----------------------------\n")
        return jsonify({"error": str(e)}), 500
    finally:
        if conn:
            cursor.close()
            conn.close()

# Enable CORS for the Next.js frontend
CORS(app, resources={r"/api/*": {"origins": "*"}})

@app.route('/api/health', methods=['GET'])
def health_check():
    return jsonify({"status": "healthy", "service": "JARS Portal API"}), 200

@app.route('/api/protected-route-example', methods=['GET'])
@require_auth
def protected_route():
    user_info = request.user
    requester_name = user_info.get("name")
    requester_upn = user_info.get("upn") or user_info.get("preferred_username")
    
    return jsonify({
        "message": "Access granted to protected resource.",
        "requester": {
            "name": requester_name,
            "upn": requester_upn
        }
    }), 200

@app.route('/api/onboard', methods=['POST'])
@require_auth
def onboard_employee():
    data = request.get_json()
    user_info = request.user
    requester_name = user_info.get("name", "Unknown")
    requester_upn = user_info.get("upn") or user_info.get("preferred_username", "Unknown")

    conn = get_db_connection()
    if not conn:
        return jsonify({"error": "Database connection failed"}), 500

    try:
        cursor = conn.cursor()
        
        cursor.execute(
            "INSERT INTO employees (given_name, surname, personal_email, personal_phone, has_fa_card, fa_card_date) VALUES (%s, %s, %s, %s, %s, %s)",
            (data.get('firstName'), data.get('lastName'), data.get('personalEmail'), data.get('phone'), bool(data.get('hasFaCard')), data.get('faCardDate') or None)
        )
        employee_id = cursor.lastrowid
        
        cursor.execute(
            "INSERT INTO employment_details (employee_id, state, office, department, job_title, start_date, role_id, department_id) VALUES (%s, %s, %s, %s, %s, %s, %s, %s)",
            (employee_id, data.get('state'), data.get('office'), data.get('department'), data.get('jobTitle'), data.get('startDate') or None, data.get('roleId') or None, data.get('departmentId') or None)
        )
        
        cursor.execute(
            "INSERT INTO form_submissions (employee_id, requester_name, requester_upn, action_type, raw_payload) VALUES (%s, %s, %s, %s, %s)",
            (employee_id, requester_name, requester_upn, 'onboard', json.dumps(data))
        )
        
        try:
            ad_response, generated_upn = create_ad_user(data)
            if generated_upn:
                send_welcome_email(data, generated_upn)
                create_employee_folder(data.get('firstName'), data.get('lastName'))
                from clickup_utils import trigger_workflow_tasks
                trigger_workflow_tasks('onboard', data, generated_upn, role_id=data.get('roleId'), dept_id=data.get('departmentId'))
            cursor.execute(
                "UPDATE employees SET user_principal_name = %s WHERE id = %s",
                (generated_upn, employee_id)
            )
        except Exception as ad_err:
            print(f"AD Creation failed: {ad_err}")
            generated_upn = None

        conn.commit()
        return jsonify({
            "message": "Onboard successful",
            "employee_id": employee_id,
            "upn": generated_upn,
            "ad_status": "Success" if generated_upn else "Failed"
        }), 201
    except Exception as e:
        if conn: conn.rollback()
        return jsonify({"error": str(e)}), 500
    finally:
        if conn:
            cursor.close()
            conn.close()

@app.route('/api/platforms', methods=['GET', 'POST'])
@require_auth
def manage_platforms():
    conn = get_db_connection()
    if not conn: return jsonify({"error": "DB Connection failed"}), 500
    try:
        cursor = conn.cursor(dictionary=True)
        if request.method == 'GET':
            cursor.execute("SELECT p.*, d.name as department_name FROM platforms p LEFT JOIN departments d ON p.department_id = d.id ORDER BY p.name")
            res = cursor.fetchall()
        else:
            data = request.json
            cursor.execute("INSERT INTO platforms (name, description, department_id) VALUES (%s, %s, %s)", (data['name'], data.get('description'), data.get('department_id')))
            conn.commit()
            res = {"id": cursor.lastrowid}
        return jsonify(res)
    except Exception as e:
        if conn: conn.rollback()
        return jsonify({"error": str(e)}), 500
    finally:
        if conn:
            cursor.close()
            conn.close()

@app.route('/api/platforms/<int:platform_id>', methods=['PUT', 'DELETE', 'OPTIONS'])
def platform_detail_route(platform_id):
    if request.method == 'OPTIONS':
        return jsonify({"status": "ok"}), 200
    
    @require_auth
    def handle_platform_detail():
        conn = get_db_connection()
        if not conn: return jsonify({"error": "DB Connection failed"}), 500
        try:
            cursor = conn.cursor()
            if request.method == 'PUT':
                data = request.json
                cursor.execute("UPDATE platforms SET name = %s, description = %s, department_id = %s WHERE id = %s", 
                               (data['name'], data.get('description'), data.get('department_id'), platform_id))
            elif request.method == 'DELETE':
                cursor.execute("DELETE FROM role_platform_mapping WHERE platform_id = %s", (platform_id,))
                cursor.execute("DELETE FROM task_templates WHERE condition_platform_id = %s", (platform_id,))
                cursor.execute("DELETE FROM platforms WHERE id = %s", (platform_id,))
            
            conn.commit()
            return jsonify({"status": "success"})
        except Exception as e:
            if conn: conn.rollback()
            return jsonify({"error": str(e)}), 500
        finally:
            if conn: cursor.close(); conn.close()
            
    return handle_platform_detail()

@app.route('/api/role-mappings/<int:role_id>/<int:platform_id>', methods=['DELETE', 'OPTIONS'])
def delete_role_mapping_route(role_id, platform_id):
    if request.method == 'OPTIONS': return jsonify({"status": "ok"}), 200
    
    @require_auth
    def handle_delete_mapping():
        conn = get_db_connection()
        if not conn: return jsonify({"error": "DB Connection failed"}), 500
        try:
            cursor = conn.cursor()
            cursor.execute("DELETE FROM role_platform_mapping WHERE role_id = %s AND platform_id = %s", (role_id, platform_id))
            conn.commit()
            return jsonify({"status": "success"})
        except Exception as e:
            if conn: conn.rollback()
            return jsonify({"error": str(e)}), 500
        finally:
            if conn: cursor.close(); conn.close()
            
    return handle_delete_mapping()

@app.route('/api/roles', methods=['GET', 'POST'])
@require_auth
def manage_roles():
    conn = get_db_connection()
    if not conn: return jsonify({"error": "DB Connection failed"}), 500
    try:
        cursor = conn.cursor(dictionary=True)
        if request.method == 'GET':
            cursor.execute("""
                SELECT r.*, d.name as department_name 
                FROM roles r 
                LEFT JOIN departments d ON r.department_id = d.id 
                ORDER BY r.role_name
            """)
            res = cursor.fetchall()
        else:
            data = request.json
            cursor.execute("INSERT INTO roles (role_name, department_id, state) VALUES (%s, %s, %s)", 
                           (data['role_name'], data.get('department_id'), data.get('state', 'AZ')))
            conn.commit()
            res = {"id": cursor.lastrowid}
        return jsonify(res)
    except Exception as e:
        if conn: conn.rollback()
        return jsonify({"error": str(e)}), 500
    finally:
        if conn: cursor.close(); conn.close()

@app.route('/api/roles/<int:role_id>', methods=['PUT', 'DELETE'])
@require_auth
def update_delete_role(role_id):
    conn = get_db_connection()
    if not conn: return jsonify({"error": "DB Connection failed"}), 500
    try:
        cursor = conn.cursor()
        if request.method == 'DELETE':
            cursor.execute("DELETE FROM roles WHERE id = %s", (role_id,))
        else:
            data = request.json
            cursor.execute("UPDATE roles SET role_name = %s, department = %s, department_id = %s, state = %s WHERE id = %s", 
                           (data['role_name'], data.get('department'), data.get('department_id'), data.get('state'), role_id))
        conn.commit()
        return jsonify({"status": "success"})
    except Exception as e:
        if conn: conn.rollback()
        return jsonify({"error": str(e)}), 500
    finally:
        if conn: cursor.close(); conn.close()

@app.route('/api/role-mappings/<int:role_id>', methods=['GET', 'POST'])
@require_auth
def manage_mappings(role_id):
    conn = get_db_connection()
    if not conn: return jsonify({"error": "DB Connection failed"}), 500
    try:
        cursor = conn.cursor(dictionary=True)
        if request.method == 'GET':
            cursor.execute("""
                SELECT p.id as platform_id, p.name, m.provisioning_action 
                FROM role_platform_mapping m 
                JOIN platforms p ON m.platform_id = p.id 
                WHERE m.role_id = %s
            """, (role_id,))
            res = cursor.fetchall()
        else:
            data = request.json
            cursor.execute("INSERT INTO role_platform_mapping (role_id, platform_id, provisioning_action) VALUES (%s, %s, %s)", 
                           (role_id, data['platform_id'], data.get('provisioning_action', 'automatic')))
            conn.commit()
            res = {"status": "success"}
        return jsonify(res)
    except Exception as e:
        if conn: conn.rollback()
        return jsonify({"error": str(e)}), 500
    finally:
        if conn:
            cursor.close()
            conn.close()

@app.route('/api/platform-mappings/<int:platform_id>', methods=['GET', 'POST', 'OPTIONS'])
def manage_platform_roles(platform_id):
    if request.method == 'OPTIONS': return jsonify({"status": "ok"}), 200
    
    @require_auth
    def handle_platform_mappings():
        conn = get_db_connection()
        if not conn: return jsonify({"error": "DB Connection failed"}), 500
        try:
            cursor = conn.cursor(dictionary=True)
            if request.method == 'GET':
                cursor.execute("""
                    SELECT r.id as role_id, r.role_name, m.provisioning_action 
                    FROM role_platform_mapping m 
                    JOIN roles r ON m.role_id = r.id 
                    WHERE m.platform_id = %s
                """, (platform_id,))
                res = cursor.fetchall()
                return jsonify(res)
            else:
                data = request.json
                role_ids = data.get('role_ids', [])
                cursor.execute("DELETE FROM role_platform_mapping WHERE platform_id = %s", (platform_id,))
                if role_ids:
                    values = [(rid, platform_id, 'automatic') for rid in role_ids]
                    cursor.executemany("INSERT INTO role_platform_mapping (role_id, platform_id, provisioning_action) VALUES (%s, %s, %s)", values)
                conn.commit()
                return jsonify({"status": "success"})
        except Exception as e:
            if conn: conn.rollback()
            return jsonify({"error": str(e)}), 500
        finally:
            if conn:
                cursor.close()
                conn.close()
                
    return handle_platform_mappings()

@app.route('/api/role-change-delta', methods=['GET'])
@require_auth
def get_role_delta():
    current_role_id = request.args.get('current_role_id')
    new_role_id = request.args.get('new_role_id')

    if not new_role_id: return jsonify({"error": "new_role_id is required"}), 400

    conn = get_db_connection()
    if not conn: return jsonify({"error": "DB Connection failed"}), 500
    try:
        cursor = conn.cursor(dictionary=True)
        
        def get_platforms(rid):
            if not rid: return set()
            cursor.execute("SELECT platform_id, name FROM role_platform_mapping m JOIN platforms p ON m.platform_id = p.id WHERE role_id = %s", (rid,))
            return { (row['platform_id'], row['name']) for row in cursor.fetchall() }

        current_set = get_platforms(current_role_id)
        new_set = get_platforms(new_role_id)

        to_add = [ {"id": p[0], "name": p[1]} for p in (new_set - current_set) ]
        to_remove = [ {"id": p[0], "name": p[1]} for p in (current_set - new_set) ]
        to_keep = [ {"id": p[0], "name": p[1]} for p in (current_set & new_set) ]

        return jsonify({"add": to_add, "remove": to_remove, "keep": to_keep})
    except Exception as e:
        return jsonify({"error": str(e)}), 500
    finally:
        if conn:
            cursor.close()
            conn.close()

@app.route('/api/employees', methods=['GET'])
@require_auth
def get_employees():
    conn = get_db_connection()
    if not conn: return jsonify({"error": "DB Connection failed"}), 500
    try:
        active_param = request.args.get('active', '1')
        cursor = conn.cursor(dictionary=True)
        
        query = """
            SELECT e.id, e.given_name, e.surname, e.user_principal_name, e.is_active, 
                   ed.job_title, ed.role_id, ed.department, ed.state
            FROM employees e
            JOIN employment_details ed ON e.id = ed.employee_id
        """
        
        if active_param == 'all':
            cursor.execute(query)
        else:
            query += " WHERE e.is_active = %s"
            cursor.execute(query, (active_param,))

        res = cursor.fetchall()
        return jsonify(res)
    except Exception as e:
        return jsonify({"error": str(e)}), 500
    finally:
        if conn:
            cursor.close()
            conn.close()

@app.route('/api/employee-platforms/<int:employee_id>', methods=['GET'])
@require_auth
def get_employee_platforms(employee_id):
    conn = get_db_connection()
    if not conn: return jsonify({"error": "DB Connection failed"}), 500
    try:
        cursor = conn.cursor(dictionary=True)
        cursor.execute("""
            SELECT p.id, p.name FROM platforms p
            JOIN role_platform_mapping m ON p.id = m.platform_id
            JOIN employment_details ed ON m.role_id = ed.role_id
            WHERE ed.employee_id = %s
        """, (employee_id,))
        res = cursor.fetchall()
        return jsonify(res)
    except Exception as e:
        return jsonify({"error": str(e)}), 500
    finally:
        if conn:
            cursor.close()
            conn.close()

@app.route('/api/offboard', methods=['POST'])
@require_auth
def offboard_employee():
    data = request.json
    employee_id = data.get('employee_id')
    
    conn = get_db_connection()
    if not conn: return jsonify({"error": "DB Connection failed"}), 500
    try:
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT user_principal_name FROM employees WHERE id = %s", (employee_id,))
        emp = cursor.fetchone()
        if emp and emp['user_principal_name']:
            from azure_graph import delete_ad_user
            delete_ad_user(emp['user_principal_name'])
            
        # Handle SharePoint folder move
        cursor.execute("SELECT given_name, surname FROM employees WHERE id = %s", (employee_id,))
        name_data = cursor.fetchone()
        if name_data:
            from sharepoint_utils import move_employee_folder_to_inactive
            move_employee_folder_to_inactive(name_data['given_name'], name_data['surname'])

        cursor.execute("UPDATE employees SET is_active = 0 WHERE id = %s", (employee_id,))
        
        # Fetch additional details for ClickUp task triggering
        cursor.execute(
            "SELECT e.given_name, e.surname, ed.state, ed.role_id, ed.department_id, ed.department, ed.job_title "
            "FROM employees e JOIN employment_details ed ON e.id = ed.employee_id WHERE e.id = %s",
            (employee_id,)
        )
        full_data = cursor.fetchone()
        if full_data:
            from clickup_utils import trigger_workflow_tasks
            # Map DB fields to the format expected by trigger_workflow_tasks
            employee_data = {
                'firstName': full_data['given_name'],
                'lastName': full_data['surname'],
                'state': full_data['state'],
                'department': full_data['department'],
                'jobTitle': full_data['job_title']
            }
            trigger_workflow_tasks('offboard', employee_data, emp['user_principal_name'], role_id=full_data['role_id'], dept_id=full_data.get('department_id'))

        user_info = request.user
        cursor.execute(
            "INSERT INTO form_submissions (employee_id, requester_name, requester_upn, action_type, raw_payload) VALUES (%s, %s, %s, %s, %s)",
            (employee_id, user_info.get("name"), user_info.get("upn"), 'offboard', json.dumps(data))
        )
        conn.commit()
        return jsonify({"status": "success", "message": "Employee offboarded and Azure account deleted."})
    except Exception as e:
        if conn: conn.rollback()
        return jsonify({"error": str(e)}), 500
    finally:
        if conn:
            cursor.close()
            conn.close()

@app.route('/api/update-role', methods=['POST'])
@require_auth
def update_employee_role():
    data = request.json
    employee_id = data.get('employee_id')
    new_role_id = data.get('role_id')
    new_job_title = data.get('job_title')

    conn = get_db_connection()
    if not conn: return jsonify({"error": "DB Connection failed"}), 500
    try:
        cursor = conn.cursor(dictionary=True)
        
        # 1. Get old role and employee info
        cursor.execute("""
            SELECT e.given_name, e.surname, e.user_principal_name, ed.role_id, ed.department, ed.state 
            FROM employees e JOIN employment_details ed ON e.id = ed.employee_id WHERE e.id = %s
        """, (employee_id,))
        old_info = cursor.fetchone()

        # Fetch new department info. We check both 'department' (string/ID) and 'department_id' if it exists.
        # This handles cases where the role might be missing a department assignment.
        cursor.execute("SELECT * FROM roles WHERE id = %s", (new_role_id,))
        role_data = cursor.fetchone()
        
        # Preference: 1. Role's department, 2. Role's department_id, 3. Keep existing department
        raw_dept = role_data.get('department') or role_data.get('department_id') or old_info.get('department')

        # Resolve Department Name: If it's a numeric ID, fetch the actual name string
        new_dept = raw_dept
        if raw_dept and str(raw_dept).isdigit():
            cursor.execute("SELECT name FROM departments WHERE id = %s", (raw_dept,))
            dept_row = cursor.fetchone()
            if dept_row:
                new_dept = dept_row['name']

        # 2. Update local database
        cursor.execute(
            "UPDATE employment_details SET role_id = %s, job_title = %s, department = %s WHERE employee_id = %s",
            (new_role_id, new_job_title, new_dept, employee_id)
        )

        # 3. Update Microsoft Entra ID (Azure AD)
        if old_info['user_principal_name']:
            try:
                from azure_graph import update_ad_user
                ad_payload = {"jobTitle": new_job_title}
                
                # Only include department if we actually have a value to avoid 400 errors
                if new_dept:
                    ad_payload["department"] = str(new_dept)
                
                print(f"DEBUG: Updating Microsoft for {old_info['user_principal_name']} with payload: {ad_payload}")
                update_ad_user(old_info['user_principal_name'], ad_payload)
            except Exception as ad_err:
                print(f"DEBUG: Microsoft Update Failed: {ad_err}")
        
        # 3. Calculate Platform Delta
        def get_platforms(rid):
            if not rid: return set()
            cursor.execute("SELECT platform_id FROM role_platform_mapping WHERE role_id = %s", (rid,))
            return { row['platform_id'] for row in cursor.fetchall() }

        old_platforms = get_platforms(old_info['role_id'])
        new_platforms = get_platforms(new_role_id)

        to_add = new_platforms - old_platforms
        to_remove = old_platforms - new_platforms

        from clickup_utils import trigger_workflow_tasks
        emp_data = {
            'firstName': old_info['given_name'],
            'lastName': old_info['surname'],
            'state': old_info['state'],
            'department': old_info['department'],
            'jobTitle': new_job_title
        }

        # 4. Trigger ClickUp Tasks for changes
        for pid in to_add:
            trigger_workflow_tasks('provision', emp_data, old_info['user_principal_name'], role_id=new_role_id, platform_id=pid)
        for pid in to_remove:
            trigger_workflow_tasks('deprovision', emp_data, old_info['user_principal_name'], role_id=old_info['role_id'], platform_id=pid)

        conn.commit()
        return jsonify({"status": "success", "added": list(to_add), "removed": list(to_remove)})
    except Exception as e:
        if conn: conn.rollback()
        return jsonify({"error": str(e)}), 500
    finally:
        if conn:
            cursor.close()
            conn.close()

@app.route('/api/locations', methods=['GET', 'POST'])
@require_auth
def manage_locations():
    conn = get_db_connection()
    if not conn: return jsonify({"error": "DB Connection failed"}), 500
    try:
        cursor = conn.cursor(dictionary=True)
        if request.method == 'GET':
            cursor.execute("SELECT * FROM locations ORDER BY name")
            res = cursor.fetchall()
        else:
            data = request.json
            cursor.execute("INSERT INTO locations (name, state) VALUES (%s, %s)", (data['name'], data.get('state', 'AZ')))
            conn.commit()
            res = {"id": cursor.lastrowid}
        return jsonify(res)
    except Exception as e:
        if conn: conn.rollback()
        return jsonify({"error": str(e)}), 500
    finally:
        if conn:
            cursor.close()
            conn.close()

@app.route('/api/locations/<int:loc_id>', methods=['PUT', 'DELETE'])
@require_auth
def update_delete_location(loc_id):
    conn = get_db_connection()
    if not conn: return jsonify({"error": "DB Connection failed"}), 500
    try:
        cursor = conn.cursor()
        if request.method == 'DELETE':
            cursor.execute("DELETE FROM locations WHERE id = %s", (loc_id,))
        else:
            data = request.json
            cursor.execute("UPDATE locations SET name = %s, state = %s WHERE id = %s", (data['name'], data['state'], loc_id))
        conn.commit()
        return jsonify({"status": "success"})
    except Exception as e:
        if conn: conn.rollback()
        return jsonify({"error": str(e)}), 500
    finally:
        if conn: cursor.close(); conn.close()

@app.route('/api/departments', methods=['GET', 'POST'])
@require_auth
def manage_departments():
    conn = get_db_connection()
    if not conn: return jsonify({"error": "DB Connection failed"}), 500
    try:
        cursor = conn.cursor(dictionary=True)
        if request.method == 'GET':
            cursor.execute("SELECT * FROM departments ORDER BY name")
            res = cursor.fetchall()
        else:
            data = request.json
            cursor.execute("INSERT INTO departments (name) VALUES (%s)", (data['name'],))
            conn.commit()
            res = {"id": cursor.lastrowid}
        return jsonify(res)
    except Exception as e:
        if conn: conn.rollback()
        return jsonify({"error": str(e)}), 500
    finally:
        if conn:
            cursor.close()
            conn.close()

@app.route('/api/departments/<int:dept_id>', methods=['PUT', 'DELETE'])
@require_auth
def update_delete_department(dept_id):
    conn = get_db_connection()
    if not conn: return jsonify({"error": "DB Connection failed"}), 500
    try:
        cursor = conn.cursor()
        if request.method == 'DELETE':
            cursor.execute("DELETE FROM departments WHERE id = %s", (dept_id,))
        else:
            data = request.json
            cursor.execute("UPDATE departments SET name = %s WHERE id = %s", (data['name'], dept_id))
        conn.commit()
        return jsonify({"status": "success"})
    except Exception as e:
        if conn: conn.rollback()
        return jsonify({"error": str(e)}), 500
    finally:
        if conn: cursor.close(); conn.close()

@app.route('/api/task-templates', methods=['GET', 'POST'])
@require_auth
def manage_task_templates():
    conn = get_db_connection()
    if not conn: return jsonify({"error": "DB Connection failed"}), 500
    try:
        cursor = conn.cursor(dictionary=True)
        if request.method == 'GET':
            cursor.execute("SELECT * FROM task_templates")
            res = cursor.fetchall()
        else:
            data = request.json
            
            def nullify(val):
                return None if val == "" else val

            cursor.execute("""
                INSERT INTO task_templates 
                (action_type, task_name, task_description, condition_state, condition_department_id, condition_role_id, condition_platform_id, clickup_list_id)
                VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
            """, (
                data.get('action_type'),
                data.get('task_name'),
                nullify(data.get('task_description')),
                nullify(data.get('condition_state')),
                nullify(data.get('condition_department_id')),
                nullify(data.get('condition_role_id')),
                nullify(data.get('condition_platform_id')),
                nullify(data.get('clickup_list_id'))
            ))
            conn.commit()
            res = {"id": cursor.lastrowid}
        return jsonify(res)
    except Exception as e:
        if conn: conn.rollback()
        return jsonify({"error": str(e)}), 500
    finally:
        if conn:
            cursor.close()
            conn.close()

@app.route('/api/task-templates/<int:template_id>', methods=['PUT'])
@require_auth
def update_task_template(template_id):
    conn = get_db_connection()
    if not conn: return jsonify({"error": "DB Connection failed"}), 500
    try:
        data = request.json
        cursor = conn.cursor()
        cursor.execute("""
            UPDATE task_templates 
            SET action_type = %s, task_name = %s, task_description = %s, 
                condition_state = %s, condition_department_id = %s, 
                condition_role_id = %s, condition_platform_id = %s, clickup_list_id = %s
            WHERE id = %s
        """, (data['action_type'], data['task_name'], data.get('task_description'), 
               data.get('condition_state'), data.get('condition_department_id'), 
               data.get('condition_role_id'), data.get('condition_platform_id'), data.get('clickup_list_id'), template_id))
        conn.commit()
        return jsonify({"status": "updated"})
    except Exception as e:
        if conn: conn.rollback()
        return jsonify({"error": str(e)}), 500
    finally:
        if conn:
            cursor.close()
            conn.close()

@app.route('/api/task-templates/<int:template_id>', methods=['DELETE'])
@require_auth
def delete_task_template(template_id):
    conn = get_db_connection()
    if not conn: return jsonify({"error": "DB Connection failed"}), 500
    try:
        cursor = conn.cursor()
        cursor.execute("DELETE FROM task_templates WHERE id = %s", (template_id,))
        conn.commit()
        return jsonify({"status": "deleted"})
    except Exception as e:
        if conn: conn.rollback()
        return jsonify({"error": str(e)}), 500
    finally:
        if conn:
            cursor.close()
            conn.close()

@app.route('/api/dashboard/stats', methods=['GET'])
@require_auth
def get_dashboard_stats():
    conn = get_db_connection()
    if not conn: return jsonify({"error": "DB Connection failed"}), 500
    try:
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT COUNT(*) as count FROM employees WHERE is_active = 1")
        active_count = cursor.fetchone()['count']
        cursor.execute("SELECT COUNT(*) as count FROM employees WHERE is_active = 0")
        inactive_count = cursor.fetchone()['count']
        cursor.execute("SELECT action_type, requester_name, created_at FROM form_submissions ORDER BY created_at DESC LIMIT 5")
        activity = cursor.fetchall()
        return jsonify({"active_employees": active_count, "inactive_employees": inactive_count, "recent_activity": activity})
    except Exception as e:
        return jsonify({"error": str(e)}), 500
    finally:
        if conn:
            cursor.close()
            conn.close()

@app.route('/api/report/ai-query', methods=['POST'])
@require_auth
def ai_report_query():
    data = request.json
    user_prompt = data.get('query')
    
    conn = get_db_connection()
    if not conn: return jsonify({"error": "DB Connection failed"}), 500
    try:
        sql = generate_sql_from_query(user_prompt)
        
        forbidden = ["insert", "update", "delete", "drop", "truncate", "alter"]
        sql_check = sql.lower().strip()
        if not sql_check.startswith("select") or any(cmd in sql_check for cmd in forbidden):
            return jsonify({"error": "Unauthorized query attempt detected."}), 403
            
        cursor = conn.cursor(dictionary=True)
        cursor.execute(sql)
        results = cursor.fetchall()
        
        return jsonify({"sql": sql, "data": results})
    except Exception as e:
        return jsonify({"error": str(e)}), 500
    finally:
        if conn:
            cursor.close()
            conn.close()

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
