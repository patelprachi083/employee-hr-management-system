from django.urls import path

from .views import *

urlpatterns = [

    path(
        "",
        PayrollListView.as_view(),
        name="payroll_list"
    ),

    path(
        "create/",
        PayrollCreateView.as_view(),
        name="payroll_create"
    ),

    path(
        "<int:pk>/update/",
        PayrollUpdateView.as_view(),
        name="payroll_update"
    ),

    path(
        "<int:pk>/delete/",
        PayrollDeleteView.as_view(),
        name="payroll_delete"
    ),

]