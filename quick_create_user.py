# quick_create_user.py
import os
import sys
import django
from getpass import getpass

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'aquatech.settings')
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
django.setup()

from core.models import CustomUser
from django.contrib.auth.hashers import make_password


def create_user():
    print("\n" + "=" * 50)
    print("Create User for AquaTrace")
    print("=" * 50 + "\n")

    # Get username
    while True:
        username = input("Username: ").strip()
        if not username:
            print("❌ Username is required")
            continue
        if CustomUser.objects.filter(username=username).exists():
            print(f"❌ Username '{username}' already exists")
            continue
        break

    # Get email
    while True:
        email = input("Email: ").strip()
        if not email:
            print("❌ Email is required")
            continue
        if '@' not in email:
            print("❌ Invalid email address")
            continue
        if CustomUser.objects.filter(email=email).exists():
            print(f"❌ Email '{email}' already exists")
            continue
        break

    # Show role options
    print("\nAvailable roles:")
    roles = ['super_admin', 'admin', 'manager', 'veterinarian', 'technician', 'auditor', 'export_officer']
    for i, role in enumerate(roles, 1):
        print(f"  {i}. {role}")

    # Get role
    while True:
        role_choice = input("\nSelect role (1-7) [default: 5 - technician]: ").strip()
        if not role_choice:
            role = 'technician'
            break
        try:
            idx = int(role_choice) - 1
            if 0 <= idx < len(roles):
                role = roles[idx]
                break
            else:
                print(f"❌ Please enter a number between 1 and {len(roles)}")
        except ValueError:
            print("❌ Please enter a valid number")

    # Get password
    while True:
        password = getpass("Password: ")
        if not password:
            print("❌ Password is required")
            continue
        if len(password) < 8:
            print("❌ Password must be at least 8 characters")
            continue

        password2 = getpass("Password (again): ")
        if password != password2:
            print("❌ Passwords do not match")
            continue
        break

    # Create the user
    try:
        user = CustomUser(
            username=username,
            email=email,
            password_hash=make_password(password),
            role=role,
            is_active=True
        )
        user.save()

        print(f"\n✅ User '{username}' created successfully!")
        print(f"   Role: {role}")
        print(f"   Email: {email}")
        print(f"\nYou can now login at http://127.0.0.1:8000/login/")

    except Exception as e:
        print(f"\n❌ Error creating user: {str(e)}")
        return False

    return True


if __name__ == '__main__':
    create_user()