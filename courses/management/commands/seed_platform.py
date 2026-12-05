"""Populate NEEDS OF NERDS with the authored course catalogue."""
from django.core.management.base import BaseCommand

from core.models import Announcement
from courses.content import COURSES
from courses.content.catalog import ACHIEVEMENTS, CATEGORIES
from courses.content.quizgen import build_questions
from courses.models import Category, Chapter, Language
from gamification.models import Achievement
from handbook.models import HandbookEntry
from quizzes.models import QuizQuestion


class Command(BaseCommand):
    help = "Create or refresh all Needs Of Nerds course content."

    def handle(self, *args, **options):
        self.stdout.write("Seeding categories…")
        categories = {}
        for name, slug, description, order in CATEGORIES:
            category, _ = Category.objects.update_or_create(
                slug=slug,
                defaults={"name": name, "description": description, "order": order},
            )
            categories[slug] = category

        total_chapters = total_questions = 0

        for spec in COURSES:
            language, _ = Language.objects.update_or_create(
                slug=spec["slug"],
                defaults={
                    "name": spec["name"],
                    "category": categories[spec["category"]],
                    "tagline": spec["tagline"],
                    "description": spec["description"],
                    "difficulty": spec["difficulty"],
                    "icon": spec["icon"],
                    "accent": spec["accent"],
                    "estimated_hours": spec["hours"],
                    "order": COURSES.index(spec) + 1,
                    "is_published": True,
                },
            )

            all_terms = [term for chapter in spec["chapters"] for term in chapter["terms"]]
            chapter_objects = []

            for index, chapter in enumerate(spec["chapters"], start=1):
                chapter_obj, _ = Chapter.objects.update_or_create(
                    language=language,
                    slug=chapter["slug"],
                    defaults={
                        "title": chapter["title"],
                        "section": chapter["section"],
                        "order": index,
                        "objectives": chapter["objectives"],
                        "explanation": chapter["explanation"],
                        "syntax": chapter["syntax"],
                        "example_code": chapter["example_code"],
                        "example_output": chapter["example_output"],
                        "real_world": chapter["real_world"],
                        "mistakes": chapter["mistakes"],
                        "notes": chapter["notes"],
                        "summary": chapter["summary"],
                        "terms": chapter["terms"],
                    },
                )
                chapter_objects.append(chapter_obj)
                total_chapters += 1

                questions = build_questions(chapter, all_terms, index)
                for order, question in enumerate(questions, start=1):
                    QuizQuestion.objects.update_or_create(
                        chapter=chapter_obj,
                        order=order,
                        defaults={
                            "kind": question["kind"],
                            "prompt": question["prompt"],
                            "code": question.get("code", ""),
                            "choices": question["choices"],
                            "correct_index": question["correct_index"],
                            "explanation": question["explanation"],
                            "concept": question["concept"],
                        },
                    )
                    total_questions += 1
                # Remove quiz items beyond the current authored length.
                QuizQuestion.objects.filter(chapter=chapter_obj, order__gt=len(questions)).delete()

            self._seed_handbook(language, spec)
            self.stdout.write(
                f"  {language.name}: {len(chapter_objects)} chapters"
            )

        self._seed_achievements()
        self._seed_announcements()

        self.stdout.write(
            self.style.SUCCESS(
                f"Done: {Language.objects.count()} courses, {total_chapters} chapters, "
                f"{total_questions} quiz questions, "
                f"{HandbookEntry.objects.count()} handbook entries."
            )
        )

    def _seed_handbook(self, language, spec):
        """Create the section rows only; the PDF link is added by the admin."""
        entries = [
            ("syntax", f"{language.name} syntax reference", "Syntax used across this course, chapter by chapter.", 1),
            ("definitions", f"{language.name} key definitions", "Every important term defined in this course.", 2),
            ("errors", f"{language.name} common errors", "Mistakes learners hit most often, and how to avoid them.", 3),
            ("notes", f"{language.name} revision notes", "A one-line summary of every chapter for quick revision.", 4),
            ("interview", f"{language.name} interview questions", "Concept questions with answers from the chapter quizzes.", 5),
        ]
        for category, title, summary, order in entries:
            HandbookEntry.objects.update_or_create(
                language=language,
                category=category,
                title=title,
                defaults={
                    "summary": summary[:220],
                    "order": order,
                },
            )

    def _seed_achievements(self):
        for order, (code, name, description, icon, metric, threshold, xp, _) in enumerate(
            ACHIEVEMENTS, start=1
        ):
            Achievement.objects.update_or_create(
                code=code,
                defaults={
                    "name": name,
                    "description": description,
                    "icon": icon,
                    "metric": metric,
                    "threshold": threshold,
                    "xp_reward": xp,
                    "order": order,
                },
            )

    def _seed_announcements(self):
        Announcement.objects.get_or_create(
            title="Welcome to Needs Of Nerds",
            defaults={
                "body": (
                    "Start with any language: chapter one is always open. Pass each chapter quiz "
                    "with 60% or more to unlock the next chapter and earn XP."
                ),
                "is_published": True,
            },
        )
