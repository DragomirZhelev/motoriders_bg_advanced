from django.core.exceptions import ValidationError

def validate_names_only_letters(value): # add help_text: Names may contain only letters, no digits, no punctuation, no special symbols in the form
    if not value.isalpha():
        raise ValidationError("Names may contain only letters, no digits, no punctuation, no special symbols!")

def validate_phone_number(value):
    if not value.isdigit():
        raise ValidationError("Phone numbers may contain only digits")
    if len(value) < 7:
        raise ValidationError("Phone numbers shall contain at least 7 digits")

def validate_riders_photo_image_size(image):
    max_allowed_size = 5 * 1024 *  1024
    if image.size > max_allowed_size:
        raise ValidationError("The size of your rider's profile photo can not be larger than 5MB.")