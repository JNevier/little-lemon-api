from rest_framework import serializers

from .models import Menu


class MenuSerializer(serializers.ModelSerializer):
    # Turns Menu objects into JSON, and checks incoming JSON before it is saved.
    class Meta:
        model = Menu
        fields = ['id', 'title', 'price', 'inventory']
