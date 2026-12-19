from django.contrib import admin
from .models import Client, CallLog, Booking, DeskRequest



def land_label(land):
    if not land:
        return '-'
    return f"{land.location} - {land.sqft} sqm - ₦{land.price:,.0f}"


@admin.register(Client)
class ClientAdmin(admin.ModelAdmin):
    list_display = ['name', 'phone', 'preferred_language', 'can_call_back', 'can_whatsapp', 'created_at']
    list_filter = ['preferred_language', 'can_call_back', 'can_whatsapp']
    search_fields = ['name', 'phone', 'whatsapp_number']


@admin.register(CallLog)
class CallLogAdmin(admin.ModelAdmin):
    list_display = ['client', 'direction', 'outcome', 'land', 'callback_at', 'created_at']
    list_filter = ['direction', 'outcome']
    search_fields = ['client__name', 'client__phone']

@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = ['client', 'booking_type', 'land_info', 'scheduled_at', 'meeting_point', 'status']
    list_filter = ['booking_type', 'status', 'meeting_point']
    search_fields = ['client__name', 'client__phone']

    @admin.display(description='Land')
    def land_info(self, obj):
        return land_label(obj.land)

    def formfield_for_foreignkey(self, db_field, request, **kwargs):
        field = super().formfield_for_foreignkey(db_field, request, **kwargs)
        if db_field.name == 'land':
            field.label_from_instance = land_label
        return field

    
@admin.register(DeskRequest)
class DeskRequestAdmin(admin.ModelAdmin):
    list_display = ['client', 'request_type', 'status', 'preferred_time', 'created_at']
    list_filter = ['request_type', 'status']
    search_fields = ['client__name', 'client__phone', 'details']