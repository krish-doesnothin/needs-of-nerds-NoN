from django.http import Http404
from django.shortcuts import get_object_or_404, redirect, render

from courses.models import Language
from projects.models import Project


def project_list(request):
    if not request.user.is_authenticated:
        return redirect("accounts:login")
    languages = (
        Language.objects.filter(is_published=True, projects__isnull=False)
        .distinct()
        .order_by("order", "name")
    )
    rows = []
    for language in languages:
        rows.append(
            {
                "language": language,
                "projects": list(language.projects.all()),
            }
        )
    return render(request, "projects/list.html", {"rows": rows})


def project_detail(request, language_slug, project_slug):
    if not request.user.is_authenticated:
        return redirect("accounts:login")
    language = get_object_or_404(Language, slug=language_slug, is_published=True)
    project = get_object_or_404(Project, language=language, slug=project_slug)
    if not project:
        raise Http404
    siblings = list(language.projects.all())
    return render(
        request,
        "projects/detail.html",
        {"language": language, "project": project, "siblings": siblings},
    )
