from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", include("core.urls")),
    path("accounts/", include("accounts.urls")),
    path("courses/", include("courses.urls")),
    path("quizzes/", include("quizzes.urls")),
    path("practice/", include("practice.urls")),
    path("playgrounds/", include("playgrounds.urls")),
    path("gamification/", include("gamification.urls")),
    path("projects/", include("projects_app.urls")),
    path("handbook/", include("handbook.urls")),
    path("dashboard/", include("dashboard.urls")),
]
