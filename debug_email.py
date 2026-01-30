#!/usr/bin/env python3
"""
Debug email configuration and show detailed error messages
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

def debug_email():
    """Debug email configuration with detailed error messages"""
    print("=" * 60)
    print("Email Configuration Debug")
    print("=" * 60)
    
    print(f"\n📧 Email Backend: {settings.EMAIL_BACKEND}")
    print(f"📧 Email Host: {settings.EMAIL_HOST}")
    print(f"📧 Email Port: {settings.EMAIL_PORT}")
    print(f"📧 Use TLS: {settings.EMAIL_USE_TLS}")
    print(f"📧 Email User: {settings.EMAIL_HOST_USER}")
    print(f"📧 From Email: {settings.DEFAULT_FROM_EMAIL}")
    print(f"📧 Password Set: {'Yes' if settings.EMAIL_HOST_PASSWORD else 'No'}")
    
    # Check for placeholder values
    issues = []
    if 'YOUR-EMAIL' in str(settings.EMAIL_HOST_USER) or not settings.EMAIL_HOST_USER:
        issues.append("❌ EMAIL_HOST_USER is not set or still has placeholder value")
    if 'YOUR-16-CHAR' in str(settings.EMAIL_HOST_PASSWORD) or not settings.EMAIL_HOST_PASSWORD:
        issues.append("❌ EMAIL_HOST_PASSWORD is not set or still has placeholder value")
    if 'console' in settings.EMAIL_BACKEND.lower():
        issues.append("❌ Using console backend - emails won't be sent")
    
    if issues:
        print("\n⚠️  CONFIGURATION ISSUES FOUND:")
        for issue in issues:
            print(f"   {issue}")
        print("\n📝 To fix:")
        print("   1. Open .env file")
        print("   2. Replace YOUR-EMAIL@gmail.com with your actual Gmail")
        print("   3. Replace YOUR-16-CHAR-APP-PASSWORD with your Gmail App Password")
        print("   4. Get App Password from: https://myaccount.google.com/apppasswords")
        print("   5. Restart Django server")
        return
    
    # Try to send a test email
    print("\n🧪 Testing email sending...")
    test_email = input("Enter your email address to test: ").strip()
    
    if not test_email:
        print("No email provided. Exiting.")
        return
    
    try:
        print(f"\n📤 Sending test email to {test_email}...")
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
        print(f"\n❌ FAILED TO SEND EMAIL:")
        print(f"   Error: {str(e)}")
        print(f"   Error Type: {type(e).__name__}")
        
        error_str = str(e).lower()
        if 'authentication' in error_str or '535' in error_str:
            print("\n💡 SOLUTION:")
            print("   - Check that you're using an App Password (not regular password)")
            print("   - Verify 2-Step Verification is enabled on Google Account")
            print("   - Make sure App Password is 16 characters (remove spaces)")
            print("   - Regenerate App Password if needed")
        elif 'connection' in error_str or 'refused' in error_str:
            print("\n💡 SOLUTION:")
            print("   - Check internet connection")
            print("   - Verify firewall isn't blocking port 587")
            print("   - Try a different network")
        elif 'timeout' in error_str:
            print("\n💡 SOLUTION:")
            print("   - Check internet connection")
            print("   - Gmail SMTP might be temporarily unavailable")
        else:
            print("\n💡 GENERAL TROUBLESHOOTING:")
            print("   1. Verify .env file has correct values")
            print("   2. Restart Django server after changing .env")
            print("   3. Check Gmail account security settings")
            print("   4. See QUICK_EMAIL_SETUP.md for detailed instructions")
    
    print("=" * 60)

if __name__ == '__main__':
    debug_email()

