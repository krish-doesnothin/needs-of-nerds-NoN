from courses.models import ChapterProgress, Enrollment


def chapter_states(user, language):
    """Return every chapter with its completion and unlock state.

    A chapter unlocks when it is the first chapter or when the chapter before
    it is completed. The rule lives on the server so locked URLs stay locked.
    """
    chapters = list(language.chapters.all())
    completed_ids = set()
    if user and user.is_authenticated:
        completed_ids = set(
            ChapterProgress.objects.filter(
                user=user, chapter__language=language, completed=True
            ).values_list("chapter_id", flat=True)
        )
    states = []
    previous_done = True
    for chapter in chapters:
        completed = chapter.id in completed_ids
        unlocked = previous_done or completed
        states.append(
            {
                "chapter": chapter,
                "completed": completed,
                "unlocked": unlocked,
            }
        )
        previous_done = completed
    return states


def language_progress(user, language):
    total = language.chapters.count()
    done = 0
    if user and user.is_authenticated:
        done = ChapterProgress.objects.filter(
            user=user, chapter__language=language, completed=True
        ).count()
    return {"total": total, "done": done, "percent": int(done * 100 / total) if total else 0}


def can_open(user, chapter):
    """Server-side gate used by the chapter and quiz views."""
    if not user.is_authenticated:
        return False
    if chapter.order <= 1:
        return True
    if ChapterProgress.objects.filter(user=user, chapter=chapter, completed=True).exists():
        return True
    previous = (
        chapter.language.chapters.filter(order__lt=chapter.order)
        .order_by("-order")
        .first()
    )
    if previous is None:
        return True
    return ChapterProgress.objects.filter(
        user=user, chapter=previous, completed=True
    ).exists()


def ensure_enrollment(user, language):
    if user.is_authenticated:
        enrollment, _ = Enrollment.objects.get_or_create(user=user, language=language)
        return enrollment
    return None
