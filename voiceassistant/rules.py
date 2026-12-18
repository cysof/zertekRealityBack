from datetime import time
from zoneinfo import ZoneInfo

from django.utils import timezone

LAGOS = ZoneInfo('Africa/Lagos')


def booking_time_error(booking_type, when):
    """Return why this time can't be booked, or None if it can"""
    if when <= timezone.now():
        return 'That time has already passed.'

    local = when.astimezone(LAGOS)
    day = local.weekday()  # Monday is 0, Sunday is 6

    if booking_type == 'office_visit':
        if day > 4:
            return 'Office visits are Monday to Friday only.'
        opens = time(8)
    else:
        opens = time(15) if day == 6 else time(10)

    if not opens <= local.time() < time(17):
        return f"Choose a time from {opens.strftime('%I%p').lstrip('0')} to before 5PM."
    return None