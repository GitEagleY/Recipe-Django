"""
URL configuration for users app.
"""
from django.urls import path, include
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView

from . import views

app_name = 'users'

urlpatterns = [
    # JWT Authentication
    path('token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    
    # Djoser endpoints for registration, password reset, etc.
    path('', include('djoser.urls')),
    path('', include('djoser.urls.jwt')),
    
    # User profile
    path('me/', views.current_user, name='current_user'),
    path('profile/', views.UserProfileView.as_view(), name='user_profile'),
    path('users/<str:username>/', views.PublicUserProfileView.as_view(), name='public_profile'),
]
