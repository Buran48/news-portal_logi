from django.core.management.base import BaseCommand, CommandError
from news.models import Post, Category


class Command(BaseCommand):
    help = 'удалить все новости'

    def add_arguments(self, parser):
        parser.add_argument('category', type=str)

    def handle(self, *args, **options):
        answer = input(f'подтвердить  удаление всех новостей из категории {options["category"]}? да/нет: ')

        if answer != 'да':
            self.stdout.write(self.style.ERROR('отмена'))
            return

        try:
            category = Category.objects.get(name=options['category'])
            Post.objects.filter(categories=category).delete()
            self.stdout.write(self.style.SUCCESS(f'удалены все новости из категории {category.name}'))
        except Category.DoesNotExist:
            self.stdout.write(self.style.ERROR(f'категории {options["category"]} нет'))