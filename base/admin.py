from django.contrib import admin
from .models import Category, LanguageTopic, ProgrammingLanguage, QuizQuestion, Resource


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ("name", "domain", "slug")
    list_filter = ("domain",)
    prepopulated_fields = {"slug": ("name",)}


@admin.register(Resource)
class ResourceAdmin(admin.ModelAdmin):
    list_display = ("title", "category", "is_featured", "created_at")
    list_filter = ("is_featured", "category__domain", "category")
    search_fields = ("title", "description")
    prepopulated_fields = {"slug": ("title",)}


@admin.register(ProgrammingLanguage)
class ProgrammingLanguageAdmin(admin.ModelAdmin):
    list_display = ("name", "badge", "difficulty", "order")
    prepopulated_fields = {"slug": ("name",)}


@admin.register(LanguageTopic)
class LanguageTopicAdmin(admin.ModelAdmin):
    list_display = ("title", "language", "order", "duration_minutes")
    list_filter = ("language",)


@admin.register(QuizQuestion)
class QuizQuestionAdmin(admin.ModelAdmin):
    list_display = ("topic", "order", "correct_index")
    list_filter = ("topic__language",)
