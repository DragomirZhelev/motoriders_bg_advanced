from django.test import TestCase
from model_bakery import baker
from datetime import timedelta
from django.utils import timezone

from rides.models import Ride, Notification
from rides.tasks import rides_in_status_planned_with_departure_date_in_the_past

class RideNotificationMessageTaskTest(TestCase):
    def test_ride_status_planned_with_departure_date_in_the_past_creates_notification_reminder_sent_updated(self):
        past_date = timezone.now() - timedelta(days=1)
        ride = baker.make(Ride, status = 'Planned', departure_date=past_date, reminder_sent = False)

        rides_in_status_planned_with_departure_date_in_the_past()

        notification_message = Notification.objects.filter(ride = ride).exists()
        self.assertTrue(notification_message)

        ride_updated_reminder_sent = Ride.objects.get(pk = ride.id)
        self.assertTrue(ride_updated_reminder_sent.reminder_sent)

