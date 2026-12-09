from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect, render

from courses.models import Language
from handbook.models import Bookmark, HandbookEntry


def handbook_index(request):
    if not request.user.is_authenticated:
        return redirect("accounts:login")
    query = request.GET.get("q", "").strip()
    category = request.GET.get("category", "")
    language_slug = request.GET.get("language", "")
    bookmarks_only = request.GET.get("saved") == "1"

    entries = HandbookEntry.objects.select_related("language")
    if query:
        entries = entries.filter(
            Q(title__icontains=query)
            | Q(summary__icontains=query)
            | Q(content__icontains=query)
        )
    if category:
        entries = entries.filter(category=category)
    if language_slug:
        entries = entries.filter(language__slug=language_slug)
    if bookmarks_only and request.user.is_authenticated:
        entries = entries.filter(bookmarks__user=request.user)

    saved_ids = set()
    if request.user.is_authenticated:
        saved_ids = set(
            Bookmark.objects.filter(user=request.user).values_list("entry_id", flat=True)
        )
    grouped = {}
    for entry in entries[:200]:
        grouped.setdefault(entry.category_label, []).append(entry)
    return render(
        request,
        "handbook/index.html",
        {
            "grouped": grouped,
            "entries_count": entries.count(),
            "categories": HandbookEntry.CATEGORIES,
            "languages": Language.objects.filter(handbook__isnull=False).distinct(),
            "saved_ids": saved_ids,
            "query": query,
            "active_category": category,
            "active_language": language_slug,
            "bookmarks_only": bookmarks_only,
        },
    )


def handbook_detail(request, pk):
    if not request.user.is_authenticated:
        return redirect("accounts:login")
    entry = get_object_or_404(HandbookEntry.objects.select_related("language"), pk=pk)
    saved = (
        request.user.is_authenticated
        and Bookmark.objects.filter(user=request.user, entry=entry).exists()
    )
    related = HandbookEntry.objects.filter(
        language=entry.language, category=entry.category
    ).exclude(pk=entry.pk)[:6]
    return render(
        request,
        "handbook/detail.html",
        {"entry": entry, "saved": saved, "related": related},
    )


@login_required
def toggle_bookmark(request, pk):
    if request.method != "POST":
        return redirect("handbook:detail", pk=pk)
    entry = get_object_or_404(HandbookEntry, pk=pk)
    bookmark, created = Bookmark.objects.get_or_create(user=request.user, entry=entry)
    if created:
        messages.success(request, f"Bookmarked “{entry.title}”.")
    else:
        bookmark.delete()
        messages.info(request, "Bookmark removed.")
    return redirect(request.POST.get("next") or "handbook:detail", pk=pk)
