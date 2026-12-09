from django.conf import settings
from django.db import models
from django.urls import reverse


class Category(models.Model):
    name = models.CharField(max_length=60, unique=True)
    slug = models.SlugField(unique=True)
    description = models.CharField(max_length=200, blank=True)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["order", "name"]
        verbose_name_plural = "categories"

    def __str__(self):
        return self.name


class Language(models.Model):
    LEVELS = [
        ("Beginner", "Beginner friendly"),
        ("Intermediate", "Intermediate"),
        ("Advanced", "Advanced"),
    ]

    category = models.ForeignKey(Category, on_delete=models.PROTECT, related_name="languages")
    name = models.CharField(max_length=60, unique=True)
    slug = models.SlugField(unique=True)
    tagline = models.CharField(max_length=120)
    description = models.TextField()
    difficulty = models.CharField(max_length=20, choices=LEVELS, default="Beginner")
    icon = models.CharField(max_length=16, default="<>")
    accent = models.CharField(max_length=20, default="#762EFF")
    estimated_hours = models.PositiveIntegerField(default=20)
    order = models.PositiveIntegerField(default=0)
    is_published = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["order", "name"]

    def __str__(self):
        return self.name

    def get_absolute_url(self):
        return reverse("courses:detail", args=[self.slug])

    @property
    def chapter_count(self):
        return self.chapters.count()


class Chapter(models.Model):
    SECTIONS = [
        ("beginner", "Beginner"),
        ("intermediate", "Intermediate"),
        ("advanced", "Advanced"),
    ]

    language = models.ForeignKey(Language, on_delete=models.CASCADE, related_name="chapters")
    title = models.CharField(max_length=140)
    slug = models.SlugField()
    section = models.CharField(max_length=20, choices=SECTIONS, default="beginner")
    order = models.PositiveIntegerField(default=1)
    objectives = models.JSONField(default=list, blank=True)
    explanation = models.TextField()
    syntax = models.TextField(blank=True)
    example_code = models.TextField(blank=True)
    example_output = models.TextField(blank=True)
    real_world = models.TextField(blank=True)
    mistakes = models.JSONField(default=list, blank=True)
    notes = models.JSONField(default=list, blank=True)
    summary = models.TextField(blank=True)
    terms = models.JSONField(default=list, blank=True)

    class Meta:
        ordering = ["language", "order"]
        unique_together = ("language", "slug")

    def __str__(self):
        return f"{self.language.name} · {self.title}"

    def get_absolute_url(self):
        return reverse(
            "courses:chapter", args=[self.language.slug, self.slug]
        )

    @property
    def section_label(self):
        return dict(self.SECTIONS).get(self.section, "Beginner")

    @property
    def minutes(self):
        return 12 + min(20, len(self.explanation) // 400)


class Enrollment(models.Model):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="enrollments"
    )
    language = models.ForeignKey(Language, on_delete=models.CASCADE, related_name="enrollments")
    last_chapter = models.ForeignKey(
        Chapter, on_delete=models.SET_NULL, null=True, blank=True, related_name="+"
    )
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ("user", "language")
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.user} → {self.language}"

    @property
    def completed_count(self):
        return ChapterProgress.objects.filter(
            user=self.user, chapter__language=self.language, completed=True
        ).count()

    @property
    def total_chapters(self):
        return self.language.chapters.count()

    @property
    def percent(self):
        total = self.total_chapters
        return int(self.completed_count * 100 / total) if total else 0

    @property
    def next_chapter(self):
        from courses.progress import chapter_states

        for state in chapter_states(self.user, self.language):
            if state["unlocked"] and not state["completed"]:
                return state["chapter"]
        return None


class ChapterProgress(models.Model):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="chapter_progress"
    )
    chapter = models.ForeignKey(Chapter, on_delete=models.CASCADE, related_name="progress")
    completed = models.BooleanField(default=False)
    completed_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        unique_together = ("user", "chapter")

    def __str__(self):
        return f"{self.user} · {self.chapter.title} ({'done' if self.completed else 'open'})"
