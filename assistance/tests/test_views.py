from django.test import TestCase
from model_bakery import baker
from django.contrib.auth import get_user_model
from django.contrib.auth.models import Group
from django.urls import reverse

from assistance.models import HelpRequest

UserModel = get_user_model()

class HelpRequestCreateViewTest(TestCase):
    def test_registered_user_no_rider_profile_can_not_create_help_request(self):
        user = baker.make(UserModel)
        registered_user_groups = Group.objects.get(name = 'Registered Users')
        user.groups.add(registered_user_groups)

        self.client.force_login(user)

        help_requests_create_link = reverse('assistance:help-request-create')
        response = self.client.get(help_requests_create_link)
        self.assertEqual(response.status_code, 403)

class HelpRequestEditViewTest(TestCase):
    def test_help_request_status_closed_cannot_be_edited(self):
        help_request = baker.make(HelpRequest, status = 'Closed')
        rider = help_request.rider
        user = rider.user

        riders_groups = Group.objects.get(name = 'Riders')
        user.groups.add(riders_groups)

        self.client.force_login(user)

        help_request_edit_link = reverse('assistance:help-request-edit', kwargs={'pk': help_request.pk})
        response = self.client.get(help_request_edit_link)

        self.assertEqual(response.status_code, 404)
