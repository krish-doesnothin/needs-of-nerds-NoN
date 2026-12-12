from django.urls import path

from exercises import views

app_name = "exercises"

urlpatterns = [
    path("", views.arena, name="arena"),
    path("progress/", views.progress, name="progress"),
    path("<slug:language_slug>/", views.language_detail, name="language"),
    path(
        "<slug:language_slug>/<slug:category_slug>/",
        views.category_detail,
        name="category",
    ),
    path(
        "<slug:language_slug>/<slug:category_slug>/answer/",
        views.submit_answer,
        name="answer",
    ),
    path(
        "<slug:language_slug>/<slug:category_slug>/solutions/",
        views.solutions,
        name="solutions",
    ),
]
