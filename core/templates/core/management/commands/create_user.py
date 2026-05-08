# core/management/commands/create_user.py
from django.core.management.base import BaseCommand
from django.core.management import CommandError
from django.contrib.auth import get_user_model
from core.models import Role
from getpass import getpass
import sys

User = get_user_model()


class Command(BaseCommand):
    help = 'Create a new user with full password prompt (like Django default)'

    def add_arguments(self, parser):
        parser.add_argument('--username', type=str, help='Username')
        parser.add_argument('--email', type=str, help='Email address')
        parser.add_argument('--role', type=str, help='Role name (can be any role from roles table)')
        parser.add_argument('--no-input', action='store_true', help='Run without user input')

    def handle(self, *args, **options):
        username = options.get('username')
        email = options.get('email')
        role_name = options.get('role')
        no_input = options.get('no_input')

        # Get or create default roles
        self.setup_default_roles()

        # Interactive mode (like Django default)
        if not no_input:
            # Get username
            while not username:
                username = input('Username: ').strip()
                if not username:
                    self.stderr.write('Error: Username is required')
                elif User.objects.filter(username=username).exists():
                    self.stderr.write(f'Error: Username "{username}" already exists')
                    username = None

            # Get email
            while not email:
                email = input('Email address: ').strip()
                if not email:
                    self.stderr.write('Error: Email is required')
                elif '@' not in email:
                    self.stderr.write('Error: Enter a valid email address')
                    email = None
                elif User.objects.filter(email=email).exists():
                    self.stderr.write(f'Error: Email "{email}" already exists')
                    email = None

            # Get role
            self.show_available_roles()
            while not role_name:
                role_input = input('Role (press Enter for default "technician"): ').strip()
                if not role_input:
                    role_name = 'technician'
                    break

                # Check if role exists
                if Role.objects.filter(name__iexact=role_input).exists():
                    role_name = role_input
                else:
                    self.stderr.write(f'Error: Role "{role_input}" not found. Available roles: {self.get_role_names()}')
                    role_name = None

            # Get password (hidden input like Django default)
            while True:
                password = getpass('Password: ')
                password2 = getpass('Password (again): ')

                if not password:
                    self.stderr.write('Error: Password is required')
                    continue

                if password != password2:
                    self.stderr.write('Error: Passwords do not match')
                    continue

                if len(password) < 8:
                    self.stderr.write('Error: Password must be at least 8 characters')
                    continue

                break

        # Create the user
        try:
            role = Role.objects.filter(name__iexact=role_name).first()
            if not role:
                # Create default role if not exists
                role = Role.objects.create(name=role_name, description=f'{role_name} role')

            user = User.objects.create_user(
                username=username,
                email=email,
                password=password,
                role=role,
                role_name=role.name,
                is_active=True
            )

            # If this is the first user, make them superuser
            if User.objects.count() == 1:
                user.is_superuser = True
                user.is_staff = True
                user.save()
                self.stdout.write(self.style.SUCCESS(f'\n✅ Superuser "{username}" created successfully!'))
            else:
                self.stdout.write(self.style.SUCCESS(f'\n✅ User "{username}" created successfully!'))

            self.stdout.write(f'   Role: {role.name}')
            self.stdout.write(f'   Email: {email}')

        except Exception as e:
            self.stderr.write(self.style.ERROR(f'\n❌ Error creating user: {str(e)}'))
            raise CommandError(f'Failed to create user: {str(e)}')

    def setup_default_roles(self):
        """Create default roles if they don't exist"""
        default_roles = [
            ('super_admin', 'Full system access with all permissions'),
            ('admin', 'Administrator with most permissions'),
            ('manager', 'Manager with operational permissions'),
            ('veterinarian', 'Veterinarian - can manage health records'),
            ('technician', 'Technician - can log water quality and feed'),
            ('auditor', 'Auditor - read-only access to all data'),
            ('export_officer', 'Export compliance officer'),
        ]

        for role_name, description in default_roles:
            Role.objects.get_or_create(
                name=role_name,
                defaults={'description': description, 'is_active': True}
            )

    def show_available_roles(self):
        """Display available roles"""
        roles = Role.objects.filter(is_active=True).values_list('name', flat=True)
        self.stdout.write('\nAvailable roles:')
        for role in roles:
            self.stdout.write(f'  • {role}')
        self.stdout.write('')

    def get_role_names(self):
        """Get comma-separated role names"""
        roles = Role.objects.filter(is_active=True).values_list('name', flat=True)
        return ', '.join(roles)