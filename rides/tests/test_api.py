from django.test import TestCase
from model_bakery import baker
from rest_framework import status

from rides.models import Ride
from django.urls import reverse


class RideAPITest(TestCase):
    def test_get_the_rides_list_from_the_api(self):
        ride1 = baker.make(Ride)
        ride2 = baker.make(Ride)

        link = '/api/rides/'

        response = self.client.get(link)

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.json()), 2)

    def test_get_ride_details_from_the_api(self):
        ride = baker.make(Ride)

        link = reverse('api_rides:ride_detail_api', kwargs={'pk': ride.pk})

        response = self.client.get(link)

        ride_details = response.json()

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(ride_details['id'], ride.pk)

