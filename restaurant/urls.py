from django.urls import include, path
from rest_framework.authtoken.views import obtain_auth_token
from rest_framework.routers import DefaultRouter

from . import views

# The router builds the list URL and the single-item URL for a viewset.
router = DefaultRouter()
router.register('tables', views.BookingViewSet)

urlpatterns = [
    # '' means nothing after the prefix set in littlelemon/urls.py.
    path('', views.home, name='home'),
    # Class-based views need .as_view() so Django can call them like a function.
    path('restaurant/menu/', views.MenuItemsView.as_view(), name='menu-items'),
    # <int:pk> takes a whole number from the URL and passes it to the view as pk.
    path('restaurant/menu/<int:pk>/', views.SingleMenuItemView.as_view(), name='menu-item'),
    # Adds the router's URLs, such as /restaurant/booking/tables/ and .../tables/1/.
    path('restaurant/booking/', include(router.urls)),
    # Send a username and password with POST to get that user's token.
    path('api-token-auth/', obtain_auth_token),
]
