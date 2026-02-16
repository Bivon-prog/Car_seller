"""
URL routing for user API endpoints.
"""
from django.urls import path
from . import views

urlpatterns = [
    path('register/', views.register_user, name='user-register'),
    path('login/', views.login_user, name='user-login'),
    path('profile/', views.user_profile, name='user-profile'),
]
