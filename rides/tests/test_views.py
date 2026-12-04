from riders.models import Rider
from django.test import TestCase
from model_bakery import baker
from rides.models import Ride
from django.contrib.auth.models import Group
from django.urls import reverse

class JoinRideViewTest(TestCase):
    def test_ride_organizer_can_not_join_ride(self):
        ride = baker.make(Ride, status = 'Planned')
        organizer = ride.ride_organizer
        user = organizer.user
        riders_group = Group.objects.get(name='Riders')
        user.groups.add(riders_group)

        self.client.force_login(user)

        link_to_join_ride = reverse('rides:join-ride', kwargs={'pk': ride.pk})

        response = self.client.post(link_to_join_ride)

        organizer_joined_ride = ride.participants.filter(pk = organizer.pk).exists()

        self.assertFalse(organizer_joined_ride)

        self.assertEqual(response.status_code, 200)


    def test_rider_can_not_join_ride_if_max_number_participants_reached(self):
        ride = baker.make(Ride, status = 'Planned', maximum_riders_to_join = 2)

        rider1 = baker.make(Rider)
        rider2 = baker.make(Rider)

        ride.participants.add(rider1)
        ride.participants.add(rider2)

        new_rider = baker.make(Rider)
        user = new_rider.user

        rider_group = Group.objects.get(name='Riders')
        user.groups.add(rider_group)

        self.client.force_login(user)

        link_to_join_ride = reverse('rides:join-ride', kwargs={'pk': ride.pk})

        response = self.client.post(link_to_join_ride)

        new_rider_not_joined = ride.participants.filter(pk = new_rider.pk).exists()

        self.assertFalse(new_rider_not_joined)

        self.assertEqual(response.status_code, 200)



