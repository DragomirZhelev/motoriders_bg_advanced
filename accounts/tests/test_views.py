from django.test import TestCase
from django.contrib.auth import get_user_model
from django.urls import reverse
from django.contrib.auth.models import Group
from rides.models import Ride, Notification
from riders.models import Rider
from model_bakery import baker
from django.utils import timezone
from datetime import timedelta, datetime

UserModel = get_user_model()

class AppUserCreateViewTests(TestCase):
    def test_registration_creates_user_assigns_to_group_success(self):
        user = {
            'username': 'dragomir',
            'first_name': 'Dragomir',
            'last_name': 'Dragomir',
            'email': 'dragomir@gmail.com',
            'password1': 'somepassword1',
            'password2': 'somepassword1',
        }

        registration_url = reverse('accounts:register')

        response = self.client.post(registration_url, user)

        user_created = UserModel.objects.filter(username='dragomir').exists()

        self.assertTrue(user_created)

        existing_user = UserModel.objects.get(username='dragomir')

        existing_user_in_group = existing_user.groups.filter(name='Registered Users').exists()

        self.assertTrue(existing_user_in_group)

        self.assertRedirects(response, reverse('accounts:login'))

class MyProfileViewTests(TestCase):
    def test_anonymous_trying_to_reach_my_profile_page_redirected_302(self):
        my_profile_link = reverse('accounts:my_profile')
        response = self.client.get(my_profile_link)
        self.assertEqual(response.status_code, 302)


    def test_my_profile_shows_notification_for_ride_with_date_in_the_past(self):
        user = baker.make(UserModel, username='dragomir')
        rider = baker.make(Rider, user = user)
        past_date = timezone.now() - timedelta(days=1)
        ride = baker.make(Ride, ride_organizer = rider, status = 'Planned', departure_date = past_date, reminder_sent = True)
        notification = baker.make(Notification, user = user, ride = ride, message = 'You have a ride in status planned with a departure date in the past')

        self.client.force_login(user)

        my_profile_page_link = reverse('accounts:my_profile')

        response = self.client.get(my_profile_page_link)

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, notification.message)


