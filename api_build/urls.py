from django.urls import path
from . import views
from .views import plant_list

from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
)
urlpatterns = [
    path('plants/', plant_list, name='plant-list'),
    path('plants/<int:id>/', plant_list, name='plant-detail'),
    
    
]