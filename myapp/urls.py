from rest_framework.routers import DefaultRouter
from .views import Restaurantview
router=DefaultRouter()
router.register('restaurants', Restaurantview, basename='restaurant')
urlpatterns=[]
urlpatterns+=router.urls