from django.test import TestCase
from rides.models import Ride, RideReview
from model_bakery import baker

class RideModelTests(TestCase):
    def test_average_overall_ride_rating(self):
        ride = baker.make(Ride)

        ride_review1 = baker.make(RideReview, ride=ride, overall_rating = 10)
        ride_review2 = baker.make(RideReview, ride=ride, overall_rating = 5)

        average_overall_ride_rating = ride.average_overall_rating_calculation()

        self.assertEqual(average_overall_ride_rating, 7.5)
