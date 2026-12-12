from django import forms


class AnswerForm(forms.Form):
    """One answer for one question. The server checks it, never the browser."""

    answer = forms.CharField(
        required=False,
        max_length=4000,
        widget=forms.Textarea(
            attrs={"rows": 3, "placeholder": "Type your answer here…"}
        ),
    )
    code_submission = forms.CharField(
        required=False,
        max_length=20000,
        widget=forms.Textarea(
            attrs={"rows": 8, "placeholder": "Write your code here…", "class": "code-input"}
        ),
    )

    def clean(self):
        data = super().clean()
        answer = (data.get("answer") or "").strip()
        code = (data.get("code_submission") or "").strip()
        if not answer and not code:
            raise forms.ValidationError("Write an answer before you submit.")
        data["submitted"] = code or answer
        return data
