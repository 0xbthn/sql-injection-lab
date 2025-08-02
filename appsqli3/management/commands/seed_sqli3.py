from django.core.management.base import BaseCommand
from appsqli3.models import Users, Secret3Flag
import random
import string

class Command(BaseCommand):
    help = 'Seed the database with initial data'

    def generate_dynamic_flag(self):
        random_str = ''.join(random.choices(string.ascii_letters + string.digits, k=16))
        return f"FLAG{{{random_str}}}"

    def select_database(self):
        return 'appsqli3'

    def handle(self, *args, **kwargs):
        Users.objects.using(self.select_database()).all().delete()
        Secret3Flag.objects.using(self.select_database()).all().delete()

        Users.objects.using(self.select_database()).create(username='admin', password='admin')
        Users.objects.using(self.select_database()).create(username='alice', password='alice')
        Users.objects.using(self.select_database()).create(username='bob', password='bob')
        Users.objects.using(self.select_database()).create(username='charlie', password='charlie')
        Users.objects.using(self.select_database()).create(username='0xbthn', password='0xbthn')

        flag_value = self.generate_dynamic_flag()
        Secret3Flag.objects.using(self.select_database()).create(flag=flag_value)

        self.stdout.write(self.style.SUCCESS(f'Database seeded successfully. Flag: {flag_value}'))
        
        
        
        