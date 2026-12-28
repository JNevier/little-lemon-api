from datetime import date

from django.shortcuts import render
from rest_framework import generics

from .models import Menu
from .serializers import MenuSerializer


def home(request):
    # The context is a dictionary of values the template can use.
    context = {'current_year': date.today().year}
    return render(request, 'index.html', context)


class MenuItemsView(generics.ListCreateAPIView):
    # GET returns every item; POST adds a new one.
    queryset = Menu.objects.all()
    serializer_class = MenuSerializer


class SingleMenuItemView(generics.RetrieveUpdateDestroyAPIView):
    # GET reads one item, PUT and PATCH change it, DELETE removes it.
    queryset = Menu.objects.all()
    serializer_class = MenuSerializer
