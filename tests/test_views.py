from django.test import TestCase
from django.urls import reverse

from restaurant.models import Menu
from restaurant.serializers import MenuSerializer


class MenuViewTest(TestCase):
    def setUp(self):
        # Every test in this class starts with these two items.
        Menu.objects.create(title="Greek salad", price=12.50, inventory=20)
        Menu.objects.create(title="Bruschetta", price=7.99, inventory=15)

    def test_getall(self):
        # reverse() finds the URL from its route name.
        response = self.client.get(reverse('menu-items'))

        # Turn the saved items into the same format the API sends.
        items = Menu.objects.all()
        serializer = MenuSerializer(items, many=True)

        self.assertEqual(response.status_code, 200)
        # Make sure both items came back, so two empty lists can't pass.
        self.assertEqual(len(response.data), 2)
        self.assertEqual(response.data, serializer.data)
