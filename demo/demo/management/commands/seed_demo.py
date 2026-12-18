import datetime
import random

from django.contrib.auth import get_user_model
from django.core.management.base import BaseCommand
from django.utils import timezone

from demo.models import City, Continent, Country, Showcase

DATA = {
    'Europe': [
        ('Netherlands', 'NL', 41543, 17700000, 'Amsterdam'),
        ('Germany', 'DE', 357386, 83200000, 'Berlin'),
        ('France', 'FR', 551695, 67750000, 'Paris'),
        ('Spain', 'ES', 505990, 47800000, 'Madrid'),
        ('Italy', 'IT', 301340, 58900000, 'Rome'),
        ('Belgium', 'BE', 30528, 11600000, 'Brussels'),
    ],
    'Asia': [
        ('Japan', 'JP', 377975, 125700000, 'Tokyo'),
        ('China', 'CN', 9596960, 1412000000, 'Beijing'),
        ('India', 'IN', 3287590, 1408000000, 'New Delhi'),
        ('South Korea', 'KR', 100210, 51700000, 'Seoul'),
    ],
    'Africa': [
        ('Kenya', 'KE', 580367, 54000000, 'Nairobi'),
        ('South Africa', 'ZA', 1221037, 60000000, 'Pretoria'),
        ('Morocco', 'MA', 446550, 37000000, 'Rabat'),
    ],
    'North America': [
        ('United States', 'US', 9833517, 334000000, 'Washington'),
        ('Canada', 'CA', 9984670, 39000000, 'Ottawa'),
        ('Mexico', 'MX', 1964375, 128000000, 'Mexico City'),
    ],
    'South America': [
        ('Brazil', 'BR', 8515767, 214000000, 'Brasilia'),
        ('Argentina', 'AR', 2780400, 46000000, 'Buenos Aires'),
    ],
    'Oceania': [
        ('Australia', 'AU', 7692024, 26000000, 'Canberra'),
        ('New Zealand', 'NZ', 268021, 5100000, 'Wellington'),
    ],
}


class Command(BaseCommand):
    help = 'Seed demo data (continents, countries, cities, showcases, admin user)'

    def handle(self, *args, **options):
        User = get_user_model()
        if not User.objects.filter(username='admin').exists():
            User.objects.create_superuser('admin', 'admin@example.com', 'admin')
            self.stdout.write('Created superuser admin/admin')

        order = 0
        for continent_name, countries in DATA.items():
            order += 1
            continent, _ = Continent.objects.get_or_create(
                name=continent_name, defaults={'order': order})
            for i, (name, code, area, pop, capital) in enumerate(countries):
                country, _ = Country.objects.get_or_create(
                    code=code,
                    defaults={
                        'name': name, 'continent': continent, 'area': area,
                        'population': pop,
                        'independence_day': datetime.date(
                            1900 + i * 20, (i % 12) + 1, (i * 3 % 28) + 1),
                        'description': 'Sample description for %s.' % name,
                        'architecture': 'Sample architecture notes.',
                        'order': i + 1,
                    })
                City.objects.get_or_create(
                    name=capital, country=country,
                    defaults={'is_capital': True,
                              'population': pop // 10,
                              'area': area // 50})
                City.objects.get_or_create(
                    name='%s Port' % name, country=country,
                    defaults={'is_capital': False,
                              'population': pop // 50,
                              'area': area // 200})

        if not Showcase.objects.exists():
            for i in range(5):
                Showcase.objects.create(
                    name='Showcase %d' % (i + 1),
                    help_text='demo.showcase.%d' % i,
                    price=random.randint(10, 500),
                    email='user%d@example.com' % i,
                    homepage='https://djangosuit.com',
                    textfield='AutosizedTextarea example text.\n' * (i + 1),
                    date=datetime.date.today(),
                    time_only=datetime.time(9 + i, 30),
                    date_and_time=timezone.now(),
                    boolean=i % 2 == 0,
                    horizontal_choices=(i % 4) + 1,
                    vertical_choices=(i % 3) + 1,
                    multiple_choice=(i % 4) + 1)

        self.stdout.write(self.style.SUCCESS(
            'Demo data seeded: %d continents, %d countries, %d cities' % (
                Continent.objects.count(), Country.objects.count(),
                City.objects.count())))
