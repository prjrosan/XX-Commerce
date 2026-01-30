#!/usr/bin/env python
"""
Script to set admin password
Usage: python set_admin_password.py [username] [password]
"""
import os
import sys
import django

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'xxcommerce.settings')
django.setup()

from django.contrib.auth.models import User

def set_password(username, password):
    try:
        user = User.objects.get(username=username)
        user.set_password(password)
        user.save()
        print(f"✅ Password successfully set for user '{username}'")
        print(f"   Username: {username}")
        print(f"   Password: {password}")
        return True
    except User.DoesNotExist:
        print(f"❌ User '{username}' not found")
        return False

if __name__ == '__main__':
    if len(sys.argv) == 3:
        username = sys.argv[1]
        password = sys.argv[2]
        set_password(username, password)
    else:
        print("Usage: python set_admin_password.py [username] [password]")
        print("\nExample:")
        print("  python set_admin_password.py admin admin123")
        print("\nAvailable superusers:")
        for user in User.objects.filter(is_superuser=True):
            print(f"  - {user.username} ({user.email})")

