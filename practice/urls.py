from django.urls import path

from practice import views

app_name = "practice"

urlpatterns = [
    path("problem/<int:pk>/", views.problem_detail, name="problem"),
    path("submissions/", views.my_submissions, name="submissions"),
]
