from django.contrib import admin

from accounts.models import Profile


@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ("user", "name", "xp", "streak", "last_active", "created_at")
    search_fields = ("user__username", "user__email", "display_name")
    list_filter = ("country",)
    readonly_fields = ("created_at",)
