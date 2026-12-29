from django.test import TestCase

from restaurant.models import Menu


# TestCase runs each test in a temporary database, so your real menu is not touched.
class MenuModelTest(TestCase):
    # Django only runs methods whose names start with "test".
    def test_menu_item_text(self):
        # Arrange and act: save one item in the temporary database.
        item = Menu.objects.create(title="IceCream", price=80, inventory=100)

        # Assert: compare the real text with the text we expect.
        self.assertEqual(str(item), "IceCream : 80")
