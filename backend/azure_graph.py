import os
import requests
import re

UPN_DOMAIN = "jarscannabis.com"

def get_graph_token():
    tenant_id = os.getenv("AZURE_AD_TENANT_ID")
    client_id = os.getenv("AZURE_AD_CLIENT_ID")
    client_secret = os.getenv("AZURE_AD_CLIENT_SECRET")
    
    url = f"https://login.microsoftonline.com/{tenant_id}/oauth2/v2.0/token"
    data = {
        "client_id": client_id,
        "client_secret": client_secret,
        "scope": "https://graph.microsoft.com/.default",
        "grant_type": "client_credentials"
    }
    resp = requests.post(url, data=data)
    resp.raise_for_status()
    return resp.json().get("access_token")

def sanitize_name(name):
    if not name: return ""
    return re.sub(r'[^a-zA-Z0-9.]', '', str(name).strip().lower())

def check_user_exists(upn, token):
    url = "https://graph.microsoft.com/v1.0/users"
    headers = {"Authorization": f"Bearer {token}"}
    params = {"$filter": f"userPrincipalName eq '{upn}'"}
    resp = requests.get(url, headers=headers, params=params)
    resp.raise_for_status()
    return len(resp.json().get('value', [])) > 0

def generate_unique_upn(first_name, last_name, token):
    first_s = sanitize_name(first_name)
    last_s = sanitize_name(last_name)
    base_prefix = f"{first_s}.{last_s}"
    
    for i in range(100):
        prefix = base_prefix if i == 0 else f"{base_prefix}{i}"
        upn = f"{prefix}@{UPN_DOMAIN}"
        if not check_user_exists(upn, token):
            return upn, prefix
    raise Exception("Could not generate a unique UPN")

def create_ad_user(data):
    token = get_graph_token()
    first_name = data.get('firstName', '')
    last_name = data.get('lastName', '')
    
    upn, mail_nickname = generate_unique_upn(first_name, last_name, token)
    
    payload = {
        "accountEnabled": True,
        "displayName": f"{first_name} {last_name}".strip(),
        "mailNickname": mail_nickname,
        "userPrincipalName": upn,
        "passwordProfile": {
            "forceChangePasswordNextSignIn": True,
            "password": "TempPassword!123"
        },
        "givenName": first_name,
        "surname": last_name,
        "jobTitle": data.get('jobTitle'),
        "department": data.get('department'),
        "officeLocation": data.get('office'),
        "mobilePhone": data.get('phone'),
        "companyName": "JARS Cannabis - Arizona",
        "state": "Arizona"
    }
    
    # Remove empty fields
    payload = {k: v for k, v in payload.items() if v}
    
    url = "https://graph.microsoft.com/v1.0/users"
    headers = {"Authorization": f"Bearer {token}", "Content-Type": "application/json"}
    resp = requests.post(url, headers=headers, json=payload)
    resp.raise_for_status()
    
    return resp.json(), upn

def update_ad_user(upn, payload):
    token = get_graph_token()
    url = f"https://graph.microsoft.com/v1.0/users/{upn}"
    headers = {"Authorization": f"Bearer {token}", "Content-Type": "application/json"}
    resp = requests.patch(url, headers=headers, json=payload)
    resp.raise_for_status()
    return True

def delete_ad_user(upn):
    token = get_graph_token()
    url = f"https://graph.microsoft.com/v1.0/users/{upn}"
    headers = {"Authorization": f"Bearer {token}"}
    resp = requests.delete(url, headers=headers)
    
    # If the user is already deleted (404), we consider this a success
    if resp.status_code == 404:
        return True
        
    resp.raise_for_status()
    return True
