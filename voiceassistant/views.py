from rest_framework.generics import ListAPIView
from rest_framework.permissions import AllowAny

from agent.models import Property
from .serializers import LandSerializer
from .permissions import HasVoiceKey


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