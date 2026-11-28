from rest_framework import serializers
from django.db.models import Avg
from services.models import Service, Garage

class ServiceSerializer(serializers.ModelSerializer):
    class Meta:
        model = Service
        fields = '__all__'


class GarageSerializer(serializers.ModelSerializer):
    owner_name = serializers.CharField(source='owner.get_full_name', read_only=True)
    services = ServiceSerializer(many=True, read_only=True)
    services_to_select = serializers.SlugRelatedField(source='services', slug_field='name', queryset=Service.objects.all(), many=True, write_only=True)
    average_rating = serializers.SerializerMethodField(method_name='calculate_average_rating')

    def calculate_average_rating(self, obj):
        rating = obj.reviews.aggregate(average_rating = Avg('rating'))
        return rating['average_rating']


    class Meta:
        model = Garage

        fields = (
            'id',
            'owner_name',
            'name',
            'description',
            'city',
            'address',
            'phone_number',
            'email',
            'services',
            'services_to_select',
            'average_rating',
            'created_at',
            'updated_at',
        )



