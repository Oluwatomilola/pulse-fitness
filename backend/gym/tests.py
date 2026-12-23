import json

from django.contrib.auth.models import User
from django.test import TestCase

from .models import GymClass, Member


class BookClassTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username="ada",
            password="Pulse1234!",
            email="ada@example.com",
        )
        Member.objects.create(name="Ada", email="ada@example.com")
        self.gym_class = GymClass.objects.create(
            name="Spin",
            day="Monday",
            spots=0,
        )
        self.client.login(username="ada", password="Pulse1234!")

    def test_booking_full_class_returns_error(self):
        response = self.client.post(
            "/api/book/",
            data=json.dumps({"class_id": self.gym_class.id}),
            content_type="application/json",
        )

        self.assertEqual(response.status_code, 400)
        self.assertEqual(response.json()["error"], "This class is full")
