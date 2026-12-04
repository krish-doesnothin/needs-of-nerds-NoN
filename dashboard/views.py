from django.contrib.auth.decorators import login_required, user_passes_test
from django.db.models import Count
from django.shortcuts import render

from accounts.models import Profile
from accounts.models import get_profile
from core.models import Announcement
from courses.models import Chapter, ChapterProgress, Enrollment, Language
from gamification.service import recent_xp
from practice.models import Problem, Submission
from projects_app.models import Project
from quizzes.models import QuizAttempt


@login_required
def home(request):
    profile = get_profile(request.user)
    level = profile.level_info()
    enrollments = list(
        Enrollment.objects.filter(user=request.user).select_related(
            "language", "language__category"
        )
    )
    for enrollment in enrollments:
        enrollment.done = enrollment.completed_count
        enrollment.total = enrollment.total_chapters
        enrollment.percent_value = enrollment.percent
        enrollment.next = enrollment.next_chapter
        enrollment.bar_width = f"{enrollment.percent_value}%"
    done_total = sum(e.done for e in enrollments)
    all_total = sum(e.total for e in enrollments)
    overall = int(done_total * 100 / all_total) if all_total else 0

    recent_chapters = ChapterProgress.objects.filter(
        user=request.user, completed=True
    ).select_related("chapter__language")[:5]

    context = {
        "profile": profile,
        "level": level,
        "enrollments": enrollments,
        "overall": overall,
        "done_total": done_total,
        "all_total": all_total,
        "recent_chapters": recent_chapters,
        "xp_events": recent_xp(request.user, 5),
        "announcements": Announcement.objects.filter(is_published=True)[:2],
    }
    return render(request, "dashboard/home.html", context)


@user_passes_test(lambda u: u.is_staff)
def manage(request):
    learners = Profile.objects.select_related("user").order_by("-xp")[:8]
    attempts = QuizAttempt.objects.select_related("user", "chapter")[:10]
    submissions = Submission.objects.select_related("user", "problem")[:10]
    context = {
        "counts": {
            "languages": Language.objects.count(),
            "chapters": Chapter.objects.count(),
            "problems": Problem.objects.count(),
            "quizzes": QuizAttempt.objects.count(),
            "students": Profile.objects.count(),
            "projects": Project.objects.count(),
            "submissions": Submission.objects.count(),
            "enrollments": Enrollment.objects.count(),
        },
        "learners": learners,
        "attempts": attempts,
        "submissions": submissions,
        "announcements": Announcement.objects.all()[:5],
        "pass_rate": round(
            100
            * (QuizAttempt.objects.filter(passed=True).count() or 0)
            / (QuizAttempt.objects.count() or 1)
        ),
        "popular": Language.objects.annotate(learners=Count("enrollments")).order_by("-learners")[:6],
    }
    return render(request, "dashboard/manage.html", context)
