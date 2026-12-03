from django.contrib import admin

from playgrounds.models import CodeSnippet, Playground


@admin.register(Playground)
class PlaygroundAdmin(admin.ModelAdmin):
    list_display = ("language", "preview_mode", "runtime_note")
    list_filter = ("preview_mode", "language__category")
    search_fields = ("language__name", "instructions")


@admin.register(CodeSnippet)
class CodeSnippetAdmin(admin.ModelAdmin):
    list_display = ("user", "playground", "title", "created_at")
    list_filter = ("playground__language",)
    search_fields = ("user__username", "title")
    readonly_fields = ("created_at",)
