from accounts.models import get_profile
from courses.models import Language
from gamification.models import UserAchievement
from practice.services import daily_challenge


def platform(request):
    context = {
        "site_name": "Needs Of Nerds",
        "tagline": "Think. Code. Create. Conquer.",
    }
    if request.user.is_authenticated:
        profile = get_profile(request.user)
        context["profile"] = profile
        context["level"] = profile.level_info()
        context["sidebar_courses"] = Language.objects.filter(
            enrollments__user=request.user
        ).select_related("category")[:6]
        context["badge_count"] = UserAchievement.objects.filter(user=request.user).count()
        context["challenge"] = daily_challenge(request.user)
    return context
