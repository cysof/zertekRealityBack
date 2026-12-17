from rest_framework import serializers
from agent.models import Property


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