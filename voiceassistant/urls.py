from django.urls import path
from .views import AvailableLandList, SaveClient


urlpatterns = [
    path('lands/', AvailableLandList.as_view(), name='voice-lands'),
    path('clients/', SaveClient.as_view(), name='voice-save-client'),
]