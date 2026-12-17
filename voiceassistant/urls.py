from django.urls import path
from .views import AvailableLandList

urlpatterns = [
    path('lands/', AvailableLandList.as_view(), name='voice-lands'),
]