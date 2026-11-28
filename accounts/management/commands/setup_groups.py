from django.contrib.auth.models import Group
from django.core.management.base import BaseCommand


class Command(BaseCommand):
    help = "Create the Student, Lecturer and Admin groups (Part 5, Step 5.1)."

    def handle(self, *args, **options):
        for name in ("Student", "Lecturer", "Admin"):
            _, created = Group.objects.get_or_create(name=name)
            self.stdout.write(f"{'Created' if created else 'Already exists'}: {name}")
