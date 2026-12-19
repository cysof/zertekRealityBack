from rest_framework import serializers
from agent.models import Property
from .models import Booking, CallLog, Client, DeskRequest
from .rules import LAGOS, booking_time_error
from .utils import normalize_phone
from django.db import transaction
from django.utils import timezone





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
    day_name = serializers.CharField(write_only=True, required=False)
    scheduled_text = serializers.SerializerMethodField()

    class Meta:
        model = Booking
        fields = [
            'id', 'phone', 'land', 'booking_type', 'scheduled_at', 'day_name', 'scheduled_text',
            'meeting_point', 'pickup_location', 'status',
        ]
        read_only_fields = ['status']

    def validate(self, data):
        day_name = data.pop('day_name', '').strip()
        if day_name:
            when = data['scheduled_at'].astimezone(LAGOS)
            if when.strftime('%A').lower() != day_name.lower():
                raise serializers.ValidationError({
                    'scheduled_at': f"{when:%d %B %Y} is a {when:%A}, not a {day_name.title()}. "
                                    f"Check the calendar and use the date that matches the weekday."
                })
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

    def get_scheduled_text(self, obj):
        return obj.scheduled_at.astimezone(LAGOS).strftime('%A, %d %B %Y at %I:%M %p')


class DeskRequestInputSerializer(serializers.ModelSerializer):
    preferred_time = serializers.DateTimeField(
        default_timezone=LAGOS, required=False, allow_null=True
    )

    class Meta:
        model = DeskRequest
        fields = ['request_type', 'details', 'preferred_time']


class CallLogSerializer(serializers.ModelSerializer):
    phone = serializers.CharField(write_only=True)
    land = serializers.PrimaryKeyRelatedField(
        queryset=Property.objects.all(), required=False, allow_null=True
    )
    callback_at = serializers.DateTimeField(
        default_timezone=LAGOS, required=False, allow_null=True
    )
    desk_request = DeskRequestInputSerializer(write_only=True, required=False)

    class Meta:
        model = CallLog
        fields = [
            'id', 'phone', 'land', 'direction', 'outcome', 'summary',
            'pending', 'unanswered_questions', 'callback_at', 'desk_request',
        ]

    def validate(self, data):
        phone = normalize_phone(data.pop('phone'))
        data['client'] = Client.objects.filter(phone=phone).first()
        if not data['client']:
            raise serializers.ValidationError({'phone': 'Save the client first.'})
        return data

    def create(self, validated_data):
        desk = validated_data.pop('desk_request', None)
        with transaction.atomic():
            call = CallLog.objects.create(**validated_data)
            if desk:
                DeskRequest.objects.create(client=call.client, **desk)
        return call

class CallSummarySerializer(serializers.ModelSerializer):
    land_title = serializers.CharField(source='land.title', default=None, read_only=True)

    class Meta:
        model = CallLog
        fields = [
            'direction', 'outcome', 'summary', 'pending',
            'unanswered_questions', 'callback_at', 'created_at', 'land_title',
        ]


class BookingSummarySerializer(serializers.ModelSerializer):
    land_title = serializers.CharField(source='land.title', default=None, read_only=True)

    class Meta:
        model = Booking
        fields = [
            'booking_type', 'scheduled_at', 'meeting_point',
            'pickup_location', 'land_title',
        ]


class DeskRequestSerializer(serializers.ModelSerializer):
    phone = serializers.CharField(write_only=True)
    preferred_time = serializers.DateTimeField(
        default_timezone=LAGOS, required=False, allow_null=True
    )

    class Meta:
        model = DeskRequest
        fields = ['id', 'phone', 'request_type', 'details', 'preferred_time', 'status']
        read_only_fields = ['status']

    def validate(self, data):
        phone = normalize_phone(data.pop('phone'))
        data['client'] = Client.objects.filter(phone=phone).first()
        if not data['client']:
            raise serializers.ValidationError({'phone': 'Save the client first.'})

        when = data.get('preferred_time')
        if when and when <= timezone.now():
            raise serializers.ValidationError({'preferred_time': 'That time has already passed.'})
        return data