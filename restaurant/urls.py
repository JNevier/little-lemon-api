from django.urls import path

from . import views

urlpatterns = [
    # '' means nothing after the prefix set in littlelemon/urls.py.
    path('', views.home, name='home'),
    # Class-based views need .as_view() so Django can call them like a function.
    path('restaurant/menu/', views.MenuItemsView.as_view(), name='menu-items'),
]
