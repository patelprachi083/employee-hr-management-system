from django.test import TestCase

from apps.departments.models import Department
from apps.employees.models import Employee


class EmployeeModelTest(TestCase):

    def setUp(self):

        self.department = Department.objects.create(
            name="IT"
        )

        self.employee = Employee.objects.create(

            first_name="Prachi",

            last_name="Patel",

            email="prachi@gmail.com",

            department=self.department,

            salary=50000

        )

    def test_employee_created(self):

        self.assertEqual(
            self.employee.first_name,
            "Prachi"
        )

        self.assertEqual(
            self.employee.department.name,
            "IT"
        )

    def test_employee_string(self):

        self.assertEqual(
            str(self.employee),
            f"{self.employee.first_name} {self.employee.last_name}"
        )