from rest_framework import serializers
from agent.models import Property
from .models import Client, Booking
from .rules import LAGOS, booking_time_error
from .utils import normalize_phone

class LandSerializer(serializers.ModelSerializer):
    size_sqm = serializers.ReadOnlyField(source='sqft')
    prototype = serializers.CharField(source='prototype.name', default=None, read_only=True)

    class Meta:
        model = Property
        fields = [
            'id', 'title', 'location', 'address', 'price', 'size_sqm',
            'title_document', 'development_type', 'prototype',
            'description', 'amenities',
        ]

class ClientSerializer(serializers.ModelSerializer):
    class Meta:
        model = Client
        fields = [
            'id', 'name', 'phone', 'whatsapp_number', 'preferred_language',
            'preferred_location', 'can_call_back', 'can_whatsapp',
        ]

class BookingSerializer(serializers.ModelSerializer):
    phone = serializers.CharField(write_only=True)
    land = serializers.PrimaryKeyRelatedField(
        queryset=Property.objects.filter(status='available'),
        required=False, allow_null=True,
    )
    scheduled_at = serializers.DateTimeField(default_timezone=LAGOS)

    class Meta:
        model = Booking
        fields = [
            'id', 'phone', 'land', 'booking_type', 'scheduled_at',
            'meeting_point', 'pickup_location', 'status',
        ]
        read_only_fields = ['status']

    def validate(self, data):
        phone = normalize_phone(data.pop('phone'))
        data['client'] = Client.objects.filter(phone=phone).first()
        if not data['client']:
            raise serializers.ValidationError({'phone': 'Save the client first.'})

        error = booking_time_error(data['booking_type'], data['scheduled_at'])
        if error:
            raise serializers.ValidationError({'scheduled_at': error})

        if data['booking_type'] == 'inspection' and not data.get('land'):
            raise serializers.ValidationError({'land': 'Choose the land to inspect.'})

        if data.get('meeting_point') == 'pickup':
            if data['booking_type'] == 'office_visit':
                raise serializers.ValidationError({'meeting_point': 'Office visits are at the office.'})
            if not data.get('pickup_location'):
                raise serializers.ValidationError({'pickup_location': 'Where should we pick you up?'})
        return data