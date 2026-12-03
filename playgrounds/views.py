from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render

from courses.models import Language
from courses.progress import ensure_enrollment
from gamification.service import touch_streak
from playgrounds.models import CodeSnippet, Playground
from accounts.models import get_profile


@login_required
def playground(request, slug):
    language = get_object_or_404(Language, slug=slug, is_published=True)
    board = get_object_or_404(Playground, language=language)
    ensure_enrollment(request.user, language)
    snippets = CodeSnippet.objects.filter(user=request.user, playground=board)[:10]
    code = board.template_code
    preview = None
    title = ""

    if request.method == "POST":
        action = request.POST.get("action", "save")
        submitted = request.POST.get("code", "")
        title = request.POST.get("title", "").strip()[:80]
        if action == "reset":
            messages.info(request, "Editor reset to the starter program.")
            return redirect("playgrounds:detail", slug=language.slug)
        if not submitted.strip():
            messages.error(request, "The editor is empty — write some code first.")
        elif action == "preview" and board.preview_mode == "markup":
            code = submitted
            preview = submitted
        elif action in {"save", "submit", "preview"}:
            CodeSnippet.objects.create(
                user=request.user,
                playground=board,
                code=submitted,
                title=title or f"{language.name} snippet",
            )
            code = submitted
            touch_streak(get_profile(request.user))
            if action == "preview":
                preview = submitted
                messages.info(request, "Saved. Render the markup below to check the layout.")
            else:
                messages.success(
                    request,
                    "Code saved to your account. Automatic execution is not enabled: "
                    f"{board.runtime_note or language.name + ' needs its runtime installed and sandboxed.'}",
                )
            snippets = CodeSnippet.objects.filter(user=request.user, playground=board)[:10]

    return render(
        request,
        "playgrounds/detail.html",
        {
            "language": language,
            "board": board,
            "code": code,
            "title": title,
            "snippets": snippets,
            "preview": preview,
            "submission_count": CodeSnippet.objects.filter(
                user=request.user, playground=board
            ).count(),
        },
    )
