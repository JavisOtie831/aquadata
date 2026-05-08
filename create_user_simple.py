# create_user_simple.py
# !/usr/bin/env python
import os
import sys
import django

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'aquatech.settings')
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
django.setup()

from django.contrib.auth import get_user_model
from core.models import Role
from getpass import getpass

User = get_user_model()


def create_user():
    print("\n" + "=" * 50)
    print("Create New User for AquaTrace")
    print("=" * 50 + "\n")

    # Get username
    while True:
        username = input("Username: ").strip()
        if not username:
            print("❌ Username is required")
            continue
        if User.objects.filter(username=username).exists():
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
        if User.objects.filter(email=email).exists():
            print(f"❌ Email '{email}' already exists")
            continue
        break

    # Show available roles
    print("\nAvailable roles:")
    roles = Role.objects.filter(is_active=True)
    if not roles.exists():
        # Create default roles if none exist
        from core.models import Role
        default_roles = [
            ('super_admin', 'Full system access'),
            ('admin', 'Administrator access'),
            ('manager', 'Manager access'),
            ('veterinarian', 'Veterinarian access'),
            ('technician', 'Technician access'),
        ]
        for role_name, desc in default_roles:
            Role.objects.get_or_create(name=role_name, defaults={'description': desc})
        roles = Role.objects.filter(is_active=True)

    for i, role in enumerate(roles, 1):
        print(f"  {i}. {role.name} - {role.description or ''}")

    # Get role selection
    while True:
        try:
            role_choice = input("\nSelect role (1-{}): ".format(len(roles))).strip()
            if not role_choice:
                role = roles.filter(name='technician').first() or roles.first()
                break

            role_idx = int(role_choice) - 1
            if 0 <= role_idx < len(roles):
                role = roles[role_idx]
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
        user = User.objects.create_user(
            username=username,
            email=email,
            password=password,
            role=role,
            role_name=role.name,
            is_active=True
        )

        # Make first user superuser
        if User.objects.count() == 1:
            user.is_superuser = True
            user.is_staff = True
            user.save()
            print(f"\n✅ Superuser '{username}' created successfully!")
        else:
            print(f"\n✅ User '{username}' created successfully!")

        print(f"   Role: {role.name}")
        print(f"   Email: {email}")
        print(f"\nYou can now login at http://127.0.0.1:8000/login/")

    except Exception as e:
        print(f"\n❌ Error creating user: {str(e)}")
        return False

    return True


if __name__ == '__main__':
    create_user()