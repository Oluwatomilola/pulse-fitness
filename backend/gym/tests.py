from django.contrib.auth.models import User
from django.test import TestCase

from .models import GymClass, Member


class BookingTests(TestCase):
    def setUp(self):
        User.objects.create_user(username="ada", password="Pulse1234!", email="ada@example.com")
        Member.objects.create(name="Ada Obi", email="ada@example.com")
        self.full_class = GymClass.objects.create(name="Spin", day="Friday", spots=0)
        self.client.login(username="ada", password="Pulse1234!")
   
    def test_full_class_cannot_be_booked(self):
        response = self.client.post(
        "/api/book/",
        {"class_id": self.full_class.id},
        content_type="application/json",
    )
        self.assertEqual(response.status_code, 400)
        self.assertEqual(response.json()["error"], "This class is full")

    