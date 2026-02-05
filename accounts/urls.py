from django.urls import path
from rest_framework_simplejwt.views import TokenRefreshView
from .views import RegisterView, LoginView, UserProfileView, DashboardView

urlpatterns = [
    # User Registration & Login
    path('register/', RegisterView.as_view(), name='register'),
    path('login/', LoginView.as_view(), name='login'),
    
    # Protected Endpoints
    path('profile/', UserProfileView.as_view(), name='user-profile'),
    path('dashboard/', DashboardView.as_view(), name='dashboard'),
    
    # Token Refresh (built-in from simplejwt)
    path('token/refresh/', TokenRefreshView.as_view(), name='token-refresh'),
]
