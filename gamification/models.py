from django.conf import settings
from django.db import models
from django.utils import timezone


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
