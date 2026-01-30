#!/usr/bin/env python3
"""
Interactive script to configure Gmail SMTP in .env file
"""
import os
import re
from pathlib import Path

def configure_gmail():
    """Configure Gmail SMTP settings in .env file"""
    env_path = Path('.env')
    
    if not env_path.exists():
        print("❌ .env file not found!")
        return
    
    print("=" * 70)
    print("Gmail SMTP Configuration")
    print("=" * 70)
    print("\nThis script will help you configure Gmail SMTP for email verification.")
    print("\n📋 BEFORE YOU START:")
    print("   1. Go to: https://myaccount.google.com/apppasswords")
    print("   2. Enable 2-Step Verification if needed: https://myaccount.google.com/security")
    print("   3. Create App Password:")
    print("      - App: Mail")
    print("      - Device: Other (Custom name) → Enter 'XX-Commerce'")
    print("      - Copy the 16-character password (remove spaces)")
    print("\n" + "=" * 70)
    
    # Get Gmail address
    print("\n📧 Gmail Configuration:")
    email = input("Enter your Gmail address: ").strip()
    
    if not email or '@gmail.com' not in email.lower():
        print("❌ Invalid Gmail address. Please enter a valid Gmail address.")
        return
    
    # Get App Password
    app_password = input("Enter your Gmail App Password (16 characters, no spaces): ").strip()
    app_password = app_password.replace(' ', '')  # Remove spaces
    
    if not app_password or len(app_password) < 16:
        print("❌ Invalid App Password. It should be 16 characters.")
        print("   Make sure you're using an App Password, not your regular Gmail password.")
        return
    
    # Read current .env file
    with open(env_path, 'r') as f:
        content = f.read()
    
    # Update EMAIL_HOST_USER
    content = re.sub(
        r'EMAIL_HOST_USER=.*',
        f'EMAIL_HOST_USER={email}',
        content
    )
    
    # Update EMAIL_HOST_PASSWORD
    content = re.sub(
        r'EMAIL_HOST_PASSWORD=.*',
        f'EMAIL_HOST_PASSWORD={app_password}',
        content
    )
    
    # Update DEFAULT_FROM_EMAIL
    content = re.sub(
        r'DEFAULT_FROM_EMAIL=.*',
        f'DEFAULT_FROM_EMAIL={email}',
        content
    )
    
    # Write back to .env
    with open(env_path, 'w') as f:
        f.write(content)
    
    print("\n" + "=" * 70)
    print("✅ Gmail SMTP configuration updated successfully!")
    print("=" * 70)
    print(f"\n📧 Email: {email}")
    print(f"🔑 App Password: {'*' * len(app_password)}")
    print("\n📝 Next steps:")
    print("   1. Restart your Django server:")
    print("      python3 manage.py runserver")
    print("   2. Test the configuration:")
    print(f"      python3 debug_email.py")
    print("   3. Try registering a new account")
    print("\n💡 The verification code will now be sent to your Gmail inbox!")
    print("=" * 70)

if __name__ == '__main__':
    try:
        configure_gmail()
    except KeyboardInterrupt:
        print("\n\n❌ Configuration cancelled.")
    except Exception as e:
        print(f"\n❌ Error: {str(e)}")

