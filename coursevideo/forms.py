from django import forms

from coursevideo.models import CourseVideo
from coursevideo.youtube import read_link


class CourseVideoForm(forms.ModelForm):
    class Meta:
        model = CourseVideo
        fields = (
            "title",
            "description",
            "category",
            "content_type",
            "youtube_url",
            "instructor_name",
            "is_published",
            "is_featured",
        )
        widgets = {
            "description": forms.Textarea(attrs={"rows": 4}),
        }

    def clean_youtube_url(self):
        url = (self.cleaned_data.get("youtube_url") or "").strip()
        content_type = self.data.get("content_type") or self.initial.get("content_type")
        video_id, playlist_id, _thumbnail, error = read_link(url, content_type)
        if error:
            raise forms.ValidationError(error)
        self.cleaned_video_id = video_id
        self.cleaned_playlist_id = playlist_id
        return url

    def clean(self):
        data = super().clean()
        content_type = data.get("content_type")
        if data.get("youtube_url") and content_type:
            _v, _p, _t, error = read_link(data["youtube_url"], content_type)
            if error:
                self.add_error("youtube_url", error)
        return data
