"""
Django models for car inventory (SQLite version for demo).
For Cassandra models, see CASSANDRA_SCHEMA.md
"""
from django.db import models
from decimal import Decimal


class Car(models.Model):
    """
    Car model for SQLite database.
    In production with Cassandra, this would be split into denormalized tables.
    """
    # Primary identifier
    vin = models.CharField(max_length=17, primary_key=True, unique=True)
    
    # Car attributes
    make = models.CharField(max_length=100)
    model = models.CharField(max_length=100)
    year = models.IntegerField()
    price = models.DecimalField(max_digits=10, decimal_places=2)
    mileage = models.IntegerField(default=0)
    color = models.CharField(max_length=50, blank=True)
    transmission = models.CharField(max_length=50, blank=True)
    fuel_type = models.CharField(max_length=50, blank=True)
    description = models.TextField(blank=True)
    image_url = models.URLField(blank=True)
    
    # Timestamps
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        db_table = 'cars'
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['make']),
            models.Index(fields=['price']),
            models.Index(fields=['year']),
        ]
    
    def __str__(self):
        return f"{self.year} {self.make} {self.model} ({self.vin})"


def get_price_bucket(price):
    """
    Calculate price bucket for filtering.
    
    Args:
        price (Decimal): Car price
        
    Returns:
        str: Price bucket identifier
    """
    price_float = float(price)
    
    if price_float < 20000:
        return "0-20000"
    elif price_float < 40000:
        return "20000-40000"
    elif price_float < 60000:
        return "40000-60000"
    elif price_float < 80000:
        return "60000-80000"
    else:
        return "80000-plus"

