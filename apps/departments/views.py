from django.views.generic import (
    ListView,
    CreateView,
    UpdateView,
    DeleteView
)

from django.urls import reverse_lazy

from .models import Department

from .forms import DepartmentForm


class DepartmentListView(ListView):

    model = Department

    template_name = "departments/department_list.html"

    context_object_name = "departments"

    paginate_by = 10


class DepartmentCreateView(CreateView):

    model = Department

    form_class = DepartmentForm

    template_name = "departments/department_form.html"

    success_url = reverse_lazy(
        "department_list"
    )


class DepartmentUpdateView(UpdateView):

    model = Department

    form_class = DepartmentForm

    template_name = "departments/department_form.html"

    success_url = reverse_lazy(
        "department_list"
    )


class DepartmentDeleteView(DeleteView):

    model = Department

    template_name = "departments/department_confirm_delete.html"

    success_url = reverse_lazy(
        "department_list"
    )