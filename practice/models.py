from django.conf import settings
from django.db import models

from courses.models import Chapter


class Problem(models.Model):
    LEVELS = [
        ("basic", "Basic"),
        ("intermediate", "Intermediate"),
        ("advanced", "Advanced"),
    ]

    chapter = models.ForeignKey(Chapter, on_delete=models.CASCADE, related_name="problems")
    title = models.CharField(max_length=160)
    difficulty = models.CharField(max_length=15, choices=LEVELS, default="basic")
    statement = models.TextField()
    input_format = models.CharField(max_length=200, blank=True)
    output_format = models.CharField(max_length=200, blank=True)
    sample_input = models.TextField(blank=True)
    sample_output = models.TextField(blank=True)
    hints = models.JSONField(default=list)
    concepts = models.CharField(max_length=160, blank=True)
    starter_code = models.TextField(blank=True)
    order = models.PositiveIntegerField(default=1)

    class Meta:
        ordering = ["chapter", "order"]

    def __str__(self):
        return f"{self.chapter} · {self.title}"

    def get_absolute_url(self):
        from django.urls import reverse

        return reverse("practice:problem", args=[self.pk])


class Submission(models.Model):
    STATUS = [
        ("stored", "Stored for review"),
        ("reviewed", "Reviewed by mentor"),
    ]

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="submissions"
    )
    problem = models.ForeignKey(Problem, on_delete=models.CASCADE, related_name="submissions")
    code = models.TextField()
    status = models.CharField(max_length=15, choices=STATUS, default="stored")
    note = models.CharField(max_length=240, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.user} → {self.problem.title}"
