from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("learn/<slug:lang_slug>/", views.language_detail, name="language_detail"),
    path("api/resources/", views.api_resources, name="api_resources"),
]
