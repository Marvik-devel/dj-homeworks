import csv

from django.core.management.base import BaseCommand
from django.utils.text import slugify

from phones.models import Phone


class Command(BaseCommand):
    help = 'Import phones from csv file'

    def add_arguments(self, parser):
        pass

    def handle(self, *args, **options):
        with open('phones.csv', 'r', encoding='utf-8') as file:
            phones = list(csv.DictReader(file, delimiter=';'))

        for phone in phones:
            Phone.objects.update_or_create(
                id=int(phone['id']),
                defaults={
                    'name': phone['name'],
                    'image': phone['image'],
                    'price': int(phone['price']),
                    'release_date': phone['release_date'],
                    'lte_exists': phone['lte_exists'] == 'True',
                    'slug': slugify(phone['name']),
                }
            )

        self.stdout.write(self.style.SUCCESS('Import completed'))