from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", include("core.urls")),
    path("accounts/", include("accounts.urls")),
    path("courses/", include("courses.urls")),
    path("quizzes/", include("quizzes.urls")),
    path("handbook/", include("handbook.urls")),
    path("dashboard/", include("dashboard.urls")),
    path("projects/", include("projects.urls")),
    path("course-video/", include("coursevideo.urls")),
    path("exercises/", include("exercises.urls")),
]
