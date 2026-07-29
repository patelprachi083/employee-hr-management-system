from django.db import models

from apps.employees.models import Employee


class Payroll(models.Model):

    employee = models.ForeignKey(
        Employee,
        on_delete=models.CASCADE,
        related_name="payrolls"
    )

    month = models.PositiveSmallIntegerField()

    year = models.PositiveSmallIntegerField()

    basic_salary = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    allowance = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        default=0
    )

    bonus = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        default=0
    )

    overtime_amount = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        default=0
    )

    deduction = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        default=0
    )

    tax = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        default=0
    )

    net_salary = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        editable=False,
        default=0
    )

    payment_date = models.DateField()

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

        db_table = "payroll"

        ordering = ["-year", "-month"]

        unique_together = (
            "employee",
            "month",
            "year"
        )

    def save(self, *args, **kwargs):

        self.net_salary = (

            self.basic_salary

            + self.allowance

            + self.bonus

            + self.overtime_amount

            - self.deduction

            - self.tax

        )

        super().save(*args, **kwargs)

    def __str__(self):

        return f"{self.employee} - {self.month}/{self.year}"