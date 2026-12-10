from django.db import models
from django.urls import reverse

from courses.models import Language


class Project(models.Model):
    SECTIONS = [
        ("intermediate", "Intermediate"),
    ]

    language = models.ForeignKey(Language, on_delete=models.CASCADE, related_name="projects")
    title = models.CharField(max_length=140)
    slug = models.SlugField()
    section = models.CharField(max_length=20, choices=SECTIONS, default="intermediate")
    problem_statement = models.TextField(unique=True)
    requirements = models.JSONField(default=list, blank=True)
    stretch_goal = models.TextField(blank=True)
    solution = models.TextField(blank=True)
    order = models.PositiveIntegerField(default=1)

    class Meta:
        ordering = ["language", "order"]
        unique_together = ("language", "slug")

    def __str__(self):
        return f"{self.language.name} · {self.title}"

    def get_absolute_url(self):
        return reverse("projects:detail", args=[self.language.slug, self.slug])
