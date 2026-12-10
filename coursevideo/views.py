from django.contrib import messages
from django.contrib.auth.decorators import login_required, user_passes_test
from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect, render

from coursevideo.forms import CourseVideoForm
from coursevideo.models import CourseVideo, SavedCourse

staff_required = user_passes_test(lambda u: u.is_staff)


def _visible(user):
    if user.is_staff:
        return CourseVideo.objects.all()
    return CourseVideo.objects.filter(is_published=True)


def course_list(request):
    if not request.user.is_authenticated:
        return redirect("accounts:login")

    query = request.GET.get("q", "").strip()
    category = request.GET.get("category", "").strip()
    content_type = request.GET.get("type", "").strip()
    saved_only = request.GET.get("saved") == "1"

    courses = _visible(request.user)
    if query:
        courses = courses.filter(
            Q(title__icontains=query)
            | Q(description__icontains=query)
            | Q(instructor_name__icontains=query)
            | Q(category__icontains=query)
        )
    if category in dict(CourseVideo.CATEGORIES):
        courses = courses.filter(category=category)
    if content_type in ("playlist", "video"):
        courses = courses.filter(content_type=content_type)

    saved_ids = set()
    if request.user.is_authenticated:
        saved_ids = set(
            SavedCourse.objects.filter(user=request.user).values_list("course_id", flat=True)
        )
    if saved_only:
        courses = courses.filter(pk__in=saved_ids)

    featured = []
    if not (query or category or content_type or saved_only):
        featured = [c for c in courses if c.is_featured][:3]
        courses = courses.exclude(pk__in=[c.pk for c in featured])

    course_list = list(courses)
    playlists = [c for c in course_list if c.content_type == "playlist"]
    videos = [c for c in course_list if c.content_type == "video"]

    return render(
        request,
        "coursevideo/list.html",
        {
            "featured": featured,
            "playlists": playlists,
            "videos": videos,
            "total": len(course_list) + len(featured),
            "categories": CourseVideo.CATEGORIES,
            "types": CourseVideo.TYPES,
            "saved_ids": saved_ids,
            "query": query,
            "active_category": category,
            "active_type": content_type,
            "saved_only": saved_only,
        },
    )


def course_detail(request, pk):
    if not request.user.is_authenticated:
        return redirect("accounts:login")
    course = get_object_or_404(_visible(request.user), pk=pk)
    saved = SavedCourse.objects.filter(user=request.user, course=course).exists()
    related = (
        _visible(request.user)
        .filter(category=course.category)
        .exclude(pk=course.pk)[:3]
    )

    playlist_items = list(course.playlist_items.all()) if course.is_playlist else []
    playing_id = ""
    embed_url = course.embed_url
    if course.is_playlist:
        wanted = request.GET.get("v", "").strip()
        item_ids = {item.video_id for item in playlist_items}
        if wanted in item_ids:
            playing_id = wanted
        elif course.youtube_video_id in item_ids:
            playing_id = course.youtube_video_id
        elif playlist_items:
            playing_id = playlist_items[0].video_id
        if playing_id:
            embed_url = course.player_url(playing_id)

    return render(
        request,
        "coursevideo/detail.html",
        {
            "course": course,
            "saved": saved,
            "related": related,
            "playlist_items": playlist_items,
            "playing_id": playing_id,
            "embed_url": embed_url,
        },
    )


@login_required
def toggle_save(request, pk):
    course = get_object_or_404(_visible(request.user), pk=pk)
    if request.method != "POST":
        return redirect("coursevideo:detail", pk=course.pk)
    bookmark, created = SavedCourse.objects.get_or_create(user=request.user, course=course)
    if created:
        messages.success(request, f"Saved “{course.title}”.")
    else:
        bookmark.delete()
        messages.info(request, "Removed from your saved courses.")
    next_url = request.POST.get("next")
    if next_url == "list":
        return redirect("coursevideo:list")
    return redirect("coursevideo:detail", pk=course.pk)


@staff_required
def manage_list(request):
    courses = CourseVideo.objects.all()
    return render(
        request,
        "coursevideo/manage_list.html",
        {"courses": courses, "total": courses.count()},
    )


@staff_required
def manage_create(request):
    form = CourseVideoForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        course = form.save()
        messages.success(request, f"Course “{course.title}” added.")
        return redirect("coursevideo:manage_list")
    return render(
        request,
        "coursevideo/manage_form.html",
        {"form": form, "course": None, "heading": "Add course"},
    )


@staff_required
def manage_edit(request, pk):
    course = get_object_or_404(CourseVideo, pk=pk)
    form = CourseVideoForm(request.POST or None, instance=course)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Course updated.")
        return redirect("coursevideo:manage_list")
    return render(
        request,
        "coursevideo/manage_form.html",
        {"form": form, "course": course, "heading": "Edit course"},
    )


@staff_required
def manage_refresh(request, pk):
    course = get_object_or_404(CourseVideo, pk=pk)
    if request.method != "POST":
        return redirect("coursevideo:manage_list")
    count = course.refresh_playlist()
    if count:
        messages.success(request, f"Read {count} video(s) from the playlist.")
    else:
        messages.warning(
            request, "Could not read the playlist from YouTube. Try again later."
        )
    if request.POST.get("next") == "detail":
        return redirect("coursevideo:detail", pk=course.pk)
    return redirect("coursevideo:manage_edit", pk=course.pk)


@staff_required
def manage_delete(request, pk):
    course = get_object_or_404(CourseVideo, pk=pk)
    if request.method == "POST":
        course.delete()
        messages.info(request, "Course deleted.")
        return redirect("coursevideo:manage_list")
    return render(
        request,
        "coursevideo/manage_delete.html",
        {"course": course},
    )
