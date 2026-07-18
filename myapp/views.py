from rest_framework import viewsets
from .models import Restaurant
from .serializers import RestaurantSerializer

class Restaurantview(viewsets.ModelViewSet):
    queryset = Restaurant.objects.all()
    serializer_class = RestaurantSerializer