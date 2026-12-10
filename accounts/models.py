from django.conf import settings
from django.db import models
from django.utils import timezone

LEVELS = [
    ("Beginner", 0),
    ("Explorer", 150),
    ("Coder", 400),
    ("Developer", 900),
    ("Advanced Coder", 1800),
    ("Pro Programmer", 3200),
    ("Programming Master", 5500),
]


class Profile(models.Model):
    # Ready-made profile pictures. The value is the picture itself, so the
    # template can show it without any extra file or lookup.
    AVATARS = [
        ("🐍", "Python snake"),
        ("🦊", "Fox"),
        ("🐼", "Panda"),
        ("🐧", "Penguin"),
        ("🦉", "Owl"),
        ("🐳", "Whale"),
        ("🚀", "Rocket"),
        ("🤖", "Robot"),
        ("👾", "Space alien"),
        ("🧠", "Big brain"),
        ("⚡", "Fast coder"),
        ("🔥", "On fire"),
        ("🌙", "Night owl"),
        ("🎯", "Focused"),
        ("🎮", "Gamer"),
        ("☕", "Coffee coder"),
        ("🧩", "Problem solver"),
        ("💡", "Idea maker"),
    ]

    user = models.OneToOneField(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="profile"
    )
    display_name = models.CharField(max_length=60, blank=True)
    bio = models.CharField(max_length=240, blank=True)
    country = models.CharField(max_length=60, blank=True)
    favourite_language = models.CharField(max_length=40, blank=True)
    avatar = models.CharField(
        max_length=8,
        blank=True,
        choices=AVATARS,
        help_text="Pick a profile picture. Leave it empty to show your initials.",
    )
    xp = models.PositiveIntegerField(default=0)
    streak = models.PositiveIntegerField(default=0)
    last_active = models.DateField(null=True, blank=True)
    created_at = models.DateTimeField(default=timezone.now)

    class Meta:
        ordering = ["-xp"]

    def __str__(self):
        return f"{self.user.username} profile"

    @property
    def name(self):
        return self.display_name or self.user.get_full_name() or self.user.username

    @property
    def has_avatar(self):
        return bool(self.avatar)

    @property
    def initials(self):
        parts = [p for p in self.name.replace("_", " ").split() if p]
        if not parts:
            return "NN"
        if len(parts) == 1:
            return parts[0][:2].upper()
        return (parts[0][0] + parts[-1][0]).upper()

    def level_info(self):
        xp = self.xp or 0
        index = 0
        for i, (_, threshold) in enumerate(LEVELS):
            if xp >= threshold:
                index = i
        name, base = LEVELS[index]
        next_at = LEVELS[index + 1][1] if index + 1 < len(LEVELS) else None
        if next_at is None:
            percent, span, into_level = 100, 1, xp - base
        else:
            span = next_at - base
            into_level = xp - base
            percent = min(100, int(into_level * 100 / span)) if span else 100
        return {
            "number": index + 1,
            "name": name,
            "base": base,
            "next_at": next_at,
            "into_level": into_level,
            "span": span,
            "percent": percent,
            "label": f"Level {index + 1} · {name}",
        }

    @property
    def level(self):
        return self.level_info()


def get_profile(user):
    profile, _ = Profile.objects.get_or_create(user=user)
    return profile
