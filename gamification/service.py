"""All XP, streak and achievement logic lives here: the server stays authoritative."""
from django.db import transaction
from django.db.models import F
from django.utils import timezone

from accounts.models import Profile

XP = {
    "chapter": 25,
    "quiz_pass": 20,
    "quiz_perfect": 15,
    "problem": 15,
    "project": 120,
    "challenge": 30,
}


def touch_streak(profile):
    today = timezone.localdate()
    if profile.last_active == today:
        return
    if profile.last_active == today - timezone.timedelta(days=1):
        profile.streak += 1
    else:
        profile.streak = 1
    profile.last_active = today
    profile.save(update_fields=["streak", "last_active"])


@transaction.atomic
def award_xp(user, key, kind, amount=None, note=""):
    """Award XP once per unique key so repeating an action cannot farm points."""
    from gamification.models import XPEvent

    amount = XP.get(kind, 10) if amount is None else amount
    event, created = XPEvent.objects.get_or_create(
        user=user, key=key,
        defaults={"kind": kind, "amount": amount, "note": note},
    )
    profile, _ = Profile.objects.get_or_create(user=user)
    if created:
        Profile.objects.filter(pk=profile.pk).update(xp=F("xp") + amount)
        profile.refresh_from_db()
    touch_streak(profile)
    evaluate_achievements(user, profile)
    return created


def evaluate_achievements(user, profile=None):
    """Unlock achievements whose criteria is met. Returns the newly earned ones."""
    from courses.models import ChapterProgress, Enrollment
    from gamification.models import Achievement, UserAchievement
    from practice.models import Submission
    from projects_app.models import ProjectProgress
    from quizzes.models import QuizAttempt

    profile = profile or Profile.objects.get_or_create(user=user)[0]
    stats = {
        "chapters": ChapterProgress.objects.filter(user=user, completed=True).count(),
        "quiz_passes": QuizAttempt.objects.filter(user=user, passed=True).count(),
        "perfect_quizzes": QuizAttempt.objects.filter(user=user, percent=100).count(),
        "submissions": Submission.objects.filter(user=user).count(),
        "projects": ProjectProgress.objects.filter(user=user, completed=True).count(),
        "xp": profile.xp,
        "streak": profile.streak,
    }
    finished = 0
    for enrollment in Enrollment.objects.filter(user=user).select_related("language"):
        total = enrollment.language.chapters.count()
        done = ChapterProgress.objects.filter(
            user=user, chapter__language=enrollment.language, completed=True
        ).count()
        if total and done >= total:
            finished += 1
    stats["courses"] = finished

    earned = []
    for achievement in Achievement.objects.all():
        if stats.get(achievement.metric, 0) < achievement.threshold:
            continue
        if UserAchievement.objects.filter(user=user, achievement=achievement).exists():
            continue
        UserAchievement.objects.create(user=user, achievement=achievement)
        earned.append(achievement)
        if achievement.xp_reward:
            Profile.objects.filter(pk=profile.pk).update(xp=F("xp") + achievement.xp_reward)
            profile.refresh_from_db()
    return earned


def level_number(user):
    return Profile.objects.get_or_create(user=user)[0].level_info()["number"]


def notify_level_up(request, before):
    """Queue a message when an award pushed the learner into a new level."""
    from django.contrib import messages

    profile = Profile.objects.get_or_create(user=request.user)[0]
    info = profile.level_info()
    if info["number"] > before:
        messages.success(
            request,
            f"Level up! You are now {info['label']} with {profile.xp} XP.",
        )
    return info


def recent_xp(user, limit=8):
    from gamification.models import XPEvent

    return XPEvent.objects.filter(user=user).order_by("-created_at")[:limit]
