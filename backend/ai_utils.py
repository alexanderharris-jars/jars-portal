import os
import openai
from db import get_db_connection

# Configure OpenAI for Text-to-SQL
client = openai.OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

DB_SCHEMA = """
Table: employees (id, given_name, surname, user_principal_name, personal_email, personal_phone, is_active)
Table: employment_details (id, employee_id, state, office, department, job_title, start_date, role_id)
Table: locations (id, name, state)
Table: departments (id, name)
Table: roles (id, role_name, department_id, state)
Table: platforms (id, name, description)
Table: role_platform_mapping (id, role_id, platform_id, provisioning_action)
Table: form_submissions (id, employee_id, action_type, requester_name, raw_payload, created_at)
"""

def generate_sql_from_query(user_query):
    prompt = f"""
    You are a SQL expert. Given the following MySQL schema, write a read-only SELECT query to answer the user's request.
    Return ONLY the SQL string, no markdown, no explanations.
    
    Schema:
    {DB_SCHEMA}
    
    User Request: {user_query}
    """
    
    response = client.chat.completions.create(
        model="gpt-4o",
        messages=[{"role": "system", "content": "You only output valid SQL."}, {"role": "user", "content": prompt}],
        temperature=0
    )
    return response.choices[0].message.content.strip()