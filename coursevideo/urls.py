from coursevideo import views
from django.urls import path

app_name = "coursevideo"

urlpatterns = [
    path("", views.course_list, name="list"),
    path("manage/", views.manage_list, name="manage_list"),
    path("manage/add/", views.manage_create, name="manage_create"),
    path("manage/<int:pk>/edit/", views.manage_edit, name="manage_edit"),
    path("manage/<int:pk>/delete/", views.manage_delete, name="manage_delete"),
    path("manage/<int:pk>/refresh/", views.manage_refresh, name="manage_refresh"),
    path("<int:pk>/save/", views.toggle_save, name="toggle_save"),
    path("<int:pk>/", views.course_detail, name="detail"),
]
