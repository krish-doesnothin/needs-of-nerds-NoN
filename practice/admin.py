from django.contrib import admin

from practice.models import Problem, Submission


class ProblemInline(admin.TabularInline):
    model = Problem
    extra = 0
    fields = ("order", "title", "difficulty", "statement", "sample_input", "sample_output")


@admin.register(Problem)
class ProblemAdmin(admin.ModelAdmin):
    list_display = ("title", "chapter", "difficulty", "order")
    list_filter = ("difficulty", "chapter__language")
    search_fields = ("title", "statement", "concepts")


@admin.register(Submission)
class SubmissionAdmin(admin.ModelAdmin):
    list_display = ("user", "problem", "status", "created_at")
    list_filter = ("status", "problem__chapter__language")
    search_fields = ("user__username", "problem__title")
    readonly_fields = ("user", "problem", "code", "created_at")
