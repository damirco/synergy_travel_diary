from django.test import TestCase
from django.contrib.auth.models import User
from .models import Travel, TravelImage


class TravelModelTest(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser',
            password='testpass123'
        )

    def test_create_travel(self):
        travel = Travel.objects.create(
            user=self.user,
            title='Test Travel',
            description='Test description',
            location_name='Test Location',
            latitude=55.7558,
            longitude=37.6173,
            mobility_rating=4,
            safety_rating=5,
            population_rating=3,
            vegetation_rating=4
        )
        self.assertEqual(travel.title, 'Test Travel')
        self.assertEqual(travel.user.username, 'testuser')
        self.assertEqual(travel.average_rating(), 4.0)

    def test_travel_str(self):
        travel = Travel.objects.create(
            user=self.user,
            title='Test Travel',
            description='Test description',
            location_name='Test Location'
        )
        self.assertEqual(str(travel), 'Test Travel')
