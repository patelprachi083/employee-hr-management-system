from django.db.models import Q
from django.urls import reverse_lazy
from django.views.generic import (
    ListView,
    CreateView,
    UpdateView,
    DeleteView,
)

from .models import Employee
from .forms import EmployeeForm
from apps.departments.models import Department


class EmployeeListView(ListView):
    model = Employee
    template_name = "employees/employee_list.html"
    context_object_name = "employees"
    paginate_by = 10

    def get_queryset(self):
        queryset = Employee.objects.select_related("department")

        search = self.request.GET.get("search")
        department = self.request.GET.get("department")
        status = self.request.GET.get("status")
        min_salary = self.request.GET.get("min_salary")
        max_salary = self.request.GET.get("max_salary")
        sort = self.request.GET.get("sort")

        if search:
            queryset = queryset.filter(
                Q(first_name__icontains=search)
                | Q(last_name__icontains=search)
                | Q(email__icontains=search)
                | Q(phone__icontains=search)
            )

        if department:
            queryset = queryset.filter(department_id=department)

        if status not in (None, ""):
            queryset = queryset.filter(
                is_active=status.lower() == "true"
            )

        if min_salary:
            queryset = queryset.filter(salary__gte=min_salary)

        if max_salary:
            queryset = queryset.filter(salary__lte=max_salary)

        allowed_sort = {
            "name": "first_name",
            "-name": "-first_name",
            "salary": "salary",
            "-salary": "-salary",
            "joining_date": "joining_date",
            "-joining_date": "-joining_date",
        }

        queryset = queryset.order_by(
            allowed_sort.get(sort, "id")
        )

        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["departments"] = Department.objects.all()
        return context


class EmployeeCreateView(CreateView):
    model = Employee
    form_class = EmployeeForm
    template_name = "employees/employee_form.html"
    success_url = reverse_lazy("employee_list")


class EmployeeUpdateView(UpdateView):
    model = Employee
    form_class = EmployeeForm
    template_name = "employees/employee_form.html"
    success_url = reverse_lazy("employee_list")


class EmployeeDeleteView(DeleteView):
    model = Employee
    template_name = "employees/employee_confirm_delete.html"
    success_url = reverse_lazy("employee_list")