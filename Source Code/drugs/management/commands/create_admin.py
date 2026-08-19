from django.core.management.base import BaseCommand
from django.conf import settings
import os
from drugs.models import Admin


class Command(BaseCommand):
    help = 'Create initial super admin user'

    def add_arguments(self, parser):
        parser.add_argument(
            '--username',
            type=str,
            default='admin',
            help='Admin username (default: admin)'
        )
        parser.add_argument(
            '--email',
            type=str,
            default='admin@medicare.com',
            help='Admin email (default: admin@medicare.com)'
        )
        parser.add_argument(
            '--password',
            type=str,
            help='Admin password (if not provided, will use environment variable ADMIN_PASSWORD)'
        )
        parser.add_argument(
            '--first-name',
            type=str,
            default='Super',
            help='Admin first name (default: Super)'
        )
        parser.add_argument(
            '--last-name',
            type=str,
            default='Admin',
            help='Admin last name (default: Admin)'
        )

    def handle(self, *args, **options):
        username = options['username']
        email = options['email']
        password = options['password'] or os.getenv('ADMIN_PASSWORD', 'admin123')
        first_name = options['first_name']
        last_name = options['last_name']

        # Check if admin already exists
        if Admin.objects.filter(username=username).exists():
            self.stdout.write(
                self.style.WARNING(f'Admin user "{username}" already exists.')
            )
            return

        if Admin.objects.filter(email=email).exists():
            self.stdout.write(
                self.style.WARNING(f'Admin with email "{email}" already exists.')
            )
            return

        try:
            # Create super admin
            admin = Admin.create_super_admin(
                username=username,
                email=email,
                password=password,
                first_name=first_name,
                last_name=last_name
            )

            self.stdout.write(
                self.style.SUCCESS(
                    f'Successfully created super admin user:\n'
                    f'  Username: {admin.username}\n'
                    f'  Email: {admin.email}\n'
                    f'  Name: {admin.get_full_name()}\n'
                    f'  Password: {password}\n'
                    f'  Super Admin: {admin.is_super_admin}'
                )
            )

            self.stdout.write(
                self.style.WARNING(
                    '\nIMPORTANT SECURITY NOTES:\n'
                    '1. Change the default password immediately after first login\n'
                    '2. Store admin credentials securely\n'
                    '3. Consider using environment variables for production\n'
                    '4. Enable two-factor authentication if possible'
                )
            )

        except Exception as e:
            self.stdout.write(
                self.style.ERROR(f'Error creating admin user: {str(e)}')
            )
