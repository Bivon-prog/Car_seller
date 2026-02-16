"""
Serializers for car models.
"""
from rest_framework import serializers
from decimal import Decimal


class CarSerializer(serializers.Serializer):
    """
    Serializer for car data from Cassandra models.
    """
    vin = serializers.CharField(max_length=17, required=True)
    make = serializers.CharField(max_length=100, required=True)
    model = serializers.CharField(max_length=100, required=True)
    year = serializers.IntegerField(required=True)
    price = serializers.DecimalField(max_digits=10, decimal_places=2, required=True)
    mileage = serializers.IntegerField(default=0)
    color = serializers.CharField(max_length=50, required=False, allow_blank=True)
    transmission = serializers.CharField(max_length=50, required=False, allow_blank=True)
    fuel_type = serializers.CharField(max_length=50, required=False, allow_blank=True)
    description = serializers.CharField(required=False, allow_blank=True)
    image_url = serializers.URLField(required=False, allow_blank=True)
    created_at = serializers.DateTimeField(read_only=True)
    updated_at = serializers.DateTimeField(read_only=True)
    
    def validate_year(self, value):
        """Validate car year is reasonable."""
        if value < 1900 or value > 2030:
            raise serializers.ValidationError("Year must be between 1900 and 2030")
        return value
    
    def validate_price(self, value):
        """Validate price is positive."""
        if value <= 0:
            raise serializers.ValidationError("Price must be greater than 0")
        return value
    
    def validate_mileage(self, value):
        """Validate mileage is non-negative."""
        if value < 0:
            raise serializers.ValidationError("Mileage cannot be negative")
        return value


class CarCreateSerializer(CarSerializer):
    """
    Serializer for creating new cars with validation.
    """
    pass
