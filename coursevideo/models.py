from django.conf import settings
from django.db import models
from django.urls import reverse

from coursevideo.youtube import read_link, video_thumbnail
from coursevideo.youtube_playlist import fetch_playlist_items


class CourseVideo(models.Model):
    CATEGORIES = [
        ("python", "Python"),
        ("java", "Java"),
        ("c", "C"),
        ("cpp", "C++"),
        ("javascript", "JavaScript"),
        ("html-css", "HTML & CSS"),
        ("sql", "SQL"),
        ("other", "Other"),
    ]
    TYPES = [
        ("playlist", "YouTube Playlist"),
        ("video", "Individual YouTube Video"),
    ]

    title = models.CharField(max_length=160)
    description = models.TextField(blank=True)
    category = models.CharField(max_length=20, choices=CATEGORIES, default="python")
    content_type = models.CharField(max_length=10, choices=TYPES, default="playlist")
    youtube_url = models.URLField(
        max_length=500,
        help_text="Paste the YouTube playlist or video address. The IDs and the thumbnail are read from it.",
    )
    youtube_video_id = models.CharField(max_length=20, blank=True, editable=False)
    youtube_playlist_id = models.CharField(max_length=60, blank=True, editable=False)
    thumbnail_url = models.URLField(max_length=300, blank=True, editable=False)
    instructor_name = models.CharField(max_length=120, blank=True)
    is_published = models.BooleanField(default=True)
    is_featured = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-created_at"]
        verbose_name = "course video"
        verbose_name_plural = "course videos"

    def __str__(self):
        return f"{self.title} ({self.get_content_type_display()})"

    def save(self, *args, **kwargs):
        video_id, playlist_id, thumbnail, _error = read_link(
            self.youtube_url, self.content_type
        )
        previous_playlist_id = ""
        if self.pk:
            previous_playlist_id = (
                CourseVideo.objects.filter(pk=self.pk)
                .values_list("youtube_playlist_id", flat=True)
                .first()
                or ""
            )
        self.youtube_video_id = video_id
        self.youtube_playlist_id = playlist_id
        self.thumbnail_url = thumbnail
        super().save(*args, **kwargs)

        if self.content_type != "playlist" and self.pk:
            self.playlist_items.all().delete()
            return
        # Read the video list once, when the playlist is new or has changed.
        if playlist_id and playlist_id != previous_playlist_id:
            self.refresh_playlist()

    def refresh_playlist(self):
        """Read the playlist page again and replace the stored video list.

        Returns the number of videos now stored. On a network or page error the
        old list is kept and 0 is returned.
        """
        if not self.youtube_playlist_id or not self.pk:
            return 0
        items = fetch_playlist_items(self.youtube_playlist_id)
        if not items:
            return 0
        self.playlist_items.all().delete()
        PlaylistVideo.objects.bulk_create(
            [
                PlaylistVideo(
                    course=self,
                    video_id=item["video_id"],
                    title=item["title"][:250],
                    position=index,
                )
                for index, item in enumerate(items)
            ]
        )
        # The picture of the first video in the playlist is the playlist cover.
        thumbnail = video_thumbnail(items[0]["video_id"])
        if thumbnail and thumbnail != self.thumbnail_url:
            self.thumbnail_url = thumbnail
            CourseVideo.objects.filter(pk=self.pk).update(thumbnail_url=thumbnail)
        return len(items)

    def get_absolute_url(self):
        return reverse("coursevideo:detail", args=[self.pk])

    @property
    def category_label(self):
        return dict(self.CATEGORIES).get(self.category, "Other")

    @property
    def type_label(self):
        return "Playlist" if self.content_type == "playlist" else "Video"

    @property
    def is_playlist(self):
        return self.content_type == "playlist" and bool(self.youtube_playlist_id)

    @property
    def embed_url(self):
        """Player address for the iframe. Empty when the link is not usable."""
        if self.content_type == "playlist" and self.youtube_playlist_id:
            if self.youtube_video_id:
                # Keep the playlist, but start at the video in the link.
                return (
                    "https://www.youtube.com/embed/"
                    f"{self.youtube_video_id}?list={self.youtube_playlist_id}"
                )
            return f"https://www.youtube.com/embed/videoseries?list={self.youtube_playlist_id}"
        if self.youtube_video_id:
            return f"https://www.youtube.com/embed/{self.youtube_video_id}"
        return ""

    def player_url(self, video_id=""):
        """Player address that plays one video of this playlist."""
        if self.content_type == "playlist" and self.youtube_playlist_id and video_id:
            return f"https://www.youtube.com/embed/{video_id}?list={self.youtube_playlist_id}"
        return self.embed_url

    @property
    def has_thumbnail(self):
        return bool(self.thumbnail_url)


class PlaylistVideo(models.Model):
    """One video inside a YouTube playlist course."""

    course = models.ForeignKey(
        CourseVideo, on_delete=models.CASCADE, related_name="playlist_items"
    )
    video_id = models.CharField(max_length=20)
    title = models.CharField(max_length=250, blank=True)
    position = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["position"]
        unique_together = ("course", "video_id")
        verbose_name = "playlist video"
        verbose_name_plural = "playlist videos"

    def __str__(self):
        return f"{self.position + 1}. {self.title or self.video_id}"

    @property
    def thumbnail_url(self):
        return f"https://img.youtube.com/vi/{self.video_id}/mqdefault.jpg"


class SavedCourse(models.Model):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="saved_courses"
    )
    course = models.ForeignKey(
        CourseVideo, on_delete=models.CASCADE, related_name="saves"
    )
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ("user", "course")
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.user} ★ {self.course}"
