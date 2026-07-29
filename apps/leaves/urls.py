from django.urls import path

from .views import *

urlpatterns = [

    path(
        "",
        LeaveListView.as_view(),
        name="leave_list"
    ),

    path(
        "create/",
        LeaveCreateView.as_view(),
        name="leave_create"
    ),

    path(
        "<int:pk>/update/",
        LeaveUpdateView.as_view(),
        name="leave_update"
    ),

    path(
        "<int:pk>/delete/",
        LeaveDeleteView.as_view(),
        name="leave_delete"
    ),

]