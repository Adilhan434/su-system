from django.core.management.base import BaseCommand
from course.models import Course
from core.utils import unique_slug_generator

class Command(BaseCommand):
    help = 'Fix empty slugs for courses'

    def handle(self, *args, **options):
        courses_without_slug = Course.objects.filter(slug='')
        count = 0
        
        for course in courses_without_slug:
            course.slug = unique_slug_generator(course)
            course.save()
            count += 1
            self.stdout.write(f'Fixed slug for course: {course.title} -> {course.slug}')
        
        self.stdout.write(
            self.style.SUCCESS(f'Successfully fixed {count} course slugs')
        )
