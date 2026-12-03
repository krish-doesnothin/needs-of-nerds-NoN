from django.contrib import admin

from core.models import Announcement

admin.site.site_header = "Needs Of Nerds — Content Management"
admin.site.site_title = "Needs Of Nerds Admin"
admin.site.index_title = "Manage courses, learners and gamification"


@admin.register(Announcement)
class AnnouncementAdmin(admin.ModelAdmin):
    list_display = ("title", "is_published", "created_at")
    list_editable = ("is_published",)
    search_fields = ("title", "body")
