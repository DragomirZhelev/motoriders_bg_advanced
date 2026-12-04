from django.test import TestCase
from django.core.exceptions import ValidationError
from common.validators import validate_names_only_letters, validate_phone_number, validate_riders_photo_image_size
from unittest.mock import Mock

class ValidateNamesOnlyLettersTests(TestCase):

    def test_validate_names_only_letters_valid_name(self):
        name = 'Dragomir'
        result = validate_names_only_letters(name)
        self.assertIsNone(result)


    def test_validate_names_only_letters_invalid_name(self):
        name = '123Dragomir!!!'
        with self.assertRaises(ValidationError):
            validate_names_only_letters(name)

class ValidatePhoneNumberTests(TestCase):
    def test_validate_phone_number_valid_number(self):
        phone_number = '0000000000'
        result = validate_phone_number(phone_number)
        self.assertIsNone(result)

    def test_validate_phone_number_invalid_number_not_only_digits(self):
        phone_number = '123Drago89877'
        with self.assertRaises(ValidationError):
            validate_phone_number(phone_number)

    def test_validate_phone_number_len_less_than_min_length(self):
        phone_number = '12345'
        with self.assertRaises(ValidationError):
            validate_phone_number(phone_number)



class ValidateRidersPhotoImageSizeTests(TestCase):
    def test_validate_riders_photo_image_size_is_valid_size(self):
        photo = Mock()
        photo.size = 4 * 1024 * 1024
        result = validate_riders_photo_image_size(photo)
        self.assertIsNone(result)

    def test_validate_riders_photo_image_size_is_more_than_max_allowed_size(self):
        photo = Mock()
        photo.size = 6 * 1024 * 1024
        with self.assertRaises(ValidationError):
            validate_riders_photo_image_size(photo)