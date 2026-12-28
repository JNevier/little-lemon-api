from django.contrib import admin

from .models import Booking, Menu

# Show these models in the admin site at /admin/.
admin.site.register(Menu)
admin.site.register(Booking)
