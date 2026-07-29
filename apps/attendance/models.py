from datetime import timedelta

from django.db import models

from apps.employees.models import Employee


class Attendance(models.Model):

    STATUS_CHOICES = [

        ("Present", "Present"),

        ("Absent", "Absent"),

        ("Half Day", "Half Day"),

        ("Leave", "Leave"),

    ]

    employee = models.ForeignKey(
        Employee,
        on_delete=models.CASCADE,
        related_name="attendance"
    )

    attendance_date = models.DateField()

    check_in = models.TimeField()

    check_out = models.TimeField(
        blank=True,
        null=True
    )

    working_hours = models.DurationField(
        blank=True,
        null=True
    )

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default="Present"
    )

    remarks = models.TextField(
        blank=True
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    updated_at = models.DateTimeField(
        auto_now=True
    )

    class Meta:

        db_table = "attendance"

        ordering = [
            "-attendance_date"
        ]

        unique_together = (
            "employee",
            "attendance_date"
        )

    def save(self, *args, **kwargs):

        if self.check_in and self.check_out:

            check_in_seconds = (
                self.check_in.hour * 3600
                + self.check_in.minute * 60
                + self.check_in.second
            )

            check_out_seconds = (
                self.check_out.hour * 3600
                + self.check_out.minute * 60
                + self.check_out.second
            )

            seconds = check_out_seconds - check_in_seconds

            self.working_hours = timedelta(
                seconds=seconds
            )

        super().save(*args, **kwargs)

    def __str__(self):

        return f"{self.employee} - {self.attendance_date}"