from django.contrib import admin

from gamification.models import XPEvent


@admin.register(XPEvent)
class XPEventAdmin(admin.ModelAdmin):
    list_display = ("user", "kind", "amount", "key", "created_at")
    list_filter = ("kind",)
    search_fields = ("user__username", "key", "note")
