from django.db import models

from apps.employees.models import Employee


class Leave(models.Model):

    LEAVE_TYPES = [

        ("Casual", "Casual"),

        ("Sick", "Sick"),

        ("Earned", "Earned"),

        ("Maternity", "Maternity"),

    ]

    STATUS_CHOICES = [

        ("Pending", "Pending"),

        ("Approved", "Approved"),

        ("Rejected", "Rejected"),

    ]

    employee = models.ForeignKey(
        Employee,
        on_delete=models.CASCADE,
        related_name="leaves"
    )

    leave_type = models.CharField(
        max_length=30,
        choices=LEAVE_TYPES
    )

    start_date = models.DateField()

    end_date = models.DateField()

    reason = models.TextField()

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default="Pending"
    )

    applied_at = models.DateTimeField(
        auto_now_add=True
    )

    updated_at = models.DateTimeField(
        auto_now=True
    )

    class Meta:

        db_table = "leaves"

        ordering = [
            "-applied_at"
        ]

    def __str__(self):

        return f"{self.employee} - {self.leave_type}"