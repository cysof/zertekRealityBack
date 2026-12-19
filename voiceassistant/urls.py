from django.urls import path
from .views import AvailableLandList, SaveClient, CreateBooking, CreateCallLog, LookupClient, CreateDeskRequest


urlpatterns = [
    path('lands/', AvailableLandList.as_view(), name='voice-lands'),
    path('clients/', SaveClient.as_view(), name='voice-save-client'),
    path('bookings/', CreateBooking.as_view(), name='voice-create-booking'),
    path('calls/', CreateCallLog.as_view(), name='voice-create-call'),
    path('clients/lookup/', LookupClient.as_view(), name='voice-lookup-client'),
    path('desk-requests/', CreateDeskRequest.as_view(), name='voice-desk-request'),
]