from django.urls import reverse
from django.contrib.auth import get_user_model
from rest_framework.test import APITestCase
from rest_framework_simplejwt.tokens import RefreshToken

User = get_user_model()


class EmployeeViewTest(APITestCase):

    def setUp(self):

        self.user = User.objects.create_user(
            email="admin@test.com",
            first_name="Prachi",
            last_name="Patel",
            password="admin123",
            role="admin"
        )

        refresh = RefreshToken.for_user(self.user)

        self.client.credentials(
            HTTP_AUTHORIZATION=f"Bearer {refresh.access_token}"
        )

    def test_employee_list_page(self):

        response = self.client.get(
            reverse("employee-list")
        )

        self.assertEqual(response.status_code, 200)