from rest_framework import status
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import AllowAny, IsAuthenticated
from django.contrib.auth import authenticate
from django.contrib.auth.models import User
from rest_framework_simplejwt.tokens import RefreshToken

from .serializers import UserRegistrationSerializer, UserSerializer


class RegisterView(APIView):
    """
    API endpoint for user registration.
    Public endpoint - no authentication required.
    """
    permission_classes = [AllowAny]
    
    def post(self, request):
        """
        Create a new user account.
        
        Request body:
        {
            "username": "john",
            "email": "john@example.com",
            "password": "secure123",
            "password2": "secure123"
        }
        """
        serializer = UserRegistrationSerializer(data=request.data)
        
        if serializer.is_valid():
            user = serializer.save()
            return Response({
                "message": "User registered successfully",
                "username": user.username,
                "email": user.email
            }, status=status.HTTP_201_CREATED)
        
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class LoginView(APIView):
    """
    API endpoint for user login.
    Returns JWT access and refresh tokens.
    Public endpoint - no authentication required.
    """
    permission_classes = [AllowAny]
    
    def post(self, request):
        """
        Authenticate user and return JWT tokens.
        
        Request body:
        {
            "username": "john",
            "password": "secure123"
        }
        """
        username = request.data.get('username')
        password = request.data.get('password')
        
        if not username or not password:
            return Response({
                "error": "Please provide both username and password"
            }, status=status.HTTP_400_BAD_REQUEST)
        
        # Authenticate user
        user = authenticate(username=username, password=password)
        
        if user is not None:
            # Generate JWT tokens
            refresh = RefreshToken.for_user(user)
            
            return Response({
                "message": "Login successful",
                "access": str(refresh.access_token),
                "refresh": str(refresh),
                "user": {
                    "id": user.id,
                    "username": user.username,
                    "email": user.email
                }
            }, status=status.HTTP_200_OK)
        else:
            return Response({
                "error": "Invalid credentials"
            }, status=status.HTTP_401_UNAUTHORIZED)


class UserProfileView(APIView):
    """
    API endpoint to get current user's profile.
    Protected endpoint - requires valid JWT token.
    """
    permission_classes = [IsAuthenticated]
    
    def get(self, request):
        """
        Get authenticated user's profile information.
        
        Headers required:
        Authorization: Bearer <access_token>
        """
        serializer = UserSerializer(request.user)
        return Response(serializer.data, status=status.HTTP_200_OK)


class DashboardView(APIView):
    """
    API endpoint for user dashboard.
    Protected endpoint - requires valid JWT token.
    """
    permission_classes = [IsAuthenticated]
    
    def get(self, request):
        """
        Get dashboard data for authenticated user.
        
        Headers required:
        Authorization: Bearer <access_token>
        """
        return Response({
            "message": f"Welcome to your dashboard, {request.user.username}!",
            "user_info": {
                "id": request.user.id,
                "username": request.user.username,
                "email": request.user.email,
                "is_staff": request.user.is_staff,
                "date_joined": request.user.date_joined
            }
        }, status=status.HTTP_200_OK)
