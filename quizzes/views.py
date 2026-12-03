from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone

from courses.models import Chapter, ChapterProgress
from courses.progress import can_open
from gamification.service import (
    award_xp,
    evaluate_achievements,
    level_number,
    notify_level_up,
)
from quizzes.models import QuizAttempt

PASS_PERCENT = 60


@login_required
def take_quiz(request, chapter_id):
    chapter = get_object_or_404(
        Chapter.objects.select_related("language"), pk=chapter_id
    )
    if not can_open(request.user, chapter):
        messages.warning(request, "That chapter is locked. Finish the previous quiz first.")
        return redirect("courses:detail", slug=chapter.language.slug)
    questions = list(chapter.questions.all())
    if not questions:
        messages.info(request, "This chapter has no quiz questions yet.")
        return redirect("courses:chapter", language_slug=chapter.language.slug, chapter_slug=chapter.slug)

    if request.method == "POST":
        answers = []
        score = 0
        for question in questions:
            raw = request.POST.get(f"q{question.id}", "")
            try:
                chosen = int(raw)
            except (TypeError, ValueError):
                chosen = -1
            correct = chosen == question.correct_index
            if correct:
                score += 1
            answers.append(
                {
                    "question_id": question.id,
                    "prompt": question.prompt,
                    "chosen": chosen,
                    "chosen_text": (
                        question.choices[chosen]
                        if 0 <= chosen < len(question.choices)
                        else "No answer"
                    ),
                    "correct_text": question.correct_choice,
                    "correct": correct,
                    "explanation": question.explanation,
                    "concept": question.concept,
                }
            )
        total = len(questions)
        percent = round(score * 100 / total)
        passed = percent >= PASS_PERCENT
        level_before = level_number(request.user)
        attempt = QuizAttempt.objects.create(
            user=request.user,
            chapter=chapter,
            score=score,
            total=total,
            percent=percent,
            passed=passed,
            answers=answers,
        )
        if passed:
            progress, _ = ChapterProgress.objects.get_or_create(
                user=request.user, chapter=chapter
            )
            if not progress.completed:
                progress.completed = True
                progress.completed_at = timezone.now()
                progress.save(update_fields=["completed", "completed_at"])
            award_xp(request.user, f"chapter:{chapter.id}", "chapter", note=f"Completed {chapter.title}")
            award_xp(request.user, f"quiz:{chapter.id}", "quiz_pass", note=f"Passed {chapter.title} quiz")
            if percent == 100:
                award_xp(request.user, f"quiz-perfect:{chapter.id}", "quiz_perfect", note=f"Perfect score on {chapter.title}")
            messages.success(request, f"You passed with {percent}%. Chapter unlocked!")
        else:
            messages.warning(
                request,
                f"You scored {percent}%. You need {PASS_PERCENT}% to unlock the next chapter — review and retry.",
            )
        evaluate_achievements(request.user)
        if passed:
            notify_level_up(request, level_before)
        return redirect("quizzes:result", attempt_id=attempt.id)

    best = (
        QuizAttempt.objects.filter(user=request.user, chapter=chapter)
        .order_by("-percent")
        .first()
    )
    return render(
        request,
        "quizzes/take.html",
        {
            "chapter": chapter,
            "language": chapter.language,
            "questions": questions,
            "pass_percent": PASS_PERCENT,
            "best": best,
            "attempt_count": QuizAttempt.objects.filter(user=request.user, chapter=chapter).count(),
        },
    )


@login_required
def quiz_result(request, attempt_id):
    attempt = get_object_or_404(
        QuizAttempt.objects.select_related("chapter__language"),
        pk=attempt_id,
        user=request.user,
    )
    chapter = attempt.chapter
    later = chapter.language.chapters.filter(order__gt=chapter.order).order_by("order")
    next_chapter = later.first() if attempt.passed else None
    return render(
        request,
        "quizzes/result.html",
        {"attempt": attempt, "next_chapter": next_chapter},
    )
