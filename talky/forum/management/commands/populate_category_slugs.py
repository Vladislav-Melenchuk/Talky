from django.core.management.base import BaseCommand
from django.utils.text import slugify
from forum.models import Category
from uuid import uuid4


class Command(BaseCommand):
    help = 'Populate missing slugs for Category objects'

    def handle(self, *args, **options):
        categories = Category.objects.filter(slug='')
        total = categories.count()
        if total == 0:
            self.stdout.write(self.style.SUCCESS('No categories found without slugs.'))
            return

        self.stdout.write(f'Found {total} categories without slug. Populating...')
        for cat in categories:
            base = slugify(cat.title)
            if not base:
                base = uuid4().hex[:8]
            slug = base
            counter = 1
            while Category.objects.filter(slug=slug).exists():
                slug = f'{base}-{counter}'
                counter += 1
            cat.slug = slug
            cat.save()

        self.stdout.write(self.style.SUCCESS(f'Populated slugs for {total} categories.'))
