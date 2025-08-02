from django.core.management.base import BaseCommand
from appsqli1.models import user
import random
import string

class Command(BaseCommand):
    help = 'Seed the database with initial data'

    def generate_password(self):
        random_str = ''.join(random.choices(string.ascii_letters + string.digits, k=16))
        return f"{random_str}"

    def select_database(self):
        return 'appsqli1'

    def handle(self, *args, **kwargs):
        user.objects.using(self.select_database()).all().delete()

        user.objects.using(self.select_database()).create(username='admin', password=self.generate_password())
        user.objects.using(self.select_database()).create(username='alice', password=self.generate_password())
        user.objects.using(self.select_database()).create(username='bob', password=self.generate_password())
        user.objects.using(self.select_database()).create(username='charlie', password=self.generate_password())
        user.objects.using(self.select_database()).create(username='0xbthn', password=self.generate_password())

        self.stdout.write(self.style.SUCCESS('Database seeded successfully.'))

    