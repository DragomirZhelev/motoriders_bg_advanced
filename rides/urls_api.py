from django.urls import path
from rides.views_api import RideListAPIView, RideDetailAPIView

app_name = 'api_rides'

urlpatterns = [
    path('rides/', RideListAPIView.as_view(), name = 'ride_list_api'),

    path('rides/<int:pk>/', RideDetailAPIView.as_view(), name = 'ride_detail_api'),


]