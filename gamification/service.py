"""All XP logic lives here: the server stays authoritative."""
from django.db import transaction
from django.db.models import F

from accounts.models import Profile

XP = {
    "chapter": 25,
    "quiz_pass": 20,
    "quiz_perfect": 15,
    "exercise": 10,
}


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
    return created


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
