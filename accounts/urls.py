from django.urls import path
from rest_framework_simplejwt.views import TokenRefreshView
from .views import *

urlpatterns = [
    path('register/', create_accoun_api_vievs),
    path('login/', LoginAPIview.as_view()),
    path('logout/', LogoutAPIView.as_view()),
    path('refresh/', TokenRefreshView.as_view()),
]
