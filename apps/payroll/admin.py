from django.contrib import admin

from .models import Payroll


@admin.register(Payroll)
class PayrollAdmin(admin.ModelAdmin):

    list_display = (

        "employee",

        "month",

        "year",

        "basic_salary",

        "net_salary",

        "payment_date",

    )

    search_fields = (

        "employee__first_name",

        "employee__last_name",

    )

    list_filter = (

        "month",

        "year",

    )