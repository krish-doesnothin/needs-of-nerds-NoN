from django.urls import path

from playgrounds import views

app_name = "playgrounds"

urlpatterns = [
    path("<slug:slug>/", views.playground, name="detail"),
]
