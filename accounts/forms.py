from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User

from accounts.models import Profile


class RegisterForm(UserCreationForm):
    email = forms.EmailField(
        required=True, help_text="We use this only for your account."
    )
    display_name = forms.CharField(max_length=60, required=False)

    class Meta:
        model = User
        fields = ("username", "email", "display_name", "password1", "password2")
        widgets = {
            "username": forms.TextInput(attrs={"placeholder": "nerd_2026", "autocomplete": "username"}),
            "email": forms.EmailInput(attrs={"placeholder": "you@example.com"}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["display_name"].widget.attrs["placeholder"] = "Ada Lovelace"
        for field in self.fields.values():
            field.widget.attrs.setdefault("class", "input")
        self.fields["password1"].widget.attrs["placeholder"] = "At least 8 characters"
        self.fields["password2"].widget.attrs["placeholder"] = "Repeat your password"

    def clean_email(self):
        email = self.cleaned_data["email"].strip().lower()
        if User.objects.filter(email__iexact=email).exists():
            raise forms.ValidationError("An account with this email already exists.")
        return email

    def save(self, commit=True):
        user = super().save(commit=False)
        user.email = self.cleaned_data["email"]
        if commit:
            user.save()
            profile = Profile.objects.create(user=user)
            profile.display_name = self.cleaned_data.get("display_name", "")
            profile.save(update_fields=["display_name"])
        return user


class ProfileForm(forms.ModelForm):
    email = forms.EmailField(required=True)
    avatar = forms.ChoiceField(
        choices=[("", "Use my initials")] + Profile.AVATARS,
        required=False,
        label="Profile picture",
        help_text="Pick a picture, or keep your initials.",
        widget=forms.RadioSelect(attrs={"class": "avatar-radio"}),
    )

    class Meta:
        model = Profile
        fields = ("avatar", "display_name", "bio", "country", "favourite_language")
        widgets = {
            "bio": forms.Textarea(attrs={"rows": 3, "placeholder": "A short line about you"}),
            "country": forms.TextInput(attrs={"placeholder": "Denmark"}),
            "favourite_language": forms.TextInput(attrs={"placeholder": "Python"}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        if self.instance and self.instance.user_id:
            self.fields["email"].initial = self.instance.user.email
        for field in self.fields.values():
            field.widget.attrs.setdefault("class", "input")

    def save(self, commit=True):
        profile = super().save(commit=False)
        profile.user.email = self.cleaned_data["email"]
        if commit:
            profile.user.save(update_fields=["email"])
            profile.save()
        return profile
