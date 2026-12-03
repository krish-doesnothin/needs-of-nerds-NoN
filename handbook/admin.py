from django.contrib import admin

from handbook.models import Bookmark, HandbookEntry


@admin.register(HandbookEntry)
class HandbookEntryAdmin(admin.ModelAdmin):
    list_display = ("title", "category", "language", "order")
    list_filter = ("category", "language")
    list_editable = ("order",)
    search_fields = ("title", "summary", "content", "code")


@admin.register(Bookmark)
class BookmarkAdmin(admin.ModelAdmin):
    list_display = ("user", "entry", "created_at")
    search_fields = ("user__username", "entry__title")
