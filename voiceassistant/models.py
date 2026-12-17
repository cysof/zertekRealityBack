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


class CallLog(models.Model):
    """One call between the assistant and a client"""
    DIRECTION_CHOICES = (
        ('inbound', 'Inbound'),
        ('outbound', 'Outbound'),
    )
    OUTCOME_CHOICES = (
        ('completed', 'Completed'),
        ('unfinished', 'Unfinished'),
        ('dropped', 'Dropped'),
        ('no_answer', 'No Answer'),
    )

    client = models.ForeignKey(Client, on_delete=models.CASCADE, related_name='calls')
    land = models.ForeignKey(
        'agent.Property', on_delete=models.SET_NULL,
        null=True, blank=True, related_name='calls'
    )
    direction = models.CharField(max_length=10, choices=DIRECTION_CHOICES)
    outcome = models.CharField(max_length=20, choices=OUTCOME_CHOICES, default='unfinished')
    summary = models.TextField(blank=True)
    pending = models.TextField(blank=True)
    unanswered_questions = models.TextField(blank=True)
    callback_at = models.DateTimeField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.client} - {self.direction} - {self.outcome}"


class Booking(models.Model):
    """An inspection or office visit booked through the assistant"""
    TYPE_CHOICES = (
        ('inspection', 'Inspection'),
        ('office_visit', 'Office Visit'),
    )
    MEETING_CHOICES = (
        ('office', 'Meet at office'),
        ('pickup', 'Pick up client'),
    )
    STATUS_CHOICES = (
        ('booked', 'Booked'),
        ('completed', 'Completed'),
        ('missed', 'Did not happen'),
        ('cancelled', 'Cancelled'),
    )

    client = models.ForeignKey(Client, on_delete=models.CASCADE, related_name='bookings')
    land = models.ForeignKey(
        'agent.Property', on_delete=models.SET_NULL,
        null=True, blank=True, related_name='bookings'
    )
    booking_type = models.CharField(max_length=20, choices=TYPE_CHOICES)
    scheduled_at = models.DateTimeField()
    meeting_point = models.CharField(max_length=10, choices=MEETING_CHOICES, default='office')
    pickup_location = models.CharField(max_length=255, blank=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='booked')
    feedback = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-scheduled_at']

    def __str__(self):
        return f"{self.client} - {self.booking_type} - {self.scheduled_at}"

class DeskRequest(models.Model):
    """A complaint or call-back request for the desk officer"""
    TYPE_CHOICES = (
        ('complaint', 'Complaint'),
        ('callback', 'Call-back Request'),
    )
    STATUS_CHOICES = (
        ('open', 'Open'),
        ('in_progress', 'In Progress'),
        ('resolved', 'Resolved'),
    )

    client = models.ForeignKey(Client, on_delete=models.CASCADE, related_name='desk_requests')
    request_type = models.CharField(max_length=20, choices=TYPE_CHOICES)
    details = models.TextField()
    preferred_time = models.DateTimeField(null=True, blank=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='open')
    officer_note = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.client} - {self.request_type} - {self.status}"