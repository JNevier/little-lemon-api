from django.db import models


class Menu(models.Model):
    title = models.CharField(max_length=255)
    # DecimalField stores exact amounts; a float can be slightly off, which is bad for money.
    price = models.DecimalField(max_digits=10, decimal_places=2)
    inventory = models.IntegerField()

    def __str__(self):
        # The text shown for one item, for example "Greek salad : 12.50".
        return f'{self.title} : {self.price}'


class Booking(models.Model):
    name = models.CharField(max_length=255)
    no_of_guests = models.IntegerField()
    booking_date = models.DateTimeField()

    def __str__(self):
        return self.name
