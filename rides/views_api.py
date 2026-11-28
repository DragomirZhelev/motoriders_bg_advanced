from rest_framework.generics import ListAPIView, RetrieveAPIView
from rest_framework.permissions import AllowAny
from rides.models import Ride
from rides.serializers import RideSerializer

class RideListAPIView(ListAPIView):
    queryset = Ride.objects.all()
    serializer_class = RideSerializer
    permission_classes = (AllowAny,)

class RideDetailAPIView(RetrieveAPIView):
    queryset = Ride.objects.all()
    serializer_class = RideSerializer
    permission_classes = (AllowAny,)