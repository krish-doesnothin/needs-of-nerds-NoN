from django.conf import settings
from django.db import models
from django.urls import reverse


class ProgrammingLanguage(models.Model):
    name = models.CharField(max_length=50, unique=True)
    slug = models.SlugField(unique=True)
    description = models.TextField(blank=True)
    icon = models.CharField(max_length=16, default="<>")
    accent = models.CharField(max_length=20, default="#762EFF")
    order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["order", "name"]

    def __str__(self):
        return self.name

    def get_absolute_url(self):
        return reverse("exercises:language", args=[self.slug])

    @property
    def category_count(self):
        return self.categories.filter(is_active=True).count()

    @property
    def question_count(self):
        return ExerciseQuestion.objects.filter(
            category__language=self, is_published=True
        ).count()


class ExerciseCategory(models.Model):
    language = models.ForeignKey(
        ProgrammingLanguage, on_delete=models.CASCADE, related_name="categories"
    )
    name = models.CharField(max_length=100)
    slug = models.SlugField()
    description = models.TextField(blank=True)
    order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["language", "order", "name"]
        unique_together = ("language", "slug")
        verbose_name_plural = "exercise categories"

    def __str__(self):
        return f"{self.language.name} · {self.name}"

    def get_absolute_url(self):
        return reverse("exercises:category", args=[self.language.slug, self.slug])

    @property
    def question_count(self):
        return self.questions.filter(is_published=True).count()


class ExerciseQuestion(models.Model):
    KINDS = [
        ("mcq", "Multiple choice"),
        ("fill", "Fill in the blanks"),
        ("predict", "Predict the output"),
        ("find_error", "Find the error"),
        ("complete_code", "Complete the code"),
        ("write", "Write a program"),
        ("conceptual", "Conceptual"),
        ("debug", "Debugging"),
    ]
    DIFFICULTIES = [
        ("beginner", "Beginner"),
        ("intermediate", "Intermediate"),
        ("advanced", "Advanced"),
    ]

    category = models.ForeignKey(
        ExerciseCategory, on_delete=models.CASCADE, related_name="questions"
    )
    title = models.CharField(max_length=200)
    question_text = models.TextField()
    # Code shown with the question (predict output, find error, debugging).
    code = models.TextField(blank=True)
    question_type = models.CharField(max_length=20, choices=KINDS, default="conceptual")
    difficulty = models.CharField(
        max_length=20, choices=DIFFICULTIES, default="beginner"
    )
    # For multiple choice questions: a list of option texts. The answer is the
    # index of the correct option, stored in correct_answer.
    options = models.JSONField(default=list, blank=True)
    correct_answer = models.TextField(
        help_text="Multiple choice: index of the right option (0-3). "
        "Other types: the answer text. Use | between accepted answers."
    )
    solution_code = models.TextField(blank=True)
    explanation = models.TextField(blank=True)
    expected_output = models.TextField(blank=True)
    source_reference = models.URLField(blank=True)
    is_published = models.BooleanField(default=True)
    order = models.PositiveIntegerField(default=1)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["category", "order", "id"]

    def __str__(self):
        return self.title

    @property
    def is_mcq(self):
        return self.question_type == "mcq"

    @property
    def correct_display(self):
        if self.is_mcq:
            try:
                return self.options[int(self.correct_answer)]
            except (ValueError, TypeError, IndexError):
                return ""
        return self.correct_answer

    @property
    def difficulty_class(self):
        return {
            "beginner": "basic",
            "intermediate": "intermediate",
            "advanced": "advanced",
        }.get(self.difficulty, "muted")


class ExerciseAttempt(models.Model):
    student = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="exercise_attempts"
    )
    question = models.ForeignKey(
        ExerciseQuestion, on_delete=models.CASCADE, related_name="attempts"
    )
    submitted_answer = models.TextField(blank=True)
    is_correct = models.BooleanField(default=False)
    attempted_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        unique_together = ("student", "question")
        ordering = ["-updated_at"]

    def __str__(self):
        return f"{self.student} → {self.question}"

    @property
    def answer_display(self):
        question = self.question
        if question.is_mcq:
            try:
                return question.options[int(self.submitted_answer)]
            except (ValueError, TypeError, IndexError):
                return "No answer"
        return self.submitted_answer


class UserProgress(models.Model):
    student = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="exercise_progress"
    )
    language = models.ForeignKey(
        ProgrammingLanguage, on_delete=models.CASCADE, related_name="progress"
    )
    categories_completed = models.IntegerField(default=0)
    total_categories = models.IntegerField(default=0)
    exercises_attempted = models.IntegerField(default=0)
    exercises_correct = models.IntegerField(default=0)
    exercises_incorrect = models.IntegerField(default=0)
    overall_percentage = models.FloatField(default=0.0)
    last_activity = models.DateTimeField(auto_now=True)

    class Meta:
        unique_together = ("student", "language")
        verbose_name_plural = "user progress"

    def __str__(self):
        return f"{self.student} · {self.language} · {self.overall_percentage}%"
