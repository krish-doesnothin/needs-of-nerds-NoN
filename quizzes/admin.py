from django.contrib import admin

from quizzes.models import QuizAttempt, QuizQuestion


class QuizQuestionInline(admin.StackedInline):
    model = QuizQuestion
    extra = 0
    fields = ("order", "kind", "prompt", "code", "choices", "correct_index", "explanation", "concept")


@admin.register(QuizQuestion)
class QuizQuestionAdmin(admin.ModelAdmin):
    list_display = ("chapter", "order", "kind", "concept", "correct_index")
    list_filter = ("kind", "chapter__language")
    search_fields = ("prompt", "concept")


@admin.register(QuizAttempt)
class QuizAttemptAdmin(admin.ModelAdmin):
    list_display = ("user", "chapter", "score", "total", "percent", "passed", "created_at")
    list_filter = ("passed", "chapter__language")
    search_fields = ("user__username", "chapter__title")
    readonly_fields = ("user", "chapter", "score", "total", "percent", "passed", "answers", "created_at")
