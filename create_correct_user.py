# create_correct_user.py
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

    # Show role options (matching database constraint)
    print("\n📋 Available roles (database constraint):")
    roles = [
        ('admin', 'Administrator - Full system access'),
        ('manager', 'Manager - Operational and report access'),
        ('vet', 'Veterinarian - Health management only'),
        ('tech', 'Technician - Daily operations only')
    ]

    for i, (role_code, role_desc) in enumerate(roles, 1):
        print(f"  {i}. {role_code:<10} - {role_desc}")

    # Get role
    while True:
        role_choice = input("\nSelect role (1-4) [default: 4 - tech]: ").strip()
        if not role_choice:
            role = 'tech'
            break
        try:
            idx = int(role_choice) - 1
            if 0 <= idx < len(roles):
                role = roles[idx][0]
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
            role=role,  # Will be 'admin', 'manager', 'vet', or 'tech'
            is_active=True
        )
        user.save()

        print(f"\n✅ User '{username}' created successfully!")
        print(f"   Role: {role}")
        print(f"   Email: {email}")
        print(f"\n🔐 You can now login at http://127.0.0.1:8000/login/")
        print(f"   Username: {username}")
        print(f"   Password: {password}")

        # Show role permissions
        print("\n📋 Your Permissions:")
        if role == 'admin':
            print("   ✓ Full system access")
            print("   ✓ Can manage all users")
            print("   ✓ Can view all reports")
            print("   ✓ Can access admin panel")
        elif role == 'manager':
            print("   ✓ Can manage hatchery operations")
            print("   ✓ Can view financial reports")
            print("   ✓ Can approve orders")
            print("   ✓ Can generate export certificates")
        elif role == 'vet':
            print("   ✓ Can record health inspections")
            print("   ✓ Can upload disease images")
            print("   ✓ Can view batch health history")
            print("   ✓ Can prescribe treatments")
        elif role == 'tech':
            print("   ✓ Can log water quality data")
            print("   ✓ Can record feeding logs")
            print("   ✓ Can scan QR codes")
            print("   ✓ Can record fish movements")

    except Exception as e:
        print(f"\n❌ Error creating user: {str(e)}")
        return False

    return True


if __name__ == '__main__':
    create_user()