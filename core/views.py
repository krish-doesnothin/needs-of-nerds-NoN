from django.shortcuts import render

from courses.models import Chapter, Language
from gamification.models import Achievement
from handbook.models import HandbookEntry
from practice.models import Problem
from projects_app.models import Project


def landing(request):
    languages = Language.objects.filter(is_published=True).select_related("category")
    featured = languages.order_by("order")[:8]
    stats = {
        "languages": languages.count(),
        "chapters": Chapter.objects.count(),
        "problems": Problem.objects.count(),
        "projects": Project.objects.count(),
        "handbook": HandbookEntry.objects.count(),
    }
    return render(
        request,
        "core/landing.html",
        {
            "languages": featured,
            "all_languages": languages,
            "stats": stats,
            "projects": Project.objects.select_related("language")[:3],
            "achievements": Achievement.objects.order_by("order")[:4],
        },
    )
