from django.utils import timezone

from practice.models import Problem


def daily_challenge(user=None):
    """A deterministic challenge of the day plus the learner's submission state."""
    total = Problem.objects.count()
    if not total:
        return None
    index = timezone.localdate().toordinal() % total
    problem = Problem.objects.select_related("chapter__language").order_by("id")[index]
    submitted = False
    if user is not None and user.is_authenticated:
        submitted = problem.submissions.filter(user=user).exists()
    return {"problem": problem, "submitted": submitted}
