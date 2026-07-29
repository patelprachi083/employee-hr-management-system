from django.urls import reverse_lazy

from django.views.generic import (
    ListView,
    CreateView,
    UpdateView,
    DeleteView
)

from .models import Leave

from .forms import LeaveForm


class LeaveListView(ListView):

    model = Leave

    template_name = "leaves/leave_list.html"

    context_object_name = "leaves"

    paginate_by = 10


class LeaveCreateView(CreateView):

    model = Leave

    form_class = LeaveForm

    template_name = "leaves/leave_form.html"

    success_url = reverse_lazy(
        "leave_list"
    )


class LeaveUpdateView(UpdateView):

    model = Leave

    form_class = LeaveForm

    template_name = "leaves/leave_form.html"

    success_url = reverse_lazy(
        "leave_list"
    )


class LeaveDeleteView(DeleteView):

    model = Leave

    template_name = "leaves/leave_confirm_delete.html"

    success_url = reverse_lazy(
        "leave_list"
    )