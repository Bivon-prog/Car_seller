"""
Script to populate Astra DB with sample car data.
"""
import os
import sys
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Setup path
sys.path.insert(0, os.path.dirname(__file__))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')

# Import after path setup
from decimal import Decimal

# Import Astra models - this will initialize the connection
from cars.astra_models import AstraCar, ASTRA_CONNECTED, db

# Sample car data
sample_cars = [
    {
        'vin': '1HGBH41JXMN109186',
        'make': 'Toyota',
        'model': 'Camry',
        'year': 2022,
        'price': Decimal('28500.00'),
        'mileage': 15000,
        'color': 'Silver',
        'transmission': 'Automatic',
        'fuel_type': 'Gasoline',
        'description': 'Well-maintained Toyota Camry with low mileage. Perfect for daily commuting.',
        'image_url': 'https://images.unsplash.com/photo-1621007947382-bb3c3994e3fb?w=800'
    },
    {
        'vin': '5YJSA1E14HF212345',
        'make': 'Tesla',
        'model': 'Model 3',
        'year': 2023,
        'price': Decimal('45000.00'),
        'mileage': 5000,
        'color': 'White',
        'transmission': 'Automatic',
        'fuel_type': 'Electric',
        'description': 'Nearly new Tesla Model 3 with autopilot. Excellent condition.',
        'image_url': 'https://images.unsplash.com/photo-1560958089-b8a1929cea89?w=800'
    },
    {
        'vin': '1FTFW1ET5DFC10312',
        'make': 'Ford',
        'model': 'F-150',
        'year': 2021,
        'price': Decimal('38900.00'),
        'mileage': 25000,
        'color': 'Blue',
        'transmission': 'Automatic',
        'fuel_type': 'Gasoline',
        'description': 'Powerful Ford F-150 pickup truck. Great for work and adventure.',
        'image_url': 'https://images.unsplash.com/photo-1533473359331-0135ef1b58bf?w=800'
    },
    {
        'vin': '19UUA66287A012345',
        'make': 'Honda',
        'model': 'Accord',
        'year': 2020,
        'price': Decimal('24500.00'),
        'mileage': 32000,
        'color': 'Black',
        'transmission': 'Automatic',
        'fuel_type': 'Gasoline',
        'description': 'Reliable Honda Accord with excellent fuel economy.',
        'image_url': 'https://images.unsplash.com/photo-1590362891991-f776e747a588?w=800'
    },
    {
        'vin': 'WBADT43452G123456',
        'make': 'BMW',
        'model': '3 Series',
        'year': 2022,
        'price': Decimal('42000.00'),
        'mileage': 12000,
        'color': 'Gray',
        'transmission': 'Automatic',
        'fuel_type': 'Gasoline',
        'description': 'Luxury BMW 3 Series with premium features and sporty performance.',
        'image_url': 'https://images.unsplash.com/photo-1555215695-3004980ad54e?w=800'
    },
    {
        'vin': '1G1ZD5ST8JF123456',
        'make': 'Chevrolet',
        'model': 'Malibu',
        'year': 2019,
        'price': Decimal('18900.00'),
        'mileage': 45000,
        'color': 'Red',
        'transmission': 'Automatic',
        'fuel_type': 'Gasoline',
        'description': 'Affordable Chevrolet Malibu in great condition.',
        'image_url': 'https://images.unsplash.com/photo-1552519507-da3b142c6e3d?w=800'
    },
    {
        'vin': 'JM1BL1SF5A1234567',
        'make': 'Mazda',
        'model': 'Mazda3',
        'year': 2021,
        'price': Decimal('22500.00'),
        'mileage': 18000,
        'color': 'Blue',
        'transmission': 'Manual',
        'fuel_type': 'Gasoline',
        'description': 'Fun-to-drive Mazda3 with manual transmission.',
        'image_url': 'https://images.unsplash.com/photo-1617531653332-bd46c24f2068?w=800'
    },
    {
        'vin': '5UXKR0C58L0P12345',
        'make': 'BMW',
        'model': 'X5',
        'year': 2023,
        'price': Decimal('65000.00'),
        'mileage': 8000,
        'color': 'Black',
        'transmission': 'Automatic',
        'fuel_type': 'Gasoline',
        'description': 'Luxury SUV with all the premium features you need.',
        'image_url': 'https://images.unsplash.com/photo-1606664515524-ed2f786a0bd6?w=800'
    },
]

def populate_astra():
    if not ASTRA_CONNECTED:
        print("✗ Astra DB is not connected. Please check your configuration.")
        return
    
    print("Populating Astra DB with sample car data...")
    
    for car_data in sample_cars:
        try:
            # Check if car already exists
            existing = AstraCar.find_by_vin(car_data['vin'])
            if existing:
                print(f"- Already exists: {car_data['year']} {car_data['make']} {car_data['model']}")
            else:
                AstraCar.create(**car_data)
                print(f"✓ Created: {car_data['year']} {car_data['make']} {car_data['model']}")
        except Exception as e:
            print(f"✗ Failed to create {car_data['year']} {car_data['make']} {car_data['model']}: {str(e)}")
    
    # Count total cars
    try:
        all_cars = AstraCar.find_all()
        print(f"\n✓ Total cars in Astra DB: {len(all_cars)}")
    except Exception as e:
        print(f"\n✗ Failed to count cars: {str(e)}")

if __name__ == '__main__':
    populate_astra()
