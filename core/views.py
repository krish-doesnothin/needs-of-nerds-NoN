from django.shortcuts import redirect, render

from courses.models import Chapter, Language
from handbook.models import HandbookEntry


def landing(request):
    languages = Language.objects.filter(is_published=True).select_related("category")
    featured = languages.order_by("order")[:8]
    stats = {
        "languages": languages.count(),
        "chapters": Chapter.objects.count(),
        "handbook": HandbookEntry.objects.count(),
    }
    return render(
        request,
        "core/landing.html",
        {
            "languages": featured,
            "all_languages": languages,
            "stats": stats,
        },
    )


def go(request):
    if request.user.is_authenticated:
        return redirect("dashboard:home")
    return redirect("accounts:login")
