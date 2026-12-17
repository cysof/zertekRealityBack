import secrets

from django.conf import settings
from rest_framework.permissions import BasePermission


class HasVoiceKey(BasePermission):
    """Allow only requests that carry the voice agent's secret key"""

    def has_permission(self, request, view):
        expected = settings.VOICE_API_KEY
        sent = request.headers.get('X-Voice-Key', '')
        return bool(expected) and secrets.compare_digest(sent.encode(), expected.encode())