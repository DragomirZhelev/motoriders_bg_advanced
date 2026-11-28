from rest_framework import serializers
from rides.models import Ride

class RideSerializer(serializers.ModelSerializer):
    ride_organizer_full_name = serializers.CharField(source='ride_organizer.user.get_full_name', read_only=True,)
    ride_organizer_nickname = serializers.CharField(source='ride_organizer.nickname', read_only=True,)
    count_participants = serializers.IntegerField(source='participants.count', read_only=True,)

    class Meta:
        model = Ride
        fields = (
            'id',
            'title',
            'ride_organizer_full_name',
            'ride_organizer_nickname',
            'count_participants',
            'meeting_point',
            'city',
            'custom_city_or_village',
            'destination',
            'departure_date',
            'estimated_duration_hours',
            'distance',
            'road_types',
            'road_difficulty',
            'status',
            'maximum_riders_to_join',
            'description',
            'created_at',
            'updated_at',
        )