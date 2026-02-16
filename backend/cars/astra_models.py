"""
Astra DB models using Data API (JSON collections).
This is a simpler approach than CQL for quick setup.
"""
from astrapy import DataAPIClient
import os
from datetime import datetime
from decimal import Decimal
import uuid

# Initialize Astra DB client
ASTRA_DB_TOKEN = os.getenv('ASTRA_DB_TOKEN', 'your_astra_token_here')
ASTRA_DB_ID = os.getenv('ASTRA_DB_ID', 'your_database_id')
ASTRA_DB_REGION = os.getenv('ASTRA_DB_REGION', 'us-east1')
ASTRA_DB_KEYSPACE = os.getenv('ASTRA_DB_KEYSPACE', 'default_keyspace')
ASTRA_ENABLED = os.getenv('ASTRA_ENABLED', 'false').lower() == 'true'

# Initialize variables
db = None
cars_collection = None
users_collection = None
ASTRA_CONNECTED = False

try:
    if not ASTRA_ENABLED:
        raise Exception("Astra DB disabled in configuration")
    
    # Initialize client with token
    client = DataAPIClient(ASTRA_DB_TOKEN)
    
    # Get database using the full API endpoint
    api_endpoint = f"https://{ASTRA_DB_ID}-{ASTRA_DB_REGION}.apps.astra.datastax.com"
    db = client.get_database_by_api_endpoint(api_endpoint)
    
    # Create collections if they don't exist
    try:
        cars_collection = db.create_collection("cars")
        print("✓ Created 'cars' collection")
    except Exception as e:
        if "already exists" in str(e).lower():
            cars_collection = db.get_collection("cars")
            print("✓ Using existing 'cars' collection")
        else:
            cars_collection = db.get_collection("cars")
    
    try:
        users_collection = db.create_collection("users")
        print("✓ Created 'users' collection")
    except Exception as e:
        if "already exists" in str(e).lower():
            users_collection = db.get_collection("users")
            print("✓ Using existing 'users' collection")
        else:
            users_collection = db.get_collection("users")
    
    ASTRA_CONNECTED = True
    print("✓ Connected to Astra DB successfully!")
except Exception as e:
    print(f"✗ Astra DB connection failed: {str(e)}")
    print("  Falling back to SQLite...")
    ASTRA_CONNECTED = False
    cars_collection = None
    users_collection = None


class AstraCar:
    """Car model for Astra DB using Data API."""
    
    @staticmethod
    def create(**kwargs):
        """Create a new car in Astra DB."""
        if not ASTRA_CONNECTED:
            raise Exception("Astra DB not connected")
        
        car_data = {
            "_id": kwargs.get('vin'),
            "vin": kwargs.get('vin'),
            "make": kwargs.get('make'),
            "model": kwargs.get('model'),
            "year": kwargs.get('year'),
            "price": str(kwargs.get('price')),  # Store as string for precision
            "mileage": kwargs.get('mileage', 0),
            "color": kwargs.get('color', ''),
            "transmission": kwargs.get('transmission', ''),
            "fuel_type": kwargs.get('fuel_type', ''),
            "description": kwargs.get('description', ''),
            "image_url": kwargs.get('image_url', ''),
            "created_at": datetime.utcnow().isoformat(),
            "updated_at": datetime.utcnow().isoformat()
        }
        
        result = cars_collection.insert_one(car_data)
        return car_data
    
    @staticmethod
    def find_all(filters=None):
        """Find all cars with optional filters."""
        if not ASTRA_CONNECTED:
            raise Exception("Astra DB not connected")
        
        query = filters or {}
        cursor = cars_collection.find(query, limit=100)
        return list(cursor)
    
    @staticmethod
    def find_by_vin(vin):
        """Find a car by VIN."""
        if not ASTRA_CONNECTED:
            raise Exception("Astra DB not connected")
        
        return cars_collection.find_one({"_id": vin})
    
    @staticmethod
    def update(vin, **kwargs):
        """Update a car."""
        if not ASTRA_CONNECTED:
            raise Exception("Astra DB not connected")
        
        update_data = {k: v for k, v in kwargs.items() if v is not None}
        update_data['updated_at'] = datetime.utcnow().isoformat()
        
        result = cars_collection.update_one(
            {"_id": vin},
            {"$set": update_data}
        )
        return result
    
    @staticmethod
    def delete(vin):
        """Delete a car."""
        if not ASTRA_CONNECTED:
            raise Exception("Astra DB not connected")
        
        result = cars_collection.delete_one({"_id": vin})
        return result


class AstraUser:
    """User model for Astra DB using Data API."""
    
    @staticmethod
    def create(**kwargs):
        """Create a new user in Astra DB."""
        if not ASTRA_CONNECTED:
            raise Exception("Astra DB not connected")
        
        user_id = str(uuid.uuid4())
        user_data = {
            "_id": user_id,
            "user_id": user_id,
            "email": kwargs.get('email'),
            "username": kwargs.get('username'),
            "password_hash": kwargs.get('password_hash'),
            "first_name": kwargs.get('first_name', ''),
            "last_name": kwargs.get('last_name', ''),
            "created_at": datetime.utcnow().isoformat(),
            "updated_at": datetime.utcnow().isoformat()
        }
        
        result = users_collection.insert_one(user_data)
        return user_data
    
    @staticmethod
    def find_by_email(email):
        """Find a user by email."""
        if not ASTRA_CONNECTED:
            raise Exception("Astra DB not connected")
        
        return users_collection.find_one({"email": email})
