from rest_framework.generics import ListAPIView

from agent.models import Property
from .serializers import LandSerializer
from .permissions import HasVoiceKey

from rest_framework.response import Response
from rest_framework.views import APIView

from .models import Client
from .serializers import ClientSerializer
from .utils import normalize_phone

from rest_framework.generics import CreateAPIView
from .serializers import BookingSerializer, ClientSerializer, LandSerializer, CallLogSerializer


class AvailableLandList(ListAPIView):
    """Available land, optionally filtered by ?location="""
    serializer_class = LandSerializer
    authentication_classes = []
    permission_classes = [HasVoiceKey]
    pagination_class = None

    def get_queryset(self):
        lands = Property.objects.filter(status='available').select_related('prototype')
        location = self.request.query_params.get('location', '').strip()
        if location:
            lands = lands.filter(location__icontains=location)
        return lands.order_by('location', 'price')


class SaveClient(APIView):
    """Create a client, or update the one with the same phone number"""
    authentication_classes = []
    permission_classes = [HasVoiceKey]

    def post(self, request):
        data = request.data.copy()
        data['phone'] = normalize_phone(data.get('phone'))
        if not data['phone']:
            return Response({'phone': 'Enter a valid phone number.'}, status=400)

        if data.get('whatsapp_number'):
            data['whatsapp_number'] = normalize_phone(data['whatsapp_number'])
            if not data['whatsapp_number']:
                return Response({'whatsapp_number': 'Enter a valid number.'}, status=400)

        client = Client.objects.filter(phone=data['phone']).first()
        serializer = ClientSerializer(client, data=data, partial=client is not None)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data, status=200 if client else 201)

class CreateBooking(CreateAPIView):
    serializer_class = BookingSerializer
    authentication_classes = []
    permission_classes = [HasVoiceKey]


class CreateCallLog(CreateAPIView):
    serializer_class = CallLogSerializer
    authentication_classes = []
    permission_classes = [HasVoiceKey]