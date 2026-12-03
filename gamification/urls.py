from django.urls import path

from gamification import views

app_name = "gamification"

urlpatterns = [
    path("leaderboard/", views.leaderboard, name="leaderboard"),
    path("achievements/", views.achievements, name="achievements"),
]
