import json
from django.test import Client, TestCase
from django.urls import reverse
from .models import Category, LanguageTopic, ProgrammingLanguage, QuizQuestion, Resource
from .seed_data import ensure_seeded


class NeedsOfNerdsLanguageHubTests(TestCase):
    def setUp(self):
        ensure_seeded(force=True)
        self.client = Client()

    def test_seed_data_intact_and_topic_quizzes_present(self):
        domains = set(Category.objects.values_list("domain", flat=True))
        self.assertEqual(
            domains,
            {"software", "electronics", "mechanical", "math", "general"},
        )
        self.assertGreaterEqual(Resource.objects.count(), 35)
        self.assertEqual(ProgrammingLanguage.objects.count(), 6)
        self.assertGreaterEqual(LanguageTopic.objects.count(), 20)
        self.assertGreaterEqual(QuizQuestion.objects.count(), 80)

        for topic in LanguageTopic.objects.prefetch_related("questions"):
            qs = list(topic.questions.all())
            self.assertGreaterEqual(len(qs), 4, f"Topic {topic} needs >= 4 questions")
            for q in qs:
                self.assertEqual(len(q.options), 4)
                self.assertIn(q.correct_index, (0, 1, 2, 3))

    def test_home_renders_all_languages_maps_and_resources(self):
        resp = self.client.get(reverse("home"))
        self.assertEqual(resp.status_code, 200)
        self.assertContains(resp, "All Languages &amp; Learning Maps")
        self.assertContains(resp, "/learn/cpp/")
        self.assertContains(resp, "/learn/python/")
        self.assertContains(resp, "/learn/c-lang/")
        self.assertContains(resp, "Topic-Wise Quizzes")
        self.assertContains(resp, "Study Timer")
        self.assertNotContains(resp, "LeetCode")

    def test_per_language_pages_render_map_lessons_quiz_and_resources(self):
        for lang in ProgrammingLanguage.objects.all():
            url = reverse("language_detail", kwargs={"lang_slug": lang.slug})
            resp = self.client.get(url)
            self.assertEqual(resp.status_code, 200, f"Failed page for {lang.slug}")
            self.assertContains(resp, f"{lang.name} Learning Map")
            self.assertContains(resp, f"{lang.name} Topic-Wise Quizzes")
            self.assertContains(resp, f"{lang.name} Learning Resources")

    def test_add_resource_without_login(self):
        cat = Category.objects.first()
        resp = self.client.post(
            reverse("api_resources"),
            data=json.dumps(
                {
                    "title": "VIT Pune C++ Lab Guide",
                    "category_id": cat.id,
                    "link": "https://www.learncpp.com/",
                    "description": "Functions and OOP notes for semester 2.",
                    "is_featured": True,
                }
            ),
            content_type="application/json",
        )
        self.assertEqual(resp.status_code, 201)
        self.assertTrue(Resource.objects.filter(title="VIT Pune C++ Lab Guide").exists())

    def test_add_resource_rejects_invalid_url(self):
        cat = Category.objects.first()
        resp = self.client.post(
            reverse("api_resources"),
            data=json.dumps(
                {
                    "title": "Bad Link",
                    "category_id": cat.id,
                    "link": "ftp://invalid.example.com",
                    "description": "Invalid protocol test.",
                }
            ),
            content_type="application/json",
        )
        self.assertEqual(resp.status_code, 400)
