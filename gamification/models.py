from django.conf import settings
from django.db import models
from django.utils import timezone


class Achievement(models.Model):
    METRICS = [
        ("chapters", "Chapters completed"),
        ("quiz_passes", "Quizzes passed"),
        ("perfect_quizzes", "Perfect quiz scores"),
        ("submissions", "Code submissions"),
        ("projects", "Projects completed"),
        ("courses", "Courses completed"),
        ("xp", "Total XP"),
        ("streak", "Day streak"),
    ]

    code = models.SlugField(unique=True)
    name = models.CharField(max_length=80)
    description = models.CharField(max_length=200)
    icon = models.CharField(max_length=8, default="★")
    metric = models.CharField(max_length=20, choices=METRICS, default="chapters")
    threshold = models.PositiveIntegerField(default=1)
    xp_reward = models.PositiveIntegerField(default=0)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["metric", "threshold"]

    def __str__(self):
        return self.name


class UserAchievement(models.Model):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="achievements"
    )
    achievement = models.ForeignKey(Achievement, on_delete=models.CASCADE)
    earned_at = models.DateTimeField(default=timezone.now)

    class Meta:
        unique_together = ("user", "achievement")
        ordering = ["-earned_at"]

    def __str__(self):
        return f"{self.user} earned {self.achievement}"


class XPEvent(models.Model):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="xp_events"
    )
    key = models.CharField(max_length=120)
    kind = models.CharField(max_length=30)
    amount = models.PositiveIntegerField(default=0)
    note = models.CharField(max_length=200, blank=True)
    created_at = models.DateTimeField(default=timezone.now)

    class Meta:
        unique_together = ("user", "key")
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.user} +{self.amount} XP ({self.kind})"
