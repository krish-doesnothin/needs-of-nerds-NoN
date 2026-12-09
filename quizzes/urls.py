from django.urls import path

from quizzes import views

app_name = "quizzes"

urlpatterns = [
    path("<int:chapter_id>/take/", views.take_quiz, name="take"),
    path("result/<int:attempt_id>/", views.quiz_result, name="result"),
]
