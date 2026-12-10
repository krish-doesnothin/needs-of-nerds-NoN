from django.contrib import admin
from django.utils.html import format_html

from coursevideo.models import CourseVideo, PlaylistVideo, SavedCourse


class PlaylistVideoInline(admin.TabularInline):
    model = PlaylistVideo
    extra = 0
    can_delete = False
    fields = ("position", "video_id", "title", "thumbnail_preview")
    readonly_fields = ("position", "video_id", "title", "thumbnail_preview")

    def has_add_permission(self, request, obj=None):
        return False

    @admin.display(description="Picture")
    def thumbnail_preview(self, obj):
        return format_html(
            '<img src="{}" alt="" style="width:96px;height:54px;object-fit:cover;border-radius:6px;">',
            obj.thumbnail_url,
        )


@admin.register(CourseVideo)
class CourseVideoAdmin(admin.ModelAdmin):
    inlines = [PlaylistVideoInline]
    actions = ["reload_playlists"]
    list_display = (
        "title",
        "category",
        "content_type",
        "instructor_name",
        "thumbnail",
        "is_published",
        "is_featured",
        "created_at",
    )
    list_filter = ("content_type", "category", "is_published", "is_featured")
    search_fields = ("title", "description", "instructor_name", "youtube_url")
    list_editable = ("is_published", "is_featured")
    readonly_fields = (
        "youtube_video_id",
        "youtube_playlist_id",
        "thumbnail_url",
        "thumbnail_preview",
        "created_at",
        "updated_at",
    )
    fieldsets = (
        ("Course", {"fields": ("title", "description", "category", "instructor_name")}),
        (
            "YouTube link",
            {
                "fields": ("content_type", "youtube_url"),
                "description": (
                    "Paste the full YouTube address. The video ID, the playlist ID and "
                    "the thumbnail are read from it when you save. Do not upload a picture."
                ),
            },
        ),
        (
            "Read from the link",
            {"fields": ("youtube_video_id", "youtube_playlist_id", "thumbnail_url", "thumbnail_preview")},
        ),
        ("Publishing", {"fields": ("is_published", "is_featured", "created_at", "updated_at")}),
    )

    @admin.action(description="Reload the video list of the playlists")
    def reload_playlists(self, request, queryset):
        total = 0
        for course in queryset:
            if course.is_playlist:
                total += course.refresh_playlist()
        self.message_user(request, f"Read {total} video(s) from YouTube.")

    @admin.display(description="Thumbnail")
    def thumbnail(self, obj):
        if not obj.thumbnail_url:
            return "Fallback"
        return format_html(
            '<img src="{}" alt="" style="width:80px;height:45px;object-fit:cover;border-radius:6px;">',
            obj.thumbnail_url,
        )

    @admin.display(description="Preview")
    def thumbnail_preview(self, obj):
        if not obj.thumbnail_url:
            return "No thumbnail from this link. The page shows the fallback picture."
        return format_html(
            '<img src="{}" alt="" style="width:280px;height:158px;object-fit:cover;border-radius:10px;">',
            obj.thumbnail_url,
        )


@admin.register(SavedCourse)
class SavedCourseAdmin(admin.ModelAdmin):
    list_display = ("user", "course", "created_at")
    search_fields = ("user__username", "course__title")
