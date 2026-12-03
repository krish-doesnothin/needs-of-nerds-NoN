from django.contrib import admin

from courses.models import Category, Chapter, ChapterProgress, Enrollment, Language


class ChapterInline(admin.StackedInline):
    model = Chapter
    extra = 0
    fields = (
        "title", "slug", "section", "order", "objectives", "explanation",
        "syntax", "example_code", "example_output", "real_world",
        "mistakes", "notes", "summary", "terms",
    )


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ("name", "order", "description")
    list_editable = ("order",)
    prepopulated_fields = {"slug": ("name",)}


@admin.register(Language)
class LanguageAdmin(admin.ModelAdmin):
    list_display = ("name", "category", "difficulty", "chapter_count", "estimated_hours", "is_published", "order")
    list_filter = ("category", "difficulty", "is_published")
    list_editable = ("is_published", "order", "difficulty")
    search_fields = ("name", "tagline", "description")
    prepopulated_fields = {"slug": ("name",)}
    inlines = [ChapterInline]
    fieldsets = (
        ("Identity", {"fields": ("name", "slug", "category", "icon", "accent")}),
        ("Copy", {"fields": ("tagline", "description")}),
        ("Course settings", {"fields": ("difficulty", "estimated_hours", "order", "is_published")}),
    )
    def chapter_count(self, obj):
        return obj.chapters.count()
    chapter_count.short_description = "Chapters"


@admin.register(Chapter)
class ChapterAdmin(admin.ModelAdmin):
    list_display = ("title", "language", "section", "order")
    list_filter = ("language", "section")
    search_fields = ("title", "explanation")
    list_editable = ("order", "section")
    prepopulated_fields = {"slug": ("title",)}


@admin.register(Enrollment)
class EnrollmentAdmin(admin.ModelAdmin):
    list_display = ("user", "language", "created_at")
    list_filter = ("language",)
    search_fields = ("user__username",)


@admin.register(ChapterProgress)
class ChapterProgressAdmin(admin.ModelAdmin):
    list_display = ("user", "chapter", "completed", "completed_at")
    list_filter = ("completed", "chapter__language")
    search_fields = ("user__username", "chapter__title")
