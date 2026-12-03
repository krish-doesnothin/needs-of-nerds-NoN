from django.conf import settings
from django.db import models

from courses.models import Language


class HandbookEntry(models.Model):
    CATEGORIES = [
        ("syntax", "Syntax reference"),
        ("definitions", "Definitions"),
        ("commands", "Commands"),
        ("snippets", "Code snippets"),
        ("errors", "Common errors"),
        ("concepts", "Concepts"),
        ("notes", "Revision notes"),
        ("interview", "Interview questions"),
    ]

    language = models.ForeignKey(
        Language, on_delete=models.CASCADE, null=True, blank=True, related_name="handbook"
    )
    category = models.CharField(max_length=15, choices=CATEGORIES, default="syntax")
    title = models.CharField(max_length=150)
    summary = models.CharField(max_length=220, blank=True)
    content = models.TextField()
    code = models.TextField(blank=True)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["category", "order", "title"]

    def __str__(self):
        return f"{self.title}"

    @property
    def category_label(self):
        return dict(self.CATEGORIES).get(self.category, "Reference")


class Bookmark(models.Model):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="bookmarks"
    )
    entry = models.ForeignKey(HandbookEntry, on_delete=models.CASCADE, related_name="bookmarks")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ("user", "entry")
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.user} ★ {self.entry}"
