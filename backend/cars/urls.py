"""
URL routing for car API endpoints.
"""
from django.urls import path
from . import views

urlpatterns = [
    path('', views.car_list, name='car-list'),
    path('<str:vin>/', views.car_detail, name='car-detail'),
]
