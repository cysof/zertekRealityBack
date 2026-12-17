from django.contrib import admin
from .models import Client


@admin.register(Client)
class ClientAdmin(admin.ModelAdmin):
    list_display = ['name', 'phone', 'preferred_language', 'can_call_back', 'can_whatsapp', 'created_at']
    list_filter = ['preferred_language', 'can_call_back', 'can_whatsapp']
    search_fields = ['name', 'phone', 'whatsapp_number']