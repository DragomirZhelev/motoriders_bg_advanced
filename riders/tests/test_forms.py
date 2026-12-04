from django.test import TestCase
from riders.forms import RiderCreateForm

class RiderCreateFormTets(TestCase):
    def test_if_city_equals_other_custom_city_or_village_is_blank_form_invalid(self):
        rider_profile = {
            'nickname': 'SomeRider',
            'city': 'Other',
            'custom_city_or_village': '',
            'motorcycle_brand': 'SomeBrand',
            'motorcycle_model': 'SomeModel',
            'motorcycle_type': 'Adventure',
            'experience_years': 1,
            'phone_number': '00000000',
            'short_bio': 'SomeBio',
        }
        form = RiderCreateForm(data=rider_profile)

        form_valid = form.is_valid()

        self.assertFalse(form_valid)

        self.assertIn('custom_city_or_village', form.errors)


    def test_if_city_is_not_other_then_custom_city_or_village_is_not_blank_form_invalid(self):
        rider_profile = {
            'nickname': 'SomeRider',
            'city': 'Plovdiv',
            'custom_city_or_village': 'SomeVillage',
            'motorcycle_brand': 'SomeBrand',
            'motorcycle_model': 'SomeModel',
            'motorcycle_type': 'Adventure',
            'experience_years': 1,
            'phone_number': '00000000',
            'short_bio': 'SomeBio',
        }

        form = RiderCreateForm(data=rider_profile)

        form_valid = form.is_valid()

        self.assertFalse(form_valid)

        self.assertIn('custom_city_or_village', form.errors)

