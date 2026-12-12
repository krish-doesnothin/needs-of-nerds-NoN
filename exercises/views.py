"""Exercise Arena views. All checks run on the server. No JavaScript is used."""
import re

from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db.models import Count, Q
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone

from exercises.forms import AnswerForm
from exercises.models import (
    ExerciseAttempt,
    ExerciseCategory,
    ExerciseQuestion,
    ProgrammingLanguage,
    UserProgress,
)
from gamification.service import award_xp, level_number, notify_level_up

DIFFICULTIES = [
    ("all", "All"),
    ("beginner", "Beginner"),
    ("intermediate", "Intermediate"),
    ("advanced", "Advanced"),
]


def normalize(value):
    """Make an answer easy to compare: lower case, single spaces, no end punctuation."""
    text = str(value or "").lower().strip()
    text = re.sub(r"\s+", " ", text)
    return text.strip(" .;,:\"'`")


def answer_is_correct(question, raw_answer):
    """Check one answer on the server. The browser never decides this."""
    raw_answer = str(raw_answer or "").strip()
    if not raw_answer:
        return False
    if question.is_mcq:
        return raw_answer == str(question.correct_answer).strip()

    student = normalize(raw_answer)
    for option in str(question.correct_answer).split("|"):
        option = normalize(option)
        if not option:
            continue
        if student == option:
            return True
        # Longanswers can hold the right words inside a sentence.
        if len(option) > 12 and option in student:
            return True
    return False


def attempts_for(user, language):
    """All attempts of one student for one language, keyed by question id."""
    rows = ExerciseAttempt.objects.filter(
        student=user, question__category__language=language
    )
    return {row.question_id: row for row in rows}


def category_numbers(language, attempts):
    """Per category: total questions and how many the student attempted."""
    numbers = {}
    for row in ExerciseQuestion.objects.filter(
        category__language=language, is_published=True
    ).values("id", "category_id"):
        bucket = numbers.setdefault(row["category_id"], {"total": 0, "attempted": 0})
        bucket["total"] += 1
        if row["id"] in attempts:
            bucket["attempted"] += 1
    return numbers


def percent(part, whole):
    return round(part * 100 / whole, 1) if whole else 0


def refresh_progress(user, language, attempts=None):
    """Keep the summary row in step with the attempts table."""
    attempts = attempts if attempts is not None else attempts_for(user, language)
    questions = list(
        ExerciseQuestion.objects.filter(
            category__language=language, is_published=True
        ).values("id", "category_id")
    )
    total = len(questions)
    attempted = sum(1 for row in questions if row["id"] in attempts)
    correct = sum(
        1 for row in questions if attempts.get(row["id"]) and attempts[row["id"]].is_correct
    )
    categories = {}
    for row in questions:
        bucket = categories.setdefault(row["category_id"], [0, 0])
        bucket[0] += 1
        if row["id"] in attempts:
            bucket[1] += 1
    completed = sum(1 for total_q, done_q in categories.values() if total_q and done_q == total_q)
    progress, _ = UserProgress.objects.get_or_create(student=user, language=language)
    progress.total_categories = len(categories)
    progress.categories_completed = completed
    progress.exercises_attempted = attempted
    progress.exercises_correct = correct
    progress.exercises_incorrect = attempted - correct
    progress.overall_percentage = percent(attempted, total)
    progress.last_activity = timezone.now()
    progress.save()
    return progress


def status_after_attempt(user, question):
    """Award XP once per question, then report how many questions are attempted."""
    language = question.category.language
    attempts = attempts_for(user, language)
    total = ExerciseQuestion.objects.filter(
        category=question.category, is_published=True
    ).count()
    attempted = sum(
        1
        for row in ExerciseQuestion.objects.filter(
            category=question.category, is_published=True
        ).values_list("id", flat=True)
        if row in attempts
    )
    refresh_progress(user, language, attempts)
    return total, attempted


def language_cards(user):
    """One summary row for each active language on the arena page."""
    languages = ProgrammingLanguage.objects.filter(is_active=True).annotate(
        category_total=Count("categories", filter=Q(categories__is_active=True), distinct=True),
        question_total=Count(
            "categories__questions",
            filter=Q(categories__questions__is_published=True),
            distinct=True,
        ),
    )
    counts = {
        row["question__category__language_id"]: row["total"]
        for row in ExerciseAttempt.objects.filter(student=user)
        .values("question__category__language_id")
        .annotate(total=Count("id"))
    }
    cards = []
    for language in languages:
        total = language.question_total
        attempted = counts.get(language.id, 0)
        cards.append(
            {
                "language": language,
                "categories": language.category_total,
                "questions": total,
                "attempted": attempted,
                "percent": percent(attempted, total),
            }
        )
    return cards


@login_required
def arena(request):
    cards = language_cards(request.user)
    totals = {
        "questions": sum(card["questions"] for card in cards),
        "attempted": sum(card["attempted"] for card in cards),
    }
    totals["percent"] = percent(totals["attempted"], totals["questions"])
    return render(request, "exercises/arena.html", {"cards": cards, "totals": totals})


@login_required
def language_detail(request, language_slug):
    language = get_object_or_404(ProgrammingLanguage, slug=language_slug, is_active=True)
    search = (request.GET.get("search") or "").strip()
    categories = language.categories.filter(is_active=True)
    if search:
        categories = categories.filter(name__icontains=search)
    attempts = attempts_for(request.user, language)
    numbers = category_numbers(language, attempts)

    rows = []
    for category in categories:
        numbers.setdefault(category.id, {"total": 0, "attempted": 0})
        data = numbers[category.id]
        rows.append(
            {
                "category": category,
                "total": data["total"],
                "attempted": data["attempted"],
                "done": data["total"] > 0 and data["attempted"] >= data["total"],
                "percent": percent(data["attempted"], data["total"]),
            }
        )

    all_counts = category_numbers(
        language, attempts
    )
    language_total = sum(item["total"] for item in all_counts.values())
    language_attempted = sum(item["attempted"] for item in all_counts.values())
    return render(
        request,
        "exercises/language.html",
        {
            "language": language,
            "languages": ProgrammingLanguage.objects.filter(is_active=True),
            "rows": rows,
            "search": search,
            "done_total": language_attempted,
            "exercise_total": language_total,
            "done_percent": percent(language_attempted, language_total),
            "completed_categories": sum(
                1 for item in all_counts.values() if item["total"] and item["attempted"] >= item["total"]
            ),
        },
    )


@login_required
def category_detail(request, language_slug, category_slug):
    language = get_object_or_404(ProgrammingLanguage, slug=language_slug, is_active=True)
    category = get_object_or_404(
        ExerciseCategory, language=language, slug=category_slug, is_active=True
    )
    difficulty = request.GET.get("difficulty") or "all"
    if difficulty not in dict(DIFFICULTIES):
        difficulty = "all"

    all_questions = list(category.questions.filter(is_published=True))
    questions = [
        question
        for question in all_questions
        if difficulty == "all" or question.difficulty == difficulty
    ]
    attempts = attempts_for(request.user, language)
    attempt_rows = {question.id: attempts.get(question.id) for question in all_questions}
    attempted_count = sum(1 for row in attempt_rows.values() if row)
    total = len(all_questions)
    unlocked = total > 0 and attempted_count >= total

    siblings = list(language.categories.filter(is_active=True))
    numbers = category_numbers(language, attempts)
    sidebar = []
    for index, item in enumerate(siblings):
        data = numbers.get(item.id, {"total": 0, "attempted": 0})
        sidebar.append({"category": item, "data": data, "index": index})

    position = next(
        (index for index, item in enumerate(siblings) if item.id == category.id), None
    )
    previous_category = siblings[position - 1] if position not in (None, 0) else None
    next_category = (
        siblings[position + 1]
        if position is not None and position + 1 < len(siblings)
        else None
    )

    return render(
        request,
        "exercises/category.html",
        {
            "language": language,
            "category": category,
            "languages": ProgrammingLanguage.objects.filter(is_active=True),
            "questions": questions,
            "attempts": attempt_rows,
            "difficulty": difficulty,
            "difficulties": DIFFICULTIES,
            "attempted": attempted_count,
            "total": total,
            "unlocked": unlocked,
            "all_attempted": unlocked,
            "sidebar": sidebar,
            "previous_category": previous_category,
            "next_category": next_category,
            "percent_done": percent(attempted_count, total),
        },
    )


@login_required
def submit_answer(request, language_slug, category_slug):
    language = get_object_or_404(ProgrammingLanguage, slug=language_slug, is_active=True)
    category = get_object_or_404(
        ExerciseCategory, language=language, slug=category_slug, is_active=True
    )
    if request.method != "POST":
        return redirect(category.get_absolute_url())

    question = get_object_or_404(
        ExerciseQuestion, pk=request.POST.get("question_id"), category=category, is_published=True
    )
    form = AnswerForm(request.POST)
    if not form.is_valid():
        messages.warning(request, "Write an answer before you submit.")
        return redirect(category.get_absolute_url())

    submitted = form.cleaned_data["submitted"]
    correct = answer_is_correct(question, submitted)
    level_before = level_number(request.user)

    attempt, created = ExerciseAttempt.objects.get_or_create(
        student=request.user, question=question
    )
    attempt.submitted_answer = submitted
    attempt.is_correct = correct
    attempt.save()

    total, attempted = status_after_attempt(request.user, question)
    if correct:
        award_xp(
            request.user,
            f"exercise:{question.id}",
            "exercise",
            note=f"Solved {question.category.name} exercise",
        )
        messages.success(request, "Correct answer. Well done!")
    else:
        messages.warning(
            request,
            "Answer saved. It is not correct yet. You can try again and update it.",
        )
    if total and attempted >= total:
        messages.info(
            request,
            "You attempted every question in this category. All solutions are now unlocked.",
        )
    notify_level_up(request, level_before)

    target = f"{category.get_absolute_url()}?difficulty={request.POST.get('difficulty', 'all')}"
    return redirect(target)


@login_required
def solutions(request, language_slug, category_slug):
    language = get_object_or_404(ProgrammingLanguage, slug=language_slug, is_active=True)
    category = get_object_or_404(
        ExerciseCategory, language=language, slug=category_slug, is_active=True
    )
    questions = list(category.questions.filter(is_published=True))
    attempts = attempts_for(request.user, language)
    attempted = sum(1 for question in questions if question.id in attempts)
    if not questions or attempted < len(questions):
        messages.error(
            request,
            "You must attempt all questions in this category first. "
            f"Attempted {attempted} of {len(questions)}.",
        )
        return redirect(category.get_absolute_url())

    rows = [
        {"question": question, "attempt": attempts.get(question.id)} for question in questions
    ]
    return render(
        request,
        "exercises/solutions.html",
        {
            "language": language,
            "category": category,
            "languages": ProgrammingLanguage.objects.filter(is_active=True),
            "rows": rows,
            "total": len(questions),
        },
    )


@login_required
def progress(request):
    cards = language_cards(request.user)
    for card in cards:
        language = card["language"]
        attempts = attempts_for(request.user, language)
        card["correct"] = sum(1 for row in attempts.values() if row.is_correct)
        numbers = category_numbers(language, attempts)
        card["completed"] = sum(
            1 for item in numbers.values() if item["total"] and item["attempted"] >= item["total"]
        )
        card["categories_done"] = card["completed"]
    total_questions = sum(card["questions"] for card in cards)
    total_attempted = sum(card["attempted"] for card in cards)
    total_correct = sum(card["correct"] for card in cards)
    recent = (
        ExerciseAttempt.objects.filter(student=request.user)
        .select_related("question__category__language")
        .order_by("-updated_at")[:10]
    )
    return render(
        request,
        "exercises/progress.html",
        {
            "cards": cards,
            "recent": recent,
            "summary": {
                "questions": total_questions,
                "attempted": total_attempted,
                "correct": total_correct,
                "percent": percent(total_attempted, total_questions),
            },
        },
    )
