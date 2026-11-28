from django.urls import path
from services.views_api import GarageListCreateAPIView, GarageDetailAPIView

app_name = 'api_garage'

urlpatterns = [
    path('garages/', GarageListCreateAPIView.as_view(), name='garage_list_create_api'),

    path('garages/<int:pk>/', GarageDetailAPIView.as_view(), name='garage_detail_api'),




]