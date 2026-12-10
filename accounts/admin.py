from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from django.contrib.auth.models import User
from django.utils.html import format_html

from accounts.models import Profile

ACCOUNT_NOTE = (
    "Django stores passwords as one-way hashes. The real password cannot be "
    "shown. The hash below is the stored value."
)


@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ("user", "name", "email", "xp", "is_active", "created_at")
    search_fields = ("user__username", "user__email", "display_name")
    list_filter = ("country", "user__is_staff", "user__is_active")
    readonly_fields = (
        "created_at",
        "account_username",
        "account_email",
        "account_full_name",
        "account_is_active",
        "account_is_staff",
        "account_date_joined",
        "account_last_login",
        "account_password",
    )
    fieldsets = (
        (
            "Student account",
            {
                "fields": (
                    "account_username",
                    "account_email",
                    "account_full_name",
                    "account_is_active",
                    "account_is_staff",
                    "account_date_joined",
                    "account_last_login",
                    "account_password",
                )
            },
        ),
        (
            "Profile",
            {
                "fields": (
                    "user",
                    "display_name",
                    "avatar",
                    "bio",
                    "country",
                    "favourite_language",
                    "xp",
                    "streak",
                    "last_active",
                    "created_at",
                )
            },
        ),
    )

    @admin.display(description="Email")
    def email(self, obj):
        return obj.user.email or "—"

    @admin.display(description="Active", boolean=True)
    def is_active(self, obj):
        return obj.user.is_active

    @admin.display(description="Username")
    def account_username(self, obj):
        return obj.user.username

    @admin.display(description="Email")
    def account_email(self, obj):
        return obj.user.email or "—"

    @admin.display(description="Full name")
    def account_full_name(self, obj):
        return obj.user.get_full_name() or "—"

    @admin.display(description="Account active", boolean=True)
    def account_is_active(self, obj):
        return obj.user.is_active

    @admin.display(description="Staff", boolean=True)
    def account_is_staff(self, obj):
        return obj.user.is_staff

    @admin.display(description="Date joined")
    def account_date_joined(self, obj):
        return obj.user.date_joined

    @admin.display(description="Last login")
    def account_last_login(self, obj):
        return obj.user.last_login or "Never"

    @admin.display(description="Password hash")
    def account_password(self, obj):
        hash_value = obj.user.password or "No password set."
        return format_html(
            '<p class="help">{}</p><code style="word-break: break-all;">{}</code>',
            ACCOUNT_NOTE,
            hash_value,
        )


class ProfileInline(admin.StackedInline):
    model = Profile
    can_delete = False
    verbose_name = "Profile"
    verbose_name_plural = "Profile"
    fk_name = "user"
    readonly_fields = ("created_at",)
    fields = (
        "display_name",
        "avatar",
        "bio",
        "country",
        "favourite_language",
        "xp",
        "streak",
        "last_active",
        "created_at",
    )


admin.site.unregister(User)


@admin.register(User)
class UserAdmin(BaseUserAdmin):
    inlines = (ProfileInline,)
    list_display = (
        "username",
        "email",
        "first_name",
        "last_name",
        "is_staff",
        "is_active",
        "date_joined",
        "last_login",
    )
    list_filter = ("is_staff", "is_superuser", "is_active")
    search_fields = ("username", "first_name", "last_name", "email")
    readonly_fields = ("password_hash",)

    fieldsets = BaseUserAdmin.fieldsets + (
        ("Password details", {"fields": ("password_hash",)}),
    )

    @admin.display(description="Password hash")
    def password_hash(self, obj):
        if not obj:
            return "—"
        hash_value = obj.password or "No password set."
        return format_html(
            '<p class="help">{}</p><code style="word-break: break-all;">{}</code>',
            ACCOUNT_NOTE,
            hash_value,
        )
