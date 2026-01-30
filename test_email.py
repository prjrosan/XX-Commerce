#!/usr/bin/env python3
"""
Test email configuration and send a test email
"""
import os
import sys
import django

# Setup Django
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'xxcommerce.settings')
django.setup()

from django.conf import settings
from django.core.mail import send_mail

def test_email_config():
    """Test email configuration"""
    print("=" * 60)
    print("Email Configuration Test")
    print("=" * 60)
    print(f"\nCurrent Email Backend: {settings.EMAIL_BACKEND}")
    print(f"Email Host: {settings.EMAIL_HOST}")
    print(f"Email Port: {settings.EMAIL_PORT}")
    print(f"Email User: {settings.EMAIL_HOST_USER or 'NOT SET'}")
    print(f"From Email: {settings.DEFAULT_FROM_EMAIL}")
    print(f"Use TLS: {settings.EMAIL_USE_TLS}")
    
    if 'console' in settings.EMAIL_BACKEND.lower():
        print("\n⚠️  WARNING: Using console email backend!")
        print("   Emails will be printed to terminal, not sent via Gmail.")
        print("   To send real emails, configure Gmail SMTP in .env file.")
        print("\n   See QUICK_EMAIL_SETUP.md for instructions.")
    elif not settings.EMAIL_HOST_USER:
        print("\n⚠️  WARNING: EMAIL_HOST_USER is not set!")
        print("   Add EMAIL_HOST_USER to your .env file.")
    else:
        print("\n✅ Email configuration looks good!")
        print("\nTo test sending an email, run:")
        print("  python3 test_email.py --send test@example.com")
    
    print("=" * 60)
    
    # If --send argument provided, send test email
    if len(sys.argv) > 1 and sys.argv[1] == '--send' and len(sys.argv) > 2:
        test_email = sys.argv[2]
        print(f"\nSending test email to {test_email}...")
        try:
            send_mail(
                subject='XX-Commerce Test Email',
                message='This is a test email from XX-Commerce. If you receive this, email configuration is working!',
                from_email=settings.DEFAULT_FROM_EMAIL,
                recipient_list=[test_email],
                fail_silently=False,
            )
            print("✅ Test email sent successfully!")
            print(f"   Check {test_email} inbox (and spam folder)")
        except Exception as e:
            print(f"❌ Failed to send email: {str(e)}")
            print("\nCommon issues:")
            print("1. Wrong App Password (must be 16 characters)")
            print("2. 2-Step Verification not enabled")
            print("3. EMAIL_HOST_USER not set correctly")
            print("4. Network/firewall blocking SMTP port 587")

if __name__ == '__main__':
    test_email_config()

