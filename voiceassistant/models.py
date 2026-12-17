from django.db import models


class Client(models.Model):
    """A caller the voice assistant can remember"""
    LANGUAGE_CHOICES = (
        ('en', 'English'),
        ('ha', 'Hausa'),
        ('ig', 'Igbo'),
        ('yo', 'Yoruba'),
    )

    name = models.CharField(max_length=200, blank=True)
    phone = models.CharField(max_length=20, unique=True)
    whatsapp_number = models.CharField(max_length=20, blank=True)
    preferred_language = models.CharField(
        max_length=2, choices=LANGUAGE_CHOICES, default='en'
    )
    preferred_location = models.CharField(max_length=100, blank=True)
    can_call_back = models.BooleanField(default=False)
    can_whatsapp = models.BooleanField(default=False)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.name or 'Unknown'} - {self.phone}"