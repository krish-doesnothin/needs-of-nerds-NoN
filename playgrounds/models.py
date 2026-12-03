from django.conf import settings
from django.db import models

from courses.models import Language


class Playground(models.Model):
    language = models.OneToOneField(
        Language, on_delete=models.CASCADE, related_name="playground"
    )
    template_code = models.TextField()
    sample_input = models.TextField(blank=True)
    expected_output = models.TextField(blank=True)
    instructions = models.TextField(blank=True)
    runtime_note = models.CharField(max_length=240, blank=True)
    preview_mode = models.CharField(
        max_length=12,
        choices=[("code", "Code only"), ("markup", "HTML/CSS preview")],
        default="code",
    )

    def __str__(self):
        return f"{self.language.name} playground"


class CodeSnippet(models.Model):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="snippets"
    )
    playground = models.ForeignKey(
        Playground, on_delete=models.CASCADE, related_name="snippets"
    )
    title = models.CharField(max_length=80, blank=True)
    code = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.user} · {self.playground.language.name}"
