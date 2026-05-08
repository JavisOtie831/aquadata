# core/management/commands/create_all_users.py
from django.core.management.base import BaseCommand
from django.core.management import call_command
from core.models import CustomUser
from getpass import getpass


class Command(BaseCommand):
    help = 'Create all default users for the system'

    def handle(self, *args, **options):
        self.stdout.write(self.style.MIGRATE_HEADING('\n=== Create System Users ===\n'))

        users_to_create = [
            ('admin', 'admin@aquatrace.com', 'admin'),
            ('manager1', 'manager@aquatrace.com', 'manager'),
            ('vet1', 'vet@aquatrace.com', 'vet'),
            ('tech1', 'tech@aquatrace.com', 'tech'),
        ]

        created_users = []
        for username, email, role in users_to_create:
            if not CustomUser.objects.filter(username=username).exists():
                self.stdout.write(f'\nCreating {role} user: {username}')

                # Get password for this user
                self.stdout.write(f'Enter password for {username}:')
                password = getpass(f'Password: ')
                password2 = getpass(f'Confirm password: ')

                if password != password2:
                    self.stdout.write(self.style.ERROR('Passwords do not match. Skipping this user.'))
                    continue

                if len(password) < 8:
                    self.stdout.write(self.style.ERROR('Password must be at least 8 characters. Skipping.'))
                    continue

                try:
                    user = CustomUser.objects.create_user(
                        username=username,
                        email=email,
                        password=password,
                        role=role,
                        is_active=True
                    )
                    created_users.append(username)
                    self.stdout.write(self.style.SUCCESS(f'  ✅ Created user: {username}'))
                except Exception as e:
                    self.stdout.write(self.style.ERROR(f'  ❌ Error: {str(e)}'))
            else:
                self.stdout.write(self.style.WARNING(f'⚠ User "{username}" already exists'))

        self.stdout.write(self.style.SUCCESS(f'\n✅ Created {len(created_users)} new users'))

        # Display all users
        self.stdout.write('\n=== All System Users ===')
        for user in CustomUser.objects.all():
            self.stdout.write(f'  • {user.username} - {user.get_role_display()} - Active: {user.is_active}')