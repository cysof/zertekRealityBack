import re


def normalize_phone(value):
    """Return a phone number as +234..., or '' if it is too short or long"""
    text = str(value or '').strip()
    digits = re.sub(r'\D', '', text)
    if len(digits) == 11 and digits.startswith('0'):
        digits = '234' + digits[1:]
    elif not (text.startswith('+') or digits.startswith('234')):
        return ''
    return '+' + digits if 10 <= len(digits) <= 15 else ''