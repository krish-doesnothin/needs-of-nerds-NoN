"""Load the exercise question bank from exercises/data into the database."""
from django.core.management.base import BaseCommand
from django.db import transaction
from django.utils.text import slugify

from exercises.data import LANGUAGES
from exercises.models import ExerciseCategory, ExerciseQuestion, ProgrammingLanguage


class Command(BaseCommand):
    help = "Load the exercise categories and question bank for every language."

    def add_arguments(self, parser):
        parser.add_argument(
            "--prune",
            action="store_true",
            help="Delete questions that are no longer in the bank.",
        )

    @transaction.atomic
    def handle(self, *args, **options):
        language_count = question_count = 0
        for order, data in enumerate(LANGUAGES, start=1):
            language, _ = ProgrammingLanguage.objects.update_or_create(
                slug=data["slug"],
                defaults={
                    "name": data["name"],
                    "description": data.get("description", ""),
                    "icon": data.get("icon", "<>"),
                    "accent": data.get("accent", "#762EFF"),
                    "order": order,
                    "is_active": True,
                },
            )
            language_count += 1

            for category_order, (name, items) in enumerate(data["categories"], start=1):
                category, _ = ExerciseCategory.objects.update_or_create(
                    language=language,
                    slug=slugify(name)[:50],
                    defaults={"name": name, "order": category_order, "is_active": True},
                )
                keep = []
                for question_order, item in enumerate(items, start=1):
                    answer = str(item["answer"])
                    options_list = item.get("options") or []
                    if options_list:
                        lowered = [option.lower() for option in options_list]
                        if answer.lower() not in lowered:
                            self.stderr.write(
                                f"Option missing for: {item['text'][:60]} ({answer})"
                            )
                            answer = "0"
                        else:
                            answer = str(lowered.index(answer.lower()))
                    question, _ = ExerciseQuestion.objects.update_or_create(
                        category=category,
                        order=question_order,
                        defaults={
                            "title": item["text"][:190],
                            "question_text": item["text"],
                            "code": item.get("code", ""),
                            "question_type": item["kind"],
                            "difficulty": item["difficulty"],
                            "options": options_list,
                            "correct_answer": answer,
                            "solution_code": item.get("solution", ""),
                            "explanation": item.get("why", ""),
                            "expected_output": item.get("expected", ""),
                            "is_published": True,
                        },
                    )
                    keep.append(question.pk)
                    question_count += 1

                if options["prune"]:
                    category.questions.exclude(pk__in=keep).delete()

        self.stdout.write(
            self.style.SUCCESS(
                f"Loaded {language_count} languages and {question_count} questions."
            )
        )
