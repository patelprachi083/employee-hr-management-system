from django.db import models

from apps.departments.models import Department

from uuid import uuid4

import os


class Employee(models.Model):

    GENDER_CHOICES = [

        ("Male", "Male"),

        ("Female", "Female"),

        ("Other", "Other"),

    ]

    first_name = models.CharField(
        max_length=100
    )

    last_name = models.CharField(
        max_length=100
    )

    email = models.EmailField(
        unique=True
    )

    phone = models.CharField(
        max_length=15,
        blank=True,
        default=""
    )

    gender = models.CharField(
        max_length=20,
        choices=GENDER_CHOICES,
        blank=True,
        default=""
    )

    date_of_birth = models.DateField(
        null=True,
        blank=True
    )

    department = models.ForeignKey(
        Department,
        on_delete=models.PROTECT,
        related_name="employees"
    )

    designation = models.CharField(
        max_length=100,
        blank=True,
        default=""
    )

    salary = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    joining_date = models.DateField(
        null=True,
        blank=True
    )

    address = models.TextField(
        blank=True,
        default=""
    )

    photo = models.ImageField(
        upload_to="employees/",
        blank=True,
        null=True
    )

    is_active = models.BooleanField(
        default=True
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    updated_at = models.DateTimeField(
        auto_now=True
    )

    class Meta:

        db_table = "employees"

        ordering = ["first_name"]

    def __str__(self):

        return f"{self.first_name} {self.last_name}"

    def employee_photo_path(instance, filename):

        extension = filename.split(".")[-1]

        filename = f"{uuid4()}.{extension}"

        return os.path.join(
            "employees",
            filename
        )


    photo = models.ImageField(
        upload_to=employee_photo_path,
        blank=True,
        null=True
    )