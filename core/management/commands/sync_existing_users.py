# core/management/commands/sync_existing_users.py
from django.core.management.base import BaseCommand
from django.contrib.auth.hashers import make_password
from core.models import CustomUser


class Command(BaseCommand):
    help = 'Sync existing PostgreSQL users with Django authentication'

    def handle(self, *args, **options):
        # Get all existing users
        users = CustomUser.objects.all()

        for user in users:
            # If password_hash is plain text or needs rehashing
            if user.password_hash and not user.password_hash.startswith('pbkdf2_'):
                # This assumes your existing passwords need to be rehashing
                # You might need to adjust based on your actual password storage
                self.stdout.write(f"User {user.username} password hash needs update")

        self.stdout.write(self.style.SUCCESS(f'Found {users.count()} users in database'))