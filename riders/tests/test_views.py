from django.test import TestCase
from django.urls import reverse
from model_bakery import baker
from django.contrib.auth import get_user_model
from django.contrib.auth.models import Group
from riders.models import Rider

UserModel = get_user_model()


class RiderCreateViewTests(TestCase):
    def test_rider_profile_created_by_authenticated_user_and_authenticated_user_in_riders_group(self):
        user = baker.make(UserModel)

        registered_users_group = Group.objects.get(name='Registered Users')

        user.groups.add(registered_users_group)

        self.client.force_login(user)

        rider_profile = {
            'nickname': 'SomeRider',
            'city':'Plovdiv',
            'custom_city_or_village':'',
            'motorcycle_brand':'SomeBrand',
            'motorcycle_model':'SomeModel',
            'motorcycle_type':'Adventure',
            'experience_years':1,
            'phone_number':'00000000',
            'short_bio':'SomeBio',
        }

        rider_profile_create_link = reverse('riders:rider-create')

        response = self.client.post(rider_profile_create_link, rider_profile)

        rider_created = Rider.objects.get(nickname = 'SomeRider')

        self.assertEqual(rider_created.user, user)

        user_in_riders_group = user.groups.filter(name='Riders').exists()

        self.assertTrue(user_in_riders_group)
        self.assertEqual(response.status_code, 302)










