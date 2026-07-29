from rest_framework.test import APITestCase
from django.contrib.auth import get_user_model

User = get_user_model()


class JWTTest(APITestCase):

    def setUp(self):

        self.user = User.objects.create_user(
            email="admin@test.com",
            first_name="Prachi",
            last_name="Patel",
            password="admin123",
            role="admin"
        )

    def test_login(self):

        response = self.client.post(
            "/api/token/",
            {
                "email": "admin@test.com",
                "password": "admin123"
            },
            format="json"
        )

        self.assertEqual(response.status_code, 200)

        self.assertIn("access", response.data)

        self.assertIn("refresh", response.data)