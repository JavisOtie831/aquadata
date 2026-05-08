# create_all_correct_users.py
import os
import sys
import django
from django.contrib.auth.hashers import make_password

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'aquatech.settings')
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
django.setup()

from core.models import CustomUser


def create_all_users():
    print("\n" + "=" * 50)
    print("Creating System Users")
    print("=" * 50 + "\n")

    users = [
        # (username, email, password, role)
        ('june', 'june@aquatrace.com', 'JuneAdmin2026!', 'admin'),
        ('sheila', 'sheila@aquatrace.com', 'SheilaManager2026!', 'manager'),
        ('dr_smith', 'smith@aquatrace.com', 'DrSmith2026!', 'vet'),
        ('tech_paul', 'paul@aquatrace.com', 'PaulTech2026!', 'tech'),
        ('tech_mary', 'mary@aquatrace.com', 'MaryTech2026!', 'tech'),
    ]

    created_count = 0
    existing_count = 0

    for username, email, password, role in users:
        if not CustomUser.objects.filter(username=username).exists():
            user = CustomUser(
                username=username,
                email=email,
                password_hash=make_password(password),
                role=role,
                is_active=True
            )
            user.save()
            print(f"✅ Created: {username} ({role})")
            print(f"   Password: {password}")
            print(f"   Email: {email}\n")
            created_count += 1
        else:
            print(f"⚠ Skipping: {username} (already exists)\n")
            existing_count += 1

    print("=" * 50)
    print(f"📊 Summary:")
    print(f"   ✅ Created: {created_count} users")
    print(f"   ⚠  Existing: {existing_count} users")
    print(f"   📋 Total: {CustomUser.objects.count()} users")

    print("\n📋 All users in system:")
    for user in CustomUser.objects.all():
        print(f"  • {user.username:<15} - Role: {user.role:<10} - Active: {user.is_active}")


if __name__ == '__main__':
    create_all_users()