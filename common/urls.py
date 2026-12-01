from django.urls import path

from common.views import HomePageView, PrivacyPolicyView

urlpatterns = [
    path('', HomePageView.as_view(), name = 'home-page'),

    path('privacy-policy/', PrivacyPolicyView.as_view(), name='privacy-policy'),


]

