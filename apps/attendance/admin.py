from django.contrib import admin

from .models import Attendance


@admin.register(Attendance)
class AttendanceAdmin(admin.ModelAdmin):

    list_display = (

        "employee",

        "attendance_date",

        "check_in",

        "check_out",

        "working_hours",

        "status",

    )

    search_fields = (

        "employee__first_name",

        "employee__last_name",

    )

    list_filter = (

        "status",

        "attendance_date",

    )