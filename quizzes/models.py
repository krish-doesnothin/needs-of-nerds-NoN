from django.conf import settings
from django.db import models

from courses.models import Chapter


class QuizQuestion(models.Model):
    KINDS = [
        ("mcq", "Multiple choice"),
        ("output", "Output prediction"),
        ("concept", "Conceptual"),
        ("code", "Code understanding"),
    ]

    chapter = models.ForeignKey(Chapter, on_delete=models.CASCADE, related_name="questions")
    kind = models.CharField(max_length=12, choices=KINDS, default="mcq")
    prompt = models.TextField()
    code = models.TextField(blank=True)
    choices = models.JSONField(default=list)
    correct_index = models.PositiveSmallIntegerField(default=0)
    explanation = models.TextField(blank=True)
    concept = models.CharField(max_length=80, blank=True)
    order = models.PositiveIntegerField(default=1)

    class Meta:
        ordering = ["chapter", "order"]

    def __str__(self):
        return f"{self.chapter} Q{self.order}"

    @property
    def correct_choice(self):
        try:
            return self.choices[self.correct_index]
        except (IndexError, TypeError):
            return ""


class QuizAttempt(models.Model):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="quiz_attempts"
    )
    chapter = models.ForeignKey(Chapter, on_delete=models.CASCADE, related_name="attempts")
    score = models.PositiveIntegerField(default=0)
    total = models.PositiveIntegerField(default=0)
    percent = models.PositiveIntegerField(default=0)
    passed = models.BooleanField(default=False)
    answers = models.JSONField(default=list)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.user} · {self.chapter} · {self.percent}%"

    @property
    def weak_concepts(self):
        concepts = []
        for answer in self.answers:
            if not answer.get("correct") and answer.get("concept"):
                if answer["concept"] not in concepts:
                    concepts.append(answer["concept"])
        return concepts
