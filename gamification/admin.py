from django.contrib import admin

from gamification.models import Achievement, UserAchievement, XPEvent


@admin.register(Achievement)
class AchievementAdmin(admin.ModelAdmin):
    list_display = ("name", "metric", "threshold", "xp_reward", "icon")
    list_editable = ("threshold", "xp_reward")
    prepopulated_fields = {"code": ("name",)}


@admin.register(UserAchievement)
class UserAchievementAdmin(admin.ModelAdmin):
    list_display = ("user", "achievement", "earned_at")
    list_filter = ("achievement",)
    search_fields = ("user__username",)


@admin.register(XPEvent)
class XPEventAdmin(admin.ModelAdmin):
    list_display = ("user", "kind", "amount", "key", "created_at")
    list_filter = ("kind",)
    search_fields = ("user__username", "key", "note")
