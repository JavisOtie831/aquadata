# create_test_user.py
import os
import sys
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'aquatech.settings')
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
django.setup()

from core.models import CustomUser
from django.contrib.auth.hashers import make_password


def create_admin_user():
    print("\n" + "=" * 50)
    print("Creating Admin User")
    print("=" * 50 + "\n")

    # Delete existing user if exists
    CustomUser.objects.filter(username='admin').delete()

    # Create new admin user
    admin = CustomUser(
        username='admin',
        email='admin@aquatrace.com',
        password=make_password('Admin2026!'),
        role='admin',
        is_active=True
    )
    admin.save()

    print(f"✅ Admin user created:")
    print(f"   Username: admin")
    print(f"   Password: Admin2026!")
    print(f"   Role: admin")
    print(f"   Email: admin@aquatrace.com")

    # Create a regular user
    print("\n" + "-" * 30)
    print("Creating Regular User\n")

    CustomUser.objects.filter(username='june').delete()

    user = CustomUser(
        username='june',
        email='june@example.com',
        password=make_password('June2026!'),
        role='tech',
        is_active=True
    )
    user.save()

    print(f"✅ User created:")
    print(f"   Username: june")
    print(f"   Password: June2026!")
    print(f"   Role: tech")
    print(f"   Email: june@example.com")

    # List all users
    print("\n" + "=" * 50)
    print("All Users in Database:")
    for u in CustomUser.objects.all():
        print(f"  • {u.username} - Role: {u.role} - Active: {u.is_active}")


if __name__ == '__main__':
    create_admin_user()