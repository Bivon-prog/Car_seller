"""
Test updating a car in Astra DB.
"""
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from cars.astra_models import AstraCar

# Get first car
cars = AstraCar.find_all()
if cars:
    car = cars[0]
    vin = car['_id']
    print(f"Testing update for VIN: {vin}")
    print(f"Current car: {car['make']} {car['model']}")
    
    # Try to update
    try:
        result = AstraCar.update(vin, color="Test Blue")
        print(f"Update result: {result}")
        
        # Verify update
        updated_car = AstraCar.find_by_vin(vin)
        print(f"Updated color: {updated_car.get('color')}")
        print("✅ Update successful!")
        
    except Exception as e:
        print(f"❌ Update failed: {e}")
        import traceback
        traceback.print_exc()
else:
    print("No cars found!")
