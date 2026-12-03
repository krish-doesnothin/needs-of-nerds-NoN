"""Populate NEEDS OF NERDS with the authored course catalogue."""
from django.core.management.base import BaseCommand

from core.models import Announcement
from courses.content import COURSES
from courses.content.catalog import ACHIEVEMENTS, CATEGORIES, PROJECTS
from courses.content.quizgen import build_questions
from courses.models import Category, Chapter, Language
from gamification.models import Achievement
from handbook.models import HandbookEntry
from playgrounds.models import Playground
from practice.models import Problem
from projects_app.models import Project
from quizzes.models import QuizQuestion

RUNTIME_NOTES = {
    "python": "Python execution is disabled in this deployment. Saved code is stored for review until a sandboxed runner exists.",
    "html": "Markup preview renders in a sandboxed iframe with scripts blocked. Nothing is executed on the server.",
    "css": "CSS preview renders inside a sandboxed iframe. No server-side execution happens.",
}


def runtime_note(language):
    if language.slug in RUNTIME_NOTES:
        return RUNTIME_NOTES[language.slug]
    return (
        f"{language.name} needs its compiler or interpreter installed inside a sandboxed "
        "worker before code can run. This editor saves and stores submissions only."
    )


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

        total_chapters = total_problems = total_questions = 0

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

                for problem in chapter["problems"]:
                    starter = (
                        f"{spec['comment']} {problem['title']}\n"
                        f"{spec['comment']} {problem['statement']}\n\n"
                    )
                    Problem.objects.update_or_create(
                        chapter=chapter_obj,
                        title=problem["title"],
                        defaults={
                            "difficulty": problem["difficulty"],
                            "statement": problem["statement"],
                            "input_format": problem["input_format"],
                            "output_format": problem["output_format"],
                            "sample_input": problem["sample_input"],
                            "sample_output": problem["sample_output"],
                            "hints": problem["hints"],
                            "concepts": problem["concepts"],
                            "starter_code": starter,
                            "order": problem["order"],
                        },
                    )
                    total_problems += 1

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

            self._seed_playground(language, spec, chapter_objects)
            self._seed_handbook(language, spec)
            self.stdout.write(
                f"  {language.name}: {len(chapter_objects)} chapters, "
                f"{sum(c['problems'].__len__() for c in spec['chapters'])} tasks"
            )

        self._seed_projects()
        self._seed_achievements()
        self._seed_announcements()

        self.stdout.write(
            self.style.SUCCESS(
                f"Done: {Language.objects.count()} courses, {total_chapters} chapters, "
                f"{total_problems} problems, {total_questions} quiz questions, "
                f"{HandbookEntry.objects.count()} handbook entries."
            )
        )

    def _seed_playground(self, language, spec, chapter_objects):
        first = spec["chapters"][0]
        preview_mode = "markup" if language.slug in {"html", "css"} else "code"
        Playground.objects.update_or_create(
            language=language,
            defaults={
                "template_code": first["example_code"],
                "sample_input": first["problems"][0]["sample_input"] if first["problems"] else "",
                "expected_output": first["example_output"],
                "instructions": (
                    f"Write and store {language.name} programs. Save snippets to build a personal "
                    "library; reset restores the starter program."
                ),
                "runtime_note": runtime_note(language),
                "preview_mode": preview_mode,
            },
        )

    def _seed_handbook(self, language, spec):
        chapters = spec["chapters"]
        syntax = "\n\n".join(ch["syntax"] for ch in chapters[:6])
        definitions = "\n".join(
            f"{term['term']} — {term['meaning']}"
            for chapter in chapters
            for term in chapter["terms"]
        )
        errors = "\n".join(f"- {mistake}" for chapter in chapters for mistake in chapter["mistakes"])
        notes = "\n".join(f"- {chapter['summary']}" for chapter in chapters)
        interview = "\n\n".join(
            f"Q: {question['prompt']}\nA: {question['choices'][question['correct_index']]}\n"
            f"{question['explanation']}"
            for chapter in chapters
            for question in chapter["quiz"][:1]
        )

        entries = [
            ("syntax", f"{language.name} syntax reference", "The syntax used across this course, chapter by chapter.", syntax, 1),
            ("definitions", f"{language.name} key definitions", "Every important term defined in this course.", definitions, 2),
            ("errors", f"{language.name} common errors", "Mistakes learners hit most often, and how to avoid them.", errors, 3),
            ("notes", f"{language.name} revision notes", "A one-line summary of every chapter for quick revision.", notes, 4),
            ("interview", f"{language.name} interview questions", "Concept questions with answers drawn from the chapter quizzes.", interview, 5),
        ]
        for category, title, summary, content, order in entries:
            HandbookEntry.objects.update_or_create(
                language=language,
                category=category,
                title=title,
                defaults={
                    "summary": summary[:220],
                    "content": content,
                    "order": order,
                    "code": syntax if category == "syntax" else "",
                },
            )

    def _seed_projects(self):
        for data in PROJECTS:
            language = None
            if data.get("language"):
                language = Language.objects.filter(slug=data["language"]).first()
            Project.objects.update_or_create(
                slug=data["slug"],
                defaults={
                    "title": data["title"],
                    "level": data["level"],
                    "language": language,
                    "tagline": data["tagline"],
                    "description": data["description"],
                    "technologies": data["technologies"],
                    "objectives": data["objectives"],
                    "concepts": data["concepts"],
                    "steps": data["steps"],
                    "code_example": data["code_example"],
                    "expected_output": data["expected_output"],
                    "estimated_hours": data["estimated_hours"],
                    "order": data["order"],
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
        Announcement.objects.get_or_create(
            title="About code execution",
            defaults={
                "body": (
                    "Submissions are stored in your account. Automatic execution is disabled until "
                    "each language runtime is installed inside a sandboxed worker, so the platform "
                    "never shows a result it did not actually produce."
                ),
                "is_published": True,
            },
        )
