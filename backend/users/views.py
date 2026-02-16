"""
API views for user authentication and profile management.
"""
from rest_framework import status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework_simplejwt.tokens import RefreshToken
from django.contrib.auth.hashers import make_password, check_password
from datetime import datetime
import uuid

from .models import User


@api_view(['POST'])
@permission_classes([AllowAny])
def register_user(request):
    """
    Register a new user.
    """
    try:
        email = request.data.get('email')
        username = request.data.get('username')
        password = request.data.get('password')
        first_name = request.data.get('first_name', '')
        last_name = request.data.get('last_name', '')
        
        # Validation
        if not email or not username or not password:
            return Response(
                {'error': 'Email, username, and password are required'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        # Check if user already exists
        if User.objects.filter(email=email).exists():
            return Response(
                {'error': 'User with this email already exists'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        # Hash password
        password_hash = make_password(password)
        
        # Create user
        user = User.objects.create(
            email=email,
            username=username,
            password_hash=password_hash,
            first_name=first_name,
            last_name=last_name
        )
        
        # Generate JWT tokens for auto-login
        refresh = RefreshToken()
        refresh['user_id'] = str(user.user_id)
        refresh['email'] = user.email
        refresh['username'] = user.username
        
        return Response(
            {
                'message': 'User registered successfully',
                'access': str(refresh.access_token),
                'refresh': str(refresh),
                'user': {
                    'user_id': str(user.user_id),
                    'email': user.email,
                    'username': user.username,
                    'first_name': user.first_name,
                    'last_name': user.last_name
                }
            },
            status=status.HTTP_201_CREATED
        )
        
    except Exception as e:
        return Response(
            {'error': f'Failed to register user: {str(e)}'},
            status=status.HTTP_500_INTERNAL_SERVER_ERROR
        )


@api_view(['POST'])
@permission_classes([AllowAny])
def login_user(request):
    """
    Login user and return JWT tokens.
    """
    try:
        email = request.data.get('email')
        password = request.data.get('password')
        
        print(f"Login attempt - Email: {email}, Password length: {len(password) if password else 0}")
        
        if not email or not password:
            return Response(
                {'error': 'Email and password are required'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        # Find user
        user = User.objects.filter(email=email).first()
        
        if not user:
            print(f"User not found for email: {email}")
            return Response(
                {'error': 'Invalid credentials'},
                status=status.HTTP_401_UNAUTHORIZED
            )
        
        print(f"User found: {user.username}, checking password...")
        
        # Check password
        if not check_password(password, user.password_hash):
            print(f"Password check failed for user: {user.username}")
            return Response(
                {'error': 'Invalid credentials'},
                status=status.HTTP_401_UNAUTHORIZED
            )
        
        print(f"Password valid! Generating tokens...")
        
        # Generate JWT tokens
        refresh = RefreshToken()
        refresh['user_id'] = str(user.user_id)
        refresh['email'] = user.email
        refresh['username'] = user.username
        
        return Response(
            {
                'access': str(refresh.access_token),
                'refresh': str(refresh),
                'user': {
                    'user_id': str(user.user_id),
                    'email': user.email,
                    'username': user.username,
                    'first_name': user.first_name,
                    'last_name': user.last_name
                }
            },
            status=status.HTTP_200_OK
        )
        
    except Exception as e:
        return Response(
            {'error': f'Failed to login: {str(e)}'},
            status=status.HTTP_500_INTERNAL_SERVER_ERROR
        )


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def user_profile(request):
    """
    Get authenticated user's profile.
    Note: This is a simplified example. In production, you'd integrate
    with Django's authentication system or use JWT claims.
    """
    try:
        # In a real implementation, extract user_id from JWT token
        # For now, this is a placeholder
        return Response(
            {
                'message': 'Profile endpoint',
                'note': 'Integrate with JWT authentication to retrieve user data'
            },
            status=status.HTTP_200_OK
        )
        
    except Exception as e:
        return Response(
            {'error': f'Failed to fetch profile: {str(e)}'},
            status=status.HTTP_500_INTERNAL_SERVER_ERROR
        )
