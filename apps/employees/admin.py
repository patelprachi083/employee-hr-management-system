from django.contrib import admin
from django.utils.html import format_html

admin.site.site_header = "Employee HR Management"
admin.site.site_title = "HRMS"
admin.site.index_title = "Administration Panel"

from .models import Employee


@admin.register(Employee)
class EmployeeAdmin(admin.ModelAdmin):

    # -----------------------
    # Employee List
    # -----------------------

    list_display = (
        "photo_preview",
        "id",
        "full_name",
        "email",
        "department",
        "designation",
        "salary",
        "is_active",
        "joining_date",
    )

    # -----------------------
    # Search
    # -----------------------

    search_fields = (
        "id",
        "first_name",
        "last_name",
        "email",
        "phone",
    )

    # -----------------------
    # Filters
    # -----------------------

    list_filter = (
        "department",
        "designation",
        "is_active",
        "joining_date",
    )

    # -----------------------
    # Sorting
    # -----------------------

    ordering = (
        "-joining_date",
    )

    # -----------------------
    # Pagination
    # -----------------------

    list_per_page = 20

    # -----------------------
    # Date Navigation
    # -----------------------

    date_hierarchy = "joining_date"

    # -----------------------
    # Read Only Fields
    # -----------------------

    readonly_fields = (
        "photo_preview",
    )

    # -----------------------
    # Admin Form Sections
    # -----------------------

    fieldsets = (

        (
            "Employee Information",
            {
                "fields": (
                    "first_name",
                    "last_name",
                    "photo",
                    "photo_preview",
                )
            },
        ),

        (
            "Contact Information",
            {
                "fields": (
                    "email",
                    "phone",
                    "address",
                )
            },
        ),

        (
            "Company Information",
            {
                "fields": (
                    "department",
                    "designation",
                    "salary",
                    "joining_date",
                    "is_active",
                )
            },
        ),
    )

    # -----------------------
    # Employee Photo
    # -----------------------

    def photo_preview(self, obj):

        if obj.photo:

            return format_html(
                '<img src="{}" width="60" height="60" style="border-radius:50%;object-fit:cover;">',
                obj.photo.url,
            )

        return "-"

    photo_preview.short_description = "Photo"

    # -----------------------
    # Full Name
    # -----------------------

    def full_name(self, obj):

        return f"{obj.first_name} {obj.last_name}"

    full_name.short_description = "Employee Name"

    # -----------------------
    # Bulk Actions
    # -----------------------

    @admin.action(description="Activate Selected Employees")
    def activate_employee(self, request, queryset):

        queryset.update(is_active=True)

    @admin.action(description="Deactivate Selected Employees")
    def deactivate_employee(self, request, queryset):

        queryset.update(is_active=False)

    actions = (
        activate_employee,
        deactivate_employee,
    )