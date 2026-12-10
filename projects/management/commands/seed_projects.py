"""Create or refresh the intermediate projects for every language."""
from django.core.management.base import BaseCommand
from django.utils.text import slugify

from courses.models import Language
from projects.content import PROJECTS
from projects.models import Project
from projects.solutions import SOLUTIONS


class Command(BaseCommand):
    help = "Seed intermediate projects for each language."

    def handle(self, *args, **options):
        total = 0
        for language_name, items in PROJECTS:
            language = Language.objects.filter(name=language_name).first()
            if language is None:
                self.stdout.write(f"  skipped (language not found): {language_name}")
                continue
            for order, (title, statement, requirements, stretch) in enumerate(items, start=1):
                Project.objects.update_or_create(
                    language=language,
                    slug=slugify(title),
                    defaults={
                        "title": title,
                        "section": "intermediate",
                        "problem_statement": statement,
                        "requirements": requirements,
                        "stretch_goal": stretch,
                        "solution": SOLUTIONS.get((language_name, title), ""),
                        "order": order,
                    },
                )
                total += 1
        self.stdout.write(self.style.SUCCESS(f"Seeded {total} projects."))
