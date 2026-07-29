from django.urls import path

from .views import *

urlpatterns = [

    path(
        "",
        AttendanceListView.as_view(),
        name="attendance_list"
    ),

    path(
        "create/",
        AttendanceCreateView.as_view(),
        name="attendance_create"
    ),

    path(
        "<int:pk>/update/",
        AttendanceUpdateView.as_view(),
        name="attendance_update"
    ),

    path(
        "<int:pk>/delete/",
        AttendanceDeleteView.as_view(),
        name="attendance_delete"
    ),

]