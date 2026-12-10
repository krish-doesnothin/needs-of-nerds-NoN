from django.contrib import admin

from projects.models import Project


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ("title", "language", "section", "order")
    list_filter = ("language", "section")
    list_editable = ("order",)
    search_fields = ("title", "problem_statement")
    prepopulated_fields = {"slug": ("title",)}
    ordering = ("language", "order")
    fieldsets = (
        (None, {"fields": ("language", "title", "slug", "section", "order")}),
        ("Content", {"fields": ("problem_statement", "requirements", "stretch_goal")}),
        ("Solution", {"fields": ("solution",)}),
    )
