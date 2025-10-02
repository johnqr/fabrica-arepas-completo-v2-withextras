from django.test import TestCase
from .models import Arepa

class ArepaModelTest(TestCase):
    def test_create_arepa(self):
        a = Arepa.objects.create(name='Test arepa', price=1200)
        self.assertEqual(a.name, 'Test arepa')
