from celery import shared_task
from django.utils import timezone
from rides.models import Ride, Notification
from django.core.mail import send_mail


@shared_task
def rides_in_status_planned_with_departure_date_in_the_past():
    now = timezone.now()

    planned_rides = Ride.objects.filter(status = 'Planned', reminder_sent = False, departure_date__lt = now,)

    for ride in planned_rides:
        ride_organizer = ride.ride_organizer
        user = ride_organizer.user
        user_email = user.email
        user_name = user.get_full_name()

        subject = 'You have created a ride with status Planned, where departure date is already in the past - update the status!'

        message = (
            f'Hello {user_name},\n\n'
            f'Your ride "{ride.title}" is still in status Planned, '
            f'but its departure date is already in the past.\n\n'
            f'Departure: {ride.departure_date}\n'
            f'Please update the ride status to Completed or Cancelled, '
            f'or change the departure date if the ride has been postponed.\n\n'
            f'Thanks for your kind cooperation on that.\n\n'
            f'MotoRiders BG'
        )

        notification = Notification.objects.filter(ride = ride).first()
        if notification:
            notification.message = message
            notification.save()

        else:
            notification = Notification.objects.create(user = user, ride = ride, message = message)



        send_mail(subject = subject, message = message, from_email= None, recipient_list = [user_email])

        ride.reminder_sent = True

        ride.save()
