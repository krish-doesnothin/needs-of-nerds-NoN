from django.contrib import admin
from django.utils.html import format_html

from handbook.models import Bookmark, HandbookEntry


@admin.register(HandbookEntry)
class HandbookEntryAdmin(admin.ModelAdmin):
    list_display = ("title", "category", "language", "pdf_link", "pdf_url", "order")
    list_display_links = ("title",)
    list_editable = ("pdf_url", "order")
    list_filter = ("category", "language")
    search_fields = ("title", "summary", "pdf_url")
    fieldsets = (
        (
            "Section",
            {"fields": ("language", "category", "title", "summary", "order")},
        ),
        (
            "PDF handbook",
            {
                "fields": ("pdf_url",),
                "description": (
                    "Paste the share link from Google Drive or MediaFire. Admin can also "
                    "paste links straight into the PDF column on the list page."
                ),
            },
        ),
    )

    @admin.display(description="PDF")
    def pdf_link(self, obj):
        if not obj.pdf_url:
            return "— not added"
        return format_html(
            '<a href="{}" target="_blank" rel="noopener">{}</a>',
            obj.pdf_url,
            f"Open ({obj.pdf_source})",
        )


@admin.register(Bookmark)
class BookmarkAdmin(admin.ModelAdmin):
    list_display = ("user", "entry", "created_at")
    search_fields = ("user__username", "entry__title")
