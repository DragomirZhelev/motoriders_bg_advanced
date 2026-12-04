from django.test import TestCase
from model_bakery import baker
from accounts.models import AppUser
from services.models import Garage
from rest_framework import status

class GarageAPITest(TestCase):
    def test_garage_creation_from_the_api(self):
        user = baker.make(AppUser)
        self.client.force_login(user)

        link = '/api/garages/'

        garage = {
            'name': 'Some Garage',
            'description': 'Some Garage description',
            'city': 'Plovdiv',
            'address': 'Some address',
            'phone_number': '1234567890',
            'email': 'newgarage@newgarage.com',
            'services_to_select': ['Brake Service'],
        }

        response = self.client.post(link, garage, content_type='application/json')

        self.assertEqual(response.status_code, status.HTTP_201_CREATED, response.json())

        garage = Garage.objects.get(name = 'Some Garage')

        self.assertEqual(garage.owner,user)

    def test_garage_can_be_edited_from_the_api(self):
        user = baker.make(AppUser)
        garage =  baker.make(Garage, owner=user)
        self.client.force_login(user)

        link = f'/api/garages/{garage.pk}/'

        updated_garage = {
            'name': 'Some Garage Updated',
        }

        response = self.client.patch(link, updated_garage, content_type='application/json')

        updated_garage = Garage.objects.get(pk = garage.pk)

        self.assertEqual(updated_garage.name, 'Some Garage Updated')
        self.assertEqual(response.status_code, status.HTTP_200_OK)