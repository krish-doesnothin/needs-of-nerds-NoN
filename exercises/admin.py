from django.contrib import admin

from exercises.models import (
    ExerciseAttempt,
    ExerciseCategory,
    ExerciseQuestion,
    ProgrammingLanguage,
    UserProgress,
)


class ExerciseCategoryInline(admin.TabularInline):
    model = ExerciseCategory
    extra = 0
    fields = ("name", "slug", "order", "is_active")


@admin.register(ProgrammingLanguage)
class ProgrammingLanguageAdmin(admin.ModelAdmin):
    list_display = ("name", "slug", "order", "is_active", "created_at")
    list_filter = ("is_active",)
    search_fields = ("name", "description")
    prepopulated_fields = {"slug": ("name",)}
    inlines = [ExerciseCategoryInline]


@admin.register(ExerciseCategory)
class ExerciseCategoryAdmin(admin.ModelAdmin):
    list_display = ("language", "name", "order", "is_active")
    list_filter = ("language", "is_active")
    search_fields = ("name",)
    ordering = ("language", "order")
    prepopulated_fields = {"slug": ("name",)}


@admin.register(ExerciseQuestion)
class ExerciseQuestionAdmin(admin.ModelAdmin):
    list_display = (
        "title",
        "category",
        "difficulty",
        "question_type",
        "order",
        "is_published",
    )
    list_filter = ("difficulty", "question_type", "category__language", "is_published")
    search_fields = ("title", "question_text", "explanation")
    list_editable = ("is_published",)
    fieldsets = (
        (None, {"fields": ("category", "title", "order", "is_published")}),
        ("Question", {"fields": ("question_text", "question_type", "difficulty")}),
        ("Answer", {"fields": ("options", "correct_answer")}),
        ("Solution", {"fields": ("solution_code", "explanation", "expected_output")}),
        ("Extra", {"fields": ("source_reference",)}),
    )


@admin.register(ExerciseAttempt)
class ExerciseAttemptAdmin(admin.ModelAdmin):
    list_display = ("student", "question", "is_correct", "updated_at")
    list_filter = ("is_correct", "question__category__language")
    search_fields = ("student__username", "question__title")
    readonly_fields = ("student", "question", "attempted_at", "updated_at")


@admin.register(UserProgress)
class UserProgressAdmin(admin.ModelAdmin):
    list_display = (
        "student",
        "language",
        "exercises_attempted",
        "exercises_correct",
        "categories_completed",
        "overall_percentage",
        "last_activity",
    )
    list_filter = ("language",)
    search_fields = ("student__username",)
