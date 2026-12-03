from django.contrib.auth.decorators import login_required
from django.db.models import Sum
from django.shortcuts import render
from django.utils import timezone

from accounts.models import Profile
from gamification.models import Achievement, UserAchievement, XPEvent


def _board(days):
    since = timezone.now() - timezone.timedelta(days=days)
    rows = (
        XPEvent.objects.filter(created_at__gte=since)
        .values("user__username", "user__profile__display_name", "user_id")
        .annotate(points=Sum("amount"))
        .order_by("-points")[:10]
    )
    board = []
    for index, row in enumerate(rows, start=1):
        profile = Profile.objects.filter(user_id=row["user_id"]).first()
        board.append(
            {
                "rank": index,
                "name": row["user__profile__display_name"] or row["user__username"],
                "points": row["points"],
                "initials": profile.initials if profile else "NN",
                "level": profile.level_info()["name"] if profile else "Beginner",
            }
        )
    return board


@login_required
def leaderboard(request):
    weekly = _board(7)
    monthly = _board(30)
    my_weekly = (
        XPEvent.objects.filter(user=request.user, created_at__gte=timezone.now() - timezone.timedelta(days=7))
        .aggregate(total=Sum("amount"))["total"]
        or 0
    )
    my_monthly = (
        XPEvent.objects.filter(user=request.user, created_at__gte=timezone.now() - timezone.timedelta(days=30))
        .aggregate(total=Sum("amount"))["total"]
        or 0
    )
    return render(
        request,
        "gamification/leaderboard.html",
        {"weekly": weekly, "monthly": monthly, "my_weekly": my_weekly, "my_monthly": my_monthly},
    )


@login_required
def achievements(request):
    unlocked = {
        ua.achievement_id: ua
        for ua in UserAchievement.objects.filter(user=request.user).select_related("achievement")
    }
    rows = []
    for achievement in Achievement.objects.all():
        rows.append({"achievement": achievement, "earned": unlocked.get(achievement.id)})
    return render(
        request,
        "gamification/achievements.html",
        {"rows": rows, "earned_count": len(unlocked), "total": len(rows)},
    )
