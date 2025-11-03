from django.test import TestCase
from .models import Item

class ItemModelTest(TestCase):
    def test_create_item(self):
        item = Item.objects.create(name='Prueba')
        self.assertEqual(str(item), 'Prueba')
