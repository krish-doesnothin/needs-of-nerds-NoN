from django.conf import settings
from django.db import models
from django.urls import reverse

from courses.models import Language


class Project(models.Model):
    LEVELS = [
        ("beginner", "Beginner"),
        ("intermediate", "Intermediate"),
        ("advanced", "Advanced"),
    ]

    title = models.CharField(max_length=140)
    slug = models.SlugField(unique=True)
    level = models.CharField(max_length=15, choices=LEVELS, default="beginner")
    language = models.ForeignKey(
        Language, on_delete=models.SET_NULL, null=True, blank=True, related_name="projects"
    )
    tagline = models.CharField(max_length=160, blank=True)
    description = models.TextField()
    technologies = models.CharField(max_length=160)
    objectives = models.JSONField(default=list)
    concepts = models.JSONField(default=list)
    steps = models.JSONField(default=list)
    code_example = models.TextField(blank=True)
    expected_output = models.TextField(blank=True)
    estimated_hours = models.PositiveIntegerField(default=6)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["level", "order", "title"]

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return reverse("projects:detail", args=[self.slug])

    @property
    def level_label(self):
        return dict(self.LEVELS).get(self.level, "Beginner")


class ProjectProgress(models.Model):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="project_progress"
    )
    project = models.ForeignKey(Project, on_delete=models.CASCADE, related_name="progress")
    completed = models.BooleanField(default=False)
    completed_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        unique_together = ("user", "project")

    def __str__(self):
        return f"{self.user} · {self.project}"
