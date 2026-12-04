from django.contrib.auth.models import Group
from django.test import TestCase
from model_bakery import baker
from django.urls import reverse
from accounts.models import AppUser
from services.models import Garage, GarageReview

class GarageReviewCreateViewTests(TestCase):
    def test_garage_owner_can_not_provide_review_for_hiw_own_garage(self):
        user = baker.make(AppUser)
        garage = baker.make(Garage, owner=user)

        registered_users_group = Group.objects.get(name='Registered Users')
        user.groups.add(registered_users_group)

        self.client.force_login(user)
        link = reverse('services:garage_review_create')

        data = {
            'garage': garage.pk,
            'rating': 3,
            'comment': 'Some comment for a really good garage',
        }

        response = self.client.post(link, data)

        review = GarageReview.objects.filter(garage = garage, reviewer = user).exists()
        self.assertFalse(review)
        self.assertContains(response, 'The owner of the garage can not provide review for it')



    def test_user_can_not_provide_second_review_for_the_same_garage(self):
        user = baker.make(AppUser)
        garage = baker.make(Garage)
        registered_users_group = Group.objects.get(name='Registered Users')
        user.groups.add(registered_users_group)

        baker.make(GarageReview, garage=garage, reviewer=user)

        self.client.force_login(user)

        link = reverse('services:garage_review_create')

        review = {
            'garage': garage.pk,
            'rating': 1,
            'comment': 'Some comment for a really good garage for a second time',
        }

        response = self.client.post(link, review)

        self.assertContains(response, 'Can not provide another review for the same garage')