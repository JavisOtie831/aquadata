# core/management/commands/fix_admin.py
from django.core.management.base import BaseCommand
from django.contrib.auth import get_user_model
from django.contrib.auth.models import Permission


class Command(BaseCommand):
    help = 'Fix admin user permissions'

    def handle(self, *args, **options):
        User = get_user_model()

        # Get or create admin user
        admin_user, created = User.objects.get_or_create(
            username='admin',
            defaults={
                'email': 'admin@aquatrace.com',
                'role': 'admin',
                'is_active': True
            }
        )

        if created:
            admin_user.set_password('Admin2026!')
            admin_user.save()
            self.stdout.write(self.style.SUCCESS('Admin user created successfully!'))
            self.stdout.write(f'Username: admin')
            self.stdout.write(f'Password: Admin2026!')
        else:
            self.stdout.write(self.style.WARNING('Admin user already exists'))

        # List all users
        self.stdout.write('\nAll users:')
        for user in User.objects.all():
            self.stdout.write(f'  - {user.username} (Role: {user.role})')