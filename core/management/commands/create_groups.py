from django.core.management.base import BaseCommand
from django.contrib.auth.models import Group

class Command(BaseCommand):
    help = "Создаёт группы student и instructor"

    def handle(self, *args, **options):
        Group.objects.get_or_create(name="student")
        Group.objects.get_or_create(name="instructor")
        self.stdout.write(self.style.SUCCESS("Группы созданы"))