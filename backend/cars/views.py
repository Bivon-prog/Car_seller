"""
API views for car inventory management.
Supports both Astra DB and SQLite.
"""
from rest_framework import status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticatedOrReadOnly, AllowAny
from datetime import datetime
from decimal import Decimal

from .models import Car, get_price_bucket
from .serializers import CarSerializer, CarCreateSerializer

# Try to import Astra models
try:
    from .astra_models import AstraCar, ASTRA_CONNECTED
except ImportError:
    ASTRA_CONNECTED = False


@api_view(['GET', 'POST'])
@permission_classes([AllowAny])
def car_list(request):
    """
    GET: List all cars with optional filtering by make or price range.
    POST: Create a new car.
    
    Query Parameters:
        - make: Filter by manufacturer (e.g., ?make=Toyota)
        - price_min: Minimum price filter
        - price_max: Maximum price filter
    """
    if request.method == 'GET':
        try:
            if ASTRA_CONNECTED:
                # Use Astra DB
                filters = {}
                make = request.query_params.get('make', None)
                if make:
                    filters['make'] = make
                
                cars_data = AstraCar.find_all(filters)
                
                # Filter by price range in Python (since Data API has limited query capabilities)
                price_min = request.query_params.get('price_min', None)
                price_max = request.query_params.get('price_max', None)
                
                if price_min or price_max:
                    filtered_cars = []
                    for car in cars_data:
                        price = float(car.get('price', 0))
                        if price_min and price < float(price_min):
                            continue
                        if price_max and price > float(price_max):
                            continue
                        filtered_cars.append(car)
                    cars_data = filtered_cars
                
                serializer = CarSerializer(cars_data, many=True)
                return Response(serializer.data, status=status.HTTP_200_OK)
            else:
                # Use SQLite
                cars = Car.objects.all()
                
                make = request.query_params.get('make', None)
                if make:
                    cars = cars.filter(make=make)
                
                price_min = request.query_params.get('price_min', None)
                price_max = request.query_params.get('price_max', None)
                
                if price_min:
                    cars = cars.filter(price__gte=price_min)
                if price_max:
                    cars = cars.filter(price__lte=price_max)
                
                serializer = CarSerializer(cars, many=True)
                return Response(serializer.data, status=status.HTTP_200_OK)
            
        except Exception as e:
            return Response(
                {'error': f'Failed to fetch cars: {str(e)}'},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )
    
    elif request.method == 'POST':
        try:
            serializer = CarCreateSerializer(data=request.data)
            
            if not serializer.is_valid():
                return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
            
            if ASTRA_CONNECTED:
                # Create in Astra DB
                car_data = AstraCar.create(**serializer.validated_data)
                response_serializer = CarSerializer(car_data)
                return Response(response_serializer.data, status=status.HTTP_201_CREATED)
            else:
                # Create in SQLite
                car = Car.objects.create(**serializer.validated_data)
                response_serializer = CarSerializer(car)
                return Response(response_serializer.data, status=status.HTTP_201_CREATED)
            
        except Exception as e:
            return Response(
                {'error': f'Failed to create car: {str(e)}'},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )


@api_view(['GET', 'PUT', 'DELETE'])
@permission_classes([AllowAny])
def car_detail(request, vin):
    """
    GET: Retrieve a single car by VIN.
    PUT: Update a car.
    DELETE: Delete a car.
    """
    if request.method == 'GET':
        try:
            if ASTRA_CONNECTED:
                car_data = AstraCar.find_by_vin(vin)
                if not car_data:
                    return Response(
                        {'error': 'Car not found'},
                        status=status.HTTP_404_NOT_FOUND
                    )
                serializer = CarSerializer(car_data)
                return Response(serializer.data, status=status.HTTP_200_OK)
            else:
                car = Car.objects.filter(vin=vin).first()
                if not car:
                    return Response(
                        {'error': 'Car not found'},
                        status=status.HTTP_404_NOT_FOUND
                    )
                serializer = CarSerializer(car)
                return Response(serializer.data, status=status.HTTP_200_OK)
            
        except Exception as e:
            return Response(
                {'error': f'Failed to fetch car: {str(e)}'},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )
    
    elif request.method == 'PUT':
        try:
            print(f"PUT request for VIN: {vin}")
            print(f"Request data: {request.data}")
            
            if ASTRA_CONNECTED:
                car_data = AstraCar.find_by_vin(vin)
                if not car_data:
                    return Response(
                        {'error': 'Car not found'},
                        status=status.HTTP_404_NOT_FOUND
                    )
                
                print(f"Found car in Astra: {car_data.get('make')} {car_data.get('model')}")
                
                serializer = CarSerializer(data=request.data, partial=True)
                if not serializer.is_valid():
                    print(f"Validation errors: {serializer.errors}")
                    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
                
                print(f"Validated data: {serializer.validated_data}")
                
                # Convert price to string for Astra DB and remove vin from update data
                update_data = dict(serializer.validated_data)
                if 'price' in update_data:
                    update_data['price'] = str(update_data['price'])
                # Remove vin from update data since it's the identifier
                update_data.pop('vin', None)
                
                AstraCar.update(vin, **update_data)
                updated_car = AstraCar.find_by_vin(vin)
                response_serializer = CarSerializer(updated_car)
                return Response(response_serializer.data, status=status.HTTP_200_OK)
            else:
                car = Car.objects.filter(vin=vin).first()
                if not car:
                    return Response(
                        {'error': 'Car not found'},
                        status=status.HTTP_404_NOT_FOUND
                    )
                
                serializer = CarSerializer(car, data=request.data, partial=True)
                if not serializer.is_valid():
                    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
                
                serializer.save()
                return Response(serializer.data, status=status.HTTP_200_OK)
            
        except Exception as e:
            print(f"Error updating car: {str(e)}")
            import traceback
            traceback.print_exc()
            return Response(
                {'error': f'Failed to update car: {str(e)}'},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )
    
    elif request.method == 'DELETE':
        try:
            if ASTRA_CONNECTED:
                car_data = AstraCar.find_by_vin(vin)
                if not car_data:
                    return Response(
                        {'error': 'Car not found'},
                        status=status.HTTP_404_NOT_FOUND
                    )
                
                AstraCar.delete(vin)
                return Response(
                    {'message': 'Car deleted successfully'},
                    status=status.HTTP_204_NO_CONTENT
                )
            else:
                car = Car.objects.filter(vin=vin).first()
                if not car:
                    return Response(
                        {'error': 'Car not found'},
                        status=status.HTTP_404_NOT_FOUND
                    )
                
                car.delete()
                return Response(
                    {'message': 'Car deleted successfully'},
                    status=status.HTTP_204_NO_CONTENT
                )
            
        except Exception as e:
            return Response(
                {'error': f'Failed to delete car: {str(e)}'},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )
