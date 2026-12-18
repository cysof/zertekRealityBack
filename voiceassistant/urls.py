from django.urls import path
from .views import AvailableLandList, SaveClient, CreateBooking, CreateCallLog


urlpatterns = [
    path('lands/', AvailableLandList.as_view(), name='voice-lands'),
    path('clients/', SaveClient.as_view(), name='voice-save-client'),
    path('bookings/', CreateBooking.as_view(), name='voice-create-booking'),
    path('calls/', CreateCallLog.as_view(), name='voice-create-call'),
]