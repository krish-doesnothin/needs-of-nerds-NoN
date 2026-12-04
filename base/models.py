from django.db import models
from django.utils.text import slugify


def unique_slug_for(instance, value, model_cls, max_length=50):
    base_slug = slugify(value)[:max_length] or "item"
    slug = base_slug
    counter = 1
    while model_cls.objects.filter(slug=slug).exclude(pk=instance.pk).exists():
        suffix = f"-{counter}"
        slug = f"{base_slug[: max_length - len(suffix)]}{suffix}"
        counter += 1
    return slug


class Category(models.Model):
    DOMAIN_CHOICES = [
        ("software", "Software & Code"),
        ("electronics", "Electronics & IoT"),
        ("mechanical", "Mechanical & CAD"),
        ("math", "Math & Simulation"),
        ("general", "General Engineering"),
    ]

    name = models.CharField(max_length=100)
    slug = models.SlugField(blank=True, unique=True)
    domain = models.CharField(
        choices=DOMAIN_CHOICES, default="general", max_length=30
    )
    description = models.TextField(blank=True)

    class Meta:
        verbose_name_plural = "Categories"
        ordering = ["name"]

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = unique_slug_for(self, self.name, Category)
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.name} ({self.get_domain_display()})"


class Resource(models.Model):
    category = models.ForeignKey(
        Category, on_delete=models.CASCADE, related_name="resources"
    )
    title = models.CharField(max_length=200)
    slug = models.SlugField(blank=True, unique=True)
    description = models.TextField()
    link = models.URLField(
        help_text="Direct URL to documentation, tool, or repo", max_length=500
    )
    is_featured = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-created_at"]

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = unique_slug_for(self, self.title, Resource)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.title


class ProgrammingLanguage(models.Model):
    name = models.CharField(max_length=80)
    slug = models.SlugField(blank=True, unique=True)
    badge = models.CharField(max_length=16, default="CODE")
    accent_color = models.CharField(max_length=20, default="#10b981")
    difficulty = models.CharField(max_length=40, default="Beginner Friendly")
    tagline = models.CharField(max_length=250)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["order", "name"]

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = unique_slug_for(self, self.name, ProgrammingLanguage)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name


class LanguageTopic(models.Model):
    language = models.ForeignKey(
        ProgrammingLanguage, on_delete=models.CASCADE, related_name="topics"
    )
    title = models.CharField(max_length=160)
    slug = models.SlugField(max_length=100)
    order = models.PositiveIntegerField(default=1)
    duration_minutes = models.PositiveIntegerField(default=15)
    summary = models.TextField()
    explanation = models.TextField()
    key_points = models.JSONField(default=list)
    code_example = models.TextField()
    code_output = models.TextField(blank=True)

    class Meta:
        ordering = ["language", "order", "id"]
        unique_together = [("language", "slug")]

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)[:100] or "topic"
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.language.name}: {self.title}"


class QuizQuestion(models.Model):
    topic = models.ForeignKey(
        LanguageTopic, on_delete=models.CASCADE, related_name="questions"
    )
    order = models.PositiveIntegerField(default=1)
    question = models.TextField()
    code_snippet = models.TextField(blank=True)
    options = models.JSONField(default=list)
    correct_index = models.PositiveIntegerField(default=0)
    explanation = models.TextField()

    class Meta:
        ordering = ["topic", "order", "id"]

    def __str__(self):
        return f"[{self.topic.language.name} - {self.topic.title}] Q{self.order}"
