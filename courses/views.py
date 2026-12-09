from django.contrib import messages
from django.http import Http404
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse

from courses.models import Category, Chapter, Enrollment, Language
from courses.progress import (
    can_open,
    chapter_states,
    ensure_enrollment,
    language_progress,
)
from quizzes.models import QuizAttempt


def course_list(request):
    if not request.user.is_authenticated:
        return redirect("accounts:login")
    categories = Category.objects.prefetch_related("languages").all()
    rows = []
    for category in categories:
        languages = [lang for lang in category.languages.all() if lang.is_published]
        for language in languages:
            language.progress = language_progress(request.user, language)
        rows.append({"category": category, "languages": languages})
    enrolled_ids = set()
    if request.user.is_authenticated:
        enrolled_ids = set(
            Enrollment.objects.filter(user=request.user).values_list("language_id", flat=True)
        )
    return render(
        request,
        "courses/list.html",
        {"rows": rows, "enrolled_ids": enrolled_ids},
    )


def start_course(request, slug):
    if not request.user.is_authenticated:
        return redirect("accounts:login")
    language = get_object_or_404(Language, slug=slug, is_published=True)
    ensure_enrollment(request.user, language)
    states = chapter_states(request.user, language)
    first_open = next((s for s in states if s["unlocked"] and not s["completed"]), None)
    if first_open is not None:
        return redirect(
            "courses:chapter", language.slug, first_open["chapter"].slug
        )
    return redirect("courses:detail", slug=language.slug)


def course_detail(request, slug):
    if not request.user.is_authenticated:
        return redirect("accounts:login")
    language = get_object_or_404(Language, slug=slug, is_published=True)
    states = chapter_states(request.user, language)
    progress = language_progress(request.user, language)
    enrollment = ensure_enrollment(request.user, language)
    quiz_marks = {}
    if request.user.is_authenticated:
        for attempt in QuizAttempt.objects.filter(
            user=request.user, chapter__language=language
        ).order_by("created_at"):
            quiz_marks[attempt.chapter_id] = attempt
    for state in states:
        state["best"] = quiz_marks.get(state["chapter"].id)
    first_open = next((s for s in states if s["unlocked"] and not s["completed"]), None)
    return render(
        request,
        "courses/detail.html",
        {
            "language": language,
            "states": states,
            "progress": progress,
            "enrollment": enrollment,
            "quiz_marks": quiz_marks,
            "first_open": first_open,
            "sections": [
                ("beginner", "Beginner", "The foundations, in the right order."),
                ("intermediate", "Intermediate", "Real structure and working code."),
                ("advanced", "Advanced", "Professional patterns and projects."),
            ],
        },
    )


def chapter_detail(request, language_slug, chapter_slug):
    if not request.user.is_authenticated:
        return redirect("accounts:login")
    language = get_object_or_404(Language, slug=language_slug, is_published=True)
    chapter = get_object_or_404(Chapter, language=language, slug=chapter_slug)
    if not can_open(request.user, chapter):
        messages.warning(
            request, "Finish the previous chapter and its quiz to unlock this one."
        )
        return redirect("courses:detail", slug=language.slug)
    ensure_enrollment(request.user, language)
    chapters = list(language.chapters.all())
    index = chapters.index(chapter)
    previous_chapter = chapters[index - 1] if index > 0 else None
    next_chapter = chapters[index + 1] if index + 1 < len(chapters) else None
    progress_obj = None
    best_attempt = None
    if request.user.is_authenticated:
        progress_obj = chapter.progress.filter(user=request.user).first()
        best_attempt = (
            QuizAttempt.objects.filter(user=request.user, chapter=chapter)
            .order_by("-percent")
            .first()
        )
    return render(
        request,
        "courses/chapter.html",
        {
            "language": language,
            "chapter": chapter,
            "previous_chapter": previous_chapter,
            "next_chapter": next_chapter,
            "progress": progress_obj,
            "best_attempt": best_attempt,
            "difficulty_levels": [
                ("basic", "Basic"),
                ("intermediate", "Intermediate"),
                ("advanced", "Advanced"),
            ],
            "can_go_next": bool(
                (progress_obj and progress_obj.completed)
                or (next_chapter and can_open(request.user, next_chapter))
            ),
        },
    )
