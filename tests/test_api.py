from rest_framework.test import APITestCase
from django.contrib.auth import get_user_model
from rest_framework_simplejwt.tokens import RefreshToken

User = get_user_model()


class EmployeeAPITest(APITestCase):

    def setUp(self):

        self.user = User.objects.create_user(
            email="admin@test.com",
            first_name="Prachi",
            last_name="Patel",
            password="admin123",
            role="admin"
        )

        refresh = RefreshToken.for_user(self.user)

        self.token = str(refresh.access_token)

        self.client.credentials(
            HTTP_AUTHORIZATION=f"Bearer {self.token}"
        )

    def test_employee_api(self):

        response = self.client.get("/api/employees/")

        self.assertEqual(response.status_code, 200)