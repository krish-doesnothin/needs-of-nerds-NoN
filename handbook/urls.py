from django.urls import path

from handbook import views

app_name = "handbook"

urlpatterns = [
    path("", views.handbook_index, name="index"),
    path("entry/<int:pk>/", views.handbook_detail, name="detail"),
    path("entry/<int:pk>/bookmark/", views.toggle_bookmark, name="bookmark"),
]
