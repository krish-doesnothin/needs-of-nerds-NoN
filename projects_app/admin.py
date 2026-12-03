from django.contrib import admin

from projects_app.models import Project, ProjectProgress


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ("title", "level", "language", "estimated_hours", "order")
    list_filter = ("level", "language")
    list_editable = ("order", "level")
    search_fields = ("title", "description", "technologies")
    prepopulated_fields = {"slug": ("title",)}


@admin.register(ProjectProgress)
class ProjectProgressAdmin(admin.ModelAdmin):
    list_display = ("user", "project", "completed", "completed_at")
    list_filter = ("completed", "project__level")
    search_fields = ("user__username", "project__title")
