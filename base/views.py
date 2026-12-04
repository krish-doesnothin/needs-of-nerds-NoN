import json
from django.http import JsonResponse
from django.shortcuts import get_object_or_404, render
from django.views.decorators.cache import never_cache
from django.views.decorators.http import require_http_methods
from .models import Category, ProgrammingLanguage, Resource
from .seed_data import ensure_seeded

ASSET_VERSION = "20261204v4"


LANGUAGE_RESOURCE_KEYWORDS = {
    "cpp": ["learncpp", "cppreference", "compiler explorer", "devdocs", "wokwi", "tinkercad"],
    "c-lang": ["cppreference", "compiler explorer", "devdocs", "arduino", "wokwi"],
    "python": ["python", "django", "numpy", "compiler explorer", "devdocs"],
    "java": ["oracle java", "compiler explorer", "devdocs"],
    "javascript": ["mdn web docs", "devdocs", "learn git"],
    "sql": ["sqlbolt", "django", "devdocs"],
}


def _serialize_resource(r):
    return {
        "id": r.id,
        "title": r.title,
        "slug": r.slug,
        "description": r.description,
        "link": r.link,
        "is_featured": r.is_featured,
        "category_id": r.category_id,
        "category_name": r.category.name,
        "category_slug": r.category.slug,
        "domain": r.category.domain,
        "domain_label": r.category.get_domain_display(),
        "created_at": r.created_at.strftime("%b %d, %Y"),
    }


def _serialize_language(lang):
    topics_data = []
    for t in lang.topics.all():
        questions_data = [
            {
                "id": q.id,
                "order": q.order,
                "question": q.question,
                "code_snippet": q.code_snippet,
                "options": q.options,
                "correct_index": q.correct_index,
                "explanation": q.explanation,
            }
            for q in t.questions.all()
        ]
        topics_data.append(
            {
                "id": t.id,
                "title": t.title,
                "slug": t.slug,
                "order": t.order,
                "duration_minutes": t.duration_minutes,
                "summary": t.summary,
                "explanation": t.explanation,
                "key_points": t.key_points,
                "code_example": t.code_example,
                "code_output": t.code_output,
                "questions": questions_data,
            }
        )

    return {
        "id": lang.id,
        "name": lang.name,
        "slug": lang.slug,
        "badge": lang.badge,
        "accent_color": lang.accent_color,
        "difficulty": lang.difficulty,
        "tagline": lang.tagline,
        "topics": topics_data,
        "question_count": sum(len(t["questions"]) for t in topics_data),
    }


def _match_language_resources(lang_slug, resources):
    keywords = LANGUAGE_RESOURCE_KEYWORDS.get(lang_slug, [])
    matched = []
    for r in resources:
        haystack = f"{r.title} {r.description} {r.category.name}".lower()
        if any(kw in haystack for kw in keywords):
            matched.append(r)
    if not matched:
        matched = [r for r in resources if r.category.domain == "software"]
    return matched


@never_cache
def home(request):
    ensure_seeded()

    categories = list(Category.objects.all())
    resources = list(Resource.objects.select_related("category").all())
    languages = list(
        ProgrammingLanguage.objects.prefetch_related("topics__questions").all()
    )

    domain_counts = {}
    for code, label in Category.DOMAIN_CHOICES:
        domain_counts[code] = {
            "code": code,
            "label": label,
            "resource_count": sum(1 for r in resources if r.category.domain == code),
            "category_count": sum(1 for c in categories if c.domain == code),
        }

    serialized_languages = [_serialize_language(lang) for lang in languages]
    total_topics = sum(len(l["topics"]) for l in serialized_languages)
    total_questions = sum(l["question_count"] for l in serialized_languages)

    app_payload = {
        "page": "home",
        "languages": serialized_languages,
        "categories": [
            {
                "id": c.id,
                "name": c.name,
                "slug": c.slug,
                "domain": c.domain,
                "domain_label": c.get_domain_display(),
                "description": c.description,
            }
            for c in categories
        ],
        "resources": [_serialize_resource(r) for r in resources],
        "domains": list(domain_counts.values()),
    }

    context = {
        "asset_version": ASSET_VERSION,
        "page_name": "home",
        "categories": categories,
        "resources": resources,
        "languages": serialized_languages,
        "domains": list(domain_counts.values()),
        "total_languages": len(serialized_languages),
        "total_topics": total_topics,
        "total_questions": total_questions,
        "total_resources": len(resources),
        "app_payload": app_payload,
    }
    return render(request, "base/home.html", context)


@never_cache
def language_detail(request, lang_slug):
    ensure_seeded()

    all_languages = list(
        ProgrammingLanguage.objects.prefetch_related("topics__questions").all()
    )
    target_lang = get_object_or_404(
        ProgrammingLanguage.objects.prefetch_related("topics__questions"),
        slug=lang_slug,
    )
    resources = list(Resource.objects.select_related("category").all())
    lang_resources = _match_language_resources(target_lang.slug, resources)

    serialized_all_langs = [_serialize_language(l) for l in all_languages]
    serialized_lang = _serialize_language(target_lang)
    requested_topic = request.GET.get("topic", "").strip()
    valid_slugs = {t["slug"] for t in serialized_lang["topics"]}
    initial_topic_slug = (
        requested_topic
        if requested_topic in valid_slugs
        else (
            serialized_lang["topics"][0]["slug"]
            if serialized_lang["topics"]
            else ""
        )
    )

    app_payload = {
        "page": "language_detail",
        "language": serialized_lang,
        "languages": serialized_all_langs,
        "initial_topic_slug": initial_topic_slug,
        "resources": [_serialize_resource(r) for r in lang_resources],
    }

    context = {
        "asset_version": ASSET_VERSION,
        "page_name": "language_detail",
        "language": serialized_lang,
        "all_languages": serialized_all_langs,
        "lang_resources": lang_resources,
        "total_all_resources": len(resources),
        "app_payload": app_payload,
    }
    return render(request, "base/language_detail.html", context)


@require_http_methods(["GET", "POST"])
def api_resources(request):
    ensure_seeded()

    if request.method == "GET":
        domain = request.GET.get("domain", "").strip()
        q = request.GET.get("q", "").strip().lower()
        qs = Resource.objects.select_related("category").all()
        if domain and domain != "all":
            qs = qs.filter(category__domain=domain)
        items = [_serialize_resource(r) for r in qs]
        if q:
            items = [
                item
                for item in items
                if q in item["title"].lower()
                or q in item["description"].lower()
                or q in item["category_name"].lower()
            ]
        return JsonResponse({"resources": items})

    try:
        payload = json.loads(request.body.decode("utf-8"))
    except (UnicodeDecodeError, json.JSONDecodeError):
        return JsonResponse({"error": "Invalid JSON body."}, status=400)

    title = (payload.get("title") or "").strip()
    description = (payload.get("description") or "").strip()
    link = (payload.get("link") or "").strip()
    category_id = payload.get("category_id")
    is_featured = bool(payload.get("is_featured", False))

    if not title or not description or not link:
        return JsonResponse(
            {"error": "Title, description, and URL are required."}, status=400
        )
    if not (link.startswith("http://") or link.startswith("https://")):
        return JsonResponse(
            {"error": "Link must start with http:// or https://."}, status=400
        )

    try:
        category = Category.objects.get(pk=category_id)
    except (Category.DoesNotExist, TypeError, ValueError):
        category = Category.objects.first()

    resource = Resource.objects.create(
        category=category,
        title=title[:200],
        description=description,
        link=link[:500],
        is_featured=is_featured,
    )
    return JsonResponse({"resource": _serialize_resource(resource)}, status=201)
