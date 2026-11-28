from rest_framework.generics import ListCreateAPIView, RetrieveUpdateDestroyAPIView
from rest_framework.permissions import IsAuthenticatedOrReadOnly
from services.models import Garage
from services.serializers import GarageSerializer
from rest_framework.exceptions import PermissionDenied

class GarageListCreateAPIView(ListCreateAPIView):
    queryset = Garage.objects.all()
    serializer_class = GarageSerializer
    permission_classes = (IsAuthenticatedOrReadOnly,)

    def perform_create(self, serializer):
        serializer.save(owner = self.request.user)

class GarageDetailAPIView(RetrieveUpdateDestroyAPIView):
    queryset = Garage.objects.all()
    serializer_class = GarageSerializer
    permission_classes = (IsAuthenticatedOrReadOnly,)

    def get_object(self):
        garage = super().get_object()
        methods = ['PUT', 'PATCH', 'DELETE']

        if self.request.method in methods:
            if self.request.user != garage.owner:
                raise PermissionDenied('Only the owner of the garage can modify it')

        return garage





