from django.urls import path
from .views import UserProfileCreateView

urlpatterns = [
    path('register/', UserProfileCreateView.as_view(), name='user-register'),
    
]
