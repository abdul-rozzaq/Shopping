from django.core.management.base import BaseCommand
from django.contrib.auth import get_user_model

User = get_user_model()


class Command(BaseCommand):
    help = "Create mock users (admins, clients, workers)"

    def handle(self, *args, **kwargs):

        if not User.objects.filter(username="admin").exists():
            User.objects.create_superuser(username="admin", password="admin", role="admin")
            self.stdout.write(self.style.SUCCESS("Superadmin created"))

        for i in range(1, 5):
            username = f"adm{i}"
            if not User.objects.filter(username=username).exists():
                User.objects.create_user(username=username, password="demo", role="admin")
                self.stdout.write(self.style.SUCCESS(f"Admin username: {username}, password: demo created"))

        for i in range(1, 5):
            username = f"cli{i}"
            if not User.objects.filter(username=username).exists():
                User.objects.create_user(username=username, password="demo", role="client")
                self.stdout.write(self.style.SUCCESS(f"Client username: {username}, password: demo created"))

        for i in range(1, 5):
            username = f"wrk{i}"
            if not User.objects.filter(username=username).exists():
                User.objects.create_user(username=username, password="demo", role="worker")
                self.stdout.write(self.style.SUCCESS(f"Worker username: {username}, password: demo created"))
