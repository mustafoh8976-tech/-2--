from rest_framework.routers import DefaultRouter
from django.urls import path, include
from .views import *


router = DefaultRouter()
router.register('product', ProductViewSet)
router.register('wishlist', WishlistViewSet)
router.register('message', MessageViewSet)


urlpatterns = [
    path('', include(router.urls))
]
