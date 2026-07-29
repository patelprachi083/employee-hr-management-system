from datetime import date

from django.db.models import Sum

from django.shortcuts import render

from apps.departments.models import Department
from apps.employees.models import Employee
from apps.attendance.models import Attendance
from apps.leaves.models import Leave
from apps.payroll.models import Payroll


def dashboard(request):

    today = date.today()

    total_departments = Department.objects.count()

    total_employees = Employee.objects.count()

    present_today = Attendance.objects.filter(

        attendance_date=today,

        status="Present"

    ).count()

    leave_today = Leave.objects.filter(

        start_date__lte=today,

        end_date__gte=today,

        status="Approved"

    ).count()

    current_month = today.month

    current_year = today.year

    payroll_total = Payroll.objects.filter(

        month=current_month,

        year=current_year

    ).aggregate(

        total=Sum("net_salary")

    )["total"] or 0

    recent_employees = Employee.objects.order_by(

        "-created_at"

    )[:5]

    recent_leaves = Leave.objects.order_by(

        "-applied_at"

    )[:5]

    context = {

        "total_departments": total_departments,

        "total_employees": total_employees,

        "present_today": present_today,

        "leave_today": leave_today,

        "payroll_total": payroll_total,
        "recent_employees": recent_employees,

        "recent_leaves": recent_leaves,

    }

    return render(

        request,

        "dashboard/dashboard.html",

        context

    )