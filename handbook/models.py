import re
from urllib.parse import parse_qs, urlparse

from django.conf import settings
from django.db import models

from courses.models import Language

DRIVE_PATH_RE = re.compile(r"/(file|document|presentation|spreadsheets)/d/([A-Za-z0-9_-]+)")


class HandbookEntry(models.Model):
    CATEGORIES = [
        ("Web dev", "Web dev"),
        ("Practice", "Practice"),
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
    content = models.TextField(blank=True)
    code = models.TextField(blank=True)
    pdf_url = models.URLField(
        max_length=500,
        blank=True,
        help_text=(
            "Paste a MediaFire or Google Drive share link. Students see this PDF "
            "for this section. Leave blank until the PDF is ready."
        ),
    )
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["category", "order", "title"]

    def __str__(self):
        return f"{self.title}"

    @property
    def category_label(self):
        return dict(self.CATEGORIES).get(self.category, "Reference")

    @property
    def has_pdf(self):
        return bool(self.pdf_url)

    @property
    def pdf_source(self):
        host = (urlparse(self.pdf_url).netloc or "").lower()
        if "drive.google.com" in host or "docs.google.com" in host:
            return "Google Drive"
        if "mediafire.com" in host:
            return "MediaFire"
        return host.replace("www.", "") or "PDF"

    @property
    def embed_url(self):
        """Google Drive links can be shown inline; other hosts open in a new tab."""
        if not self.pdf_url:
            return ""
        parsed = urlparse(self.pdf_url)
        host = (parsed.netloc or "").lower()
        if "docs.google.com" in host or "drive.google.com" in host:
            match = DRIVE_PATH_RE.search(parsed.path)
            if match:
                kind, file_id = match.group(1), match.group(2)
                if kind == "document":
                    return f"https://docs.google.com/document/d/{file_id}/preview"
                if kind == "spreadsheets":
                    return f"https://docs.google.com/spreadsheets/d/{file_id}/preview"
                if kind == "presentation":
                    return f"https://docs.google.com/presentation/d/{file_id}/preview"
                return f"https://drive.google.com/file/d/{file_id}/preview"
            file_id = parse_qs(parsed.query).get("id", [""])[0]
            if file_id:
                return f"https://drive.google.com/file/d/{file_id}/preview"
        return ""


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
