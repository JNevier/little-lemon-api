from django.urls import path

from . import views

urlpatterns = [
    # '' means nothing after the prefix set in littlelemon/urls.py.
    path('', views.home, name='home'),
]
