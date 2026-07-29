from django.urls import reverse_lazy

from django.views.generic import (
    ListView,
    CreateView,
    UpdateView,
    DeleteView
)

from .models import Payroll

from .forms import PayrollForm


class PayrollListView(ListView):

    model = Payroll

    template_name = "payroll/payroll_list.html"

    context_object_name = "payrolls"

    paginate_by = 10


class PayrollCreateView(CreateView):

    model = Payroll

    form_class = PayrollForm

    template_name = "payroll/payroll_form.html"

    success_url = reverse_lazy(
        "payroll_list"
    )


class PayrollUpdateView(UpdateView):

    model = Payroll

    form_class = PayrollForm

    template_name = "payroll/payroll_form.html"

    success_url = reverse_lazy(
        "payroll_list"
    )


class PayrollDeleteView(DeleteView):

    model = Payroll

    template_name = "payroll/payroll_confirm_delete.html"

    success_url = reverse_lazy(
        "payroll_list"
    )