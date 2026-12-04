from django.test import TestCase
from django.utils import timezone
from datetime import timedelta
from rides.forms import RideCreateForm, RideReviewCreateForm
from rides.models import Ride

class RideCreateFormTest(TestCase):
    def test_ride_with_departure_date_in_the_past_form_is_invalid(self):
        past_date = timezone.now() - timedelta(days=1)
        ride = {
            'title': 'Some title',
            'meeting_point': 'Some meeting point',
            'city': 'Plovdiv',
            'custom_city_or_village': '',
            'destination': 'Some destination',
            'departure_date': past_date,
            'estimated_duration_hours': 5,
            'distance': 100,
            'road_types': ['Asphalt'],
            'road_difficulty': 'Beginner',
            'status':'Planned',
            'maximum_riders_to_join': 3,
            'description': 'Some very long description',

        }

        form = RideCreateForm(ride)
        form_valid = form.is_valid()

        self.assertFalse(form_valid)
        self.assertIn('departure_date', form.errors)

