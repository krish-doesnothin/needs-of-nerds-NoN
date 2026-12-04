from accounts.models import get_profile
from courses.models import Language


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
    return context
