from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone

from gamification.service import award_xp, level_number, notify_level_up
from projects_app.models import Project, ProjectProgress

LEVELS = [
    ("beginner", "Beginner", "Small programs that prove the basics."),
    ("intermediate", "Intermediate", "Multi-feature apps with real logic."),
    ("advanced", "Advanced", "Portfolio-grade systems."),
]


@login_required
def project_list(request):
    level = request.GET.get("level", "all")
    projects = Project.objects.select_related("language")
    if level in {"beginner", "intermediate", "advanced"}:
        projects = projects.filter(level=level)
    completed = set(
        ProjectProgress.objects.filter(user=request.user, completed=True).values_list(
            "project_id", flat=True
        )
    )
    return render(
        request,
        "projects/list.html",
        {
            "projects": projects,
            "completed": completed,
            "levels": LEVELS,
            "active_level": level,
            "completed_count": len(completed),
            "total": Project.objects.count(),
        },
    )


@login_required
def project_detail(request, slug):
    project = get_object_or_404(Project.objects.select_related("language"), slug=slug)
    progress, _ = ProjectProgress.objects.get_or_create(user=request.user, project=project)
    if request.method == "POST":
        if not progress.completed:
            progress.completed = True
            progress.completed_at = timezone.now()
            progress.save(update_fields=["completed", "completed_at"])
            level_before = level_number(request.user)
            award_xp(
                request.user, f"project:{project.id}", "project",
                note=f"Completed project: {project.title}",
            )
            notify_level_up(request, level_before)
            messages.success(request, f"Project marked complete. +120 XP for {project.title}.")
        else:
            messages.info(request, "This project is already in your completed list.")
        return redirect("projects:detail", slug=project.slug)
    return render(request, "projects/detail.html", {"project": project, "progress": progress})
