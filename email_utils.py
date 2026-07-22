import os
import resend

def send_welcome_email(employee_data, upn):
    resend.api_key = os.getenv("RESEND_API_KEY")
    
    # Production: Use employee's personal email
    # IT is CC'd for visibility
    recipient = employee_data.get('personalEmail')
    it_email = "itaccounts@jarscannabis.com"
    
    if not recipient:
        print("No personal email provided for welcome email.")
        return False

    html_content = f"""
    <div style='font-family: sans-serif; border: 1px solid #eee; padding: 20px; max-width: 600px;'>
        <h2 style='color: #2c3e50;'>Welcome to JARS, {employee_data.get('firstName')}!</h2>
        <p>Hi {employee_data.get('firstName')}, your JARS onboarding has officially begun.</p>
        <p>Your company digital identity has been provisioned. Please use the credentials below to log in to your Microsoft 365 account for the first time.</p>
        <hr />
        <p><strong>Initial Account Details:</strong></p>
        <ul>
            <li><strong>Username/UPN:</strong> {upn}</li>
            <li><strong>Temporary Password:</strong> TempPassword!123</li>
        </ul>
        <p style='font-size: 0.9em; color: #7f8c8d;'>Upon your first login, you will be prompted to set a new secure password. Please complete this as soon as possible.</p>
        <br/>
        <p>Best regards,<br/>JARS HR & IT Team</p>
    </div>
    """
    
    params = {
        "from": "JARS Onboarding <onboarding@jarscannabis.com>",
        "to": [recipient],
        "cc": [it_email],
        "subject": f"Ready to Start: Your JARS Account is Provisioned ({employee_data.get('firstName')} {employee_data.get('lastName')})",
        "html": html_content,
    }

    try:
        resend.Emails.send(params)
        return True
    except Exception as e:
        print(f"Email notification failed: {e}")
        return False