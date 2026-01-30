#!/usr/bin/env python3
"""
Helper script to configure Gmail SMTP settings in .env file
"""
import os
from pathlib import Path

def setup_gmail_config():
    """Add Gmail SMTP configuration to .env file"""
    env_path = Path('.env')
    
    # Read existing .env file if it exists
    env_content = ""
    if env_path.exists():
        with open(env_path, 'r') as f:
            env_content = f.read()
    
    print("=" * 60)
    print("Gmail SMTP Configuration Setup")
    print("=" * 60)
    print("\nTo send verification emails via Gmail, you need:")
    print("1. Enable 2-Step Verification on your Google Account")
    print("2. Generate an App Password (not your regular password)")
    print("\nSteps:")
    print("1. Go to: https://myaccount.google.com/apppasswords")
    print("2. Select 'Mail' and 'Other (Custom name)'")
    print("3. Enter 'XX-Commerce' as the name")
    print("4. Copy the 16-character App Password")
    print("\n" + "=" * 60)
    
    # Get email from user
    email = input("\nEnter your Gmail address: ").strip()
    if not email or '@gmail.com' not in email.lower():
        print("Error: Please enter a valid Gmail address")
        return
    
    # Get app password from user
    app_password = input("Enter your Gmail App Password (16 characters): ").strip()
    if not app_password or len(app_password.replace(' ', '')) < 16:
        print("Error: App Password should be 16 characters")
        print("Note: Remove spaces if present")
        return
    
    # Remove spaces from app password
    app_password = app_password.replace(' ', '')
    
    # Email configuration lines
    email_config = f"""
# Email Configuration for Gmail SMTP
EMAIL_BACKEND=django.core.mail.backends.smtp.EmailBackend
EMAIL_HOST=smtp.gmail.com
EMAIL_PORT=587
EMAIL_USE_TLS=True
EMAIL_HOST_USER={email}
EMAIL_HOST_PASSWORD={app_password}
DEFAULT_FROM_EMAIL={email}
"""
    
    # Check if email config already exists
    if 'EMAIL_BACKEND' in env_content:
        print("\nEmail configuration already exists in .env file.")
        replace = input("Do you want to replace it? (y/n): ").strip().lower()
        if replace != 'y':
            print("Configuration cancelled.")
            return
        
        # Remove old email config
        lines = env_content.split('\n')
        new_lines = []
        skip = False
        for line in lines:
            if line.strip().startswith('# Email Configuration'):
                skip = True
            elif skip and (line.strip().startswith('EMAIL_') or line.strip().startswith('DEFAULT_FROM_EMAIL')):
                continue
            elif skip and line.strip() == '':
                continue
            else:
                skip = False
                new_lines.append(line)
        
        env_content = '\n'.join(new_lines)
    
    # Append email config
    if env_content and not env_content.endswith('\n'):
        env_content += '\n'
    env_content += email_config
    
    # Write to .env file
    with open(env_path, 'w') as f:
        f.write(env_content)
    
    print("\n" + "=" * 60)
    print("✅ Gmail SMTP configuration added to .env file!")
    print("=" * 60)
    print("\nNext steps:")
    print("1. Restart your Django development server")
    print("2. Try registering a new account")
    print("3. Check your Gmail inbox for the verification code")
    print("\nNote: If emails still don't arrive, check:")
    print("- Spam/Junk folder")
    print("- That 2-Step Verification is enabled")
    print("- That you're using an App Password (not regular password)")
    print("=" * 60)

if __name__ == '__main__':
    setup_gmail_config()

