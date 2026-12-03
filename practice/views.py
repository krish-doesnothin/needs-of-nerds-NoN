from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render

from courses.models import Enrollment
from gamification.service import award_xp, level_number, notify_level_up
from practice.models import Problem, Submission


@login_required
def problem_detail(request, pk):
    problem = get_object_or_404(
        Problem.objects.select_related("chapter__language"), pk=pk
    )
    chapter = problem.chapter
    language = chapter.language
    Enrollment.objects.get_or_create(user=request.user, language=language)
    previous = (
        Submission.objects.filter(user=request.user, problem=problem)
        .order_by("-created_at")
        .first()
    )
    if request.method == "POST":
        code = request.POST.get("code", "").strip()
        if not code:
            messages.error(request, "Write some code before submitting.")
        else:
            Submission.objects.create(
                user=request.user,
                problem=problem,
                code=code,
                note="Runtime execution is not enabled on this server.",
            )
            level_before = level_number(request.user)
            award_xp(
                request.user,
                f"problem:{problem.id}",
                "problem",
                note=f"Solved task: {problem.title}",
            )
            notify_level_up(request, level_before)
            messages.success(
                request,
                "Solution saved. Automatic execution is not enabled for "
                f"{language.name} until its runtime is installed and sandboxed.",
            )
            return redirect("practice:problem", pk=problem.id)
    return render(
        request,
        "practice/problem.html",
        {
            "problem": problem,
            "chapter": chapter,
            "language": language,
            "previous": previous,
            "attempts": Submission.objects.filter(user=request.user, problem=problem).count(),
        },
    )


@login_required
def my_submissions(request):
    submissions = (
        Submission.objects.filter(user=request.user)
        .select_related("problem__chapter__language")
        .order_by("-created_at")[:60]
    )
    return render(request, "practice/submissions.html", {"submissions": submissions})
