from django.urls import path

from courses import views

app_name = "courses"

urlpatterns = [
    path("", views.course_list, name="list"),
    path("<slug:slug>/start/", views.start_course, name="start"),
    path("<slug:slug>/", views.course_detail, name="detail"),
    path("<slug:language_slug>/<slug:chapter_slug>/", views.chapter_detail, name="chapter"),
]
