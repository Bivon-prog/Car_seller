# Car E-Commerce Platform - Integration Guide

## Overview

This guide provides step-by-step instructions for setting up and integrating the car e-commerce platform with Apache Cassandra (DataStax Astra DB).

## Architecture Summary

### Query-Driven Data Modeling

The platform uses three denormalized Cassandra tables to optimize different query patterns:

1. **cars_by_id** - Primary lookup by VIN (Partition Key: vin)
2. **cars_by_make** - Filter by manufacturer (Partition Key: make, Clustering: model, year, vin)
3. **cars_by_price_range** - Price-based queries (Partition Key: price_bucket, Clustering: price, vin)

### Write Strategy

When creating/updating a car, the application writes to ALL three tables to maintain consistency across denormalized data.

## Setup Instructions

### 1. Backend Setup (Django + Cassandra)

#### Local Cassandra Setup

```bash
# Install Cassandra locally (macOS)
brew install cassandra

# Start Cassandra
cassandra -f

# Verify Cassandra is running
cqlsh
```

#### DataStax Astra DB Setup (Cloud - Recommended)

1. Create a free account at [https://astra.datastax.com](https://astra.datastax.com)
2. Create a new database:
   - Database name: `car-ecommerce`
   - Keyspace name: `car_ecommerce`
   - Cloud provider: AWS/GCP/Azure (your choice)
   - Region: Select closest to your users

3. Download the Secure Connect Bundle:
   - Go to your database dashboard
   - Click "Connect"
   - Download the secure connect bundle (ZIP file)
   - Save it to a secure location

4. Generate Application Token:
   - Go to "Settings" → "Application Tokens"
   - Generate a new token with "Database Administrator" role
   - Save the Client ID and Client Secret

#### Install Python Dependencies

```bash
cd backend
python -m venv venv

# Activate virtual environment
# Windows:
venv\Scripts\activate
# macOS/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

#### Configure Environment Variables

```bash
# Copy example environment file
cp .env.example .env

# Edit .env file with your configuration
```

For **Local Cassandra**:
```env
DJANGO_SECRET_KEY=your-secret-key-here
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1
CASSANDRA_HOST=127.0.0.1
CASSANDRA_PORT=9042
CASSANDRA_KEYSPACE=car_ecommerce
```

For **DataStax Astra DB**:
```env
DJANGO_SECRET_KEY=your-secret-key-here
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1
ASTRA_DB_KEYSPACE=car_ecommerce
ASTRA_DB_SECURE_BUNDLE_PATH=/path/to/secure-connect-bundle.zip
ASTRA_DB_CLIENT_ID=your-client-id
ASTRA_DB_CLIENT_SECRET=your-client-secret
```

#### Update settings.py for Astra DB

If using DataStax Astra DB, uncomment the Astra configuration in `backend/config/settings.py`:

```python
DATABASES = {
    'default': {
        'ENGINE': 'django_cassandra_engine',
        'NAME': os.getenv('ASTRA_DB_KEYSPACE'),
        'OPTIONS': {
            'connection': {
                'cloud': {
                    'secure_connect_bundle': os.getenv('ASTRA_DB_SECURE_BUNDLE_PATH')
                },
                'auth_provider': {
                    'username': os.getenv('ASTRA_DB_CLIENT_ID'),
                    'password': os.getenv('ASTRA_DB_CLIENT_SECRET')
                }
            }
        }
    }
}
```

#### Create Cassandra Schema

```bash
# Connect to Cassandra
cqlsh  # For local
# OR use Astra DB CQL Console in web interface

# Run the schema creation commands from CASSANDRA_SCHEMA.md
# Copy and paste the CREATE TABLE statements
```

#### Sync Django Models

```bash
python manage.py sync_cassandra
```

#### Run Django Server

```bash
python manage.py runserver
```

The API will be available at `http://localhost:8000/api/`

### 2. Frontend Setup (React + Tailwind)

```bash
cd frontend

# Install dependencies
npm install

# Copy environment file
cp .env.example .env

# Edit .env if needed (default should work)
# REACT_APP_API_URL=http://localhost:8000/api

# Start development server
npm start
```

The frontend will be available at `http://localhost:3000`

## API Endpoints

### Cars

- `GET /api/cars/` - List all cars (supports filtering)
  - Query params: `make`, `price_min`, `price_max`
  - Example: `/api/cars/?make=Toyota&price_min=20000&price_max=40000`

- `GET /api/cars/{vin}/` - Get single car by VIN
  - Example: `/api/cars/1HGBH41JXMN109186/`

- `POST /api/cars/` - Create new car (requires authentication)
  - Body: Car object with all required fields

- `PUT /api/cars/{vin}/` - Update car (requires authentication)
  - Body: Partial or full car object

- `DELETE /api/cars/{vin}/` - Delete car (requires authentication)

### Authentication

- `POST /api/token/` - Obtain JWT token
  - Body: `{"email": "user@example.com", "password": "password"}`
  - Returns: `{"access": "...", "refresh": "..."}`

- `POST /api/token/refresh/` - Refresh JWT token
  - Body: `{"refresh": "..."}`
  - Returns: `{"access": "..."}`

- `POST /api/users/register/` - Register new user
  - Body: `{"email": "...", "username": "...", "password": "...", "first_name": "...", "last_name": "..."}`

## Testing the Integration

### 1. Create Sample Data

```bash
# Use Django shell
python manage.py shell
```

```python
from cars.models import CarById, CarByMake, CarByPriceRange, get_price_bucket
from datetime import datetime
from decimal import Decimal

# Create a sample car
vin = "1HGBH41JXMN109186"
make = "Toyota"
model = "Camry"
year = 2022
price = Decimal("28500.00")

# Write to all tables
CarById.create(
    vin=vin,
    make=make,
    model=model,
    year=year,
    price=price,
    mileage=15000,
    color="Silver",
    transmission="Automatic",
    fuel_type="Gasoline",
    description="Well-maintained Toyota Camry with low mileage",
    image_url="https://example.com/camry.jpg",
    created_at=datetime.utcnow(),
    updated_at=datetime.utcnow()
)

CarByMake.create(
    make=make,
    model=model,
    year=year,
    vin=vin,
    price=price,
    mileage=15000,
    color="Silver",
    transmission="Automatic",
    fuel_type="Gasoline",
    description="Well-maintained Toyota Camry with low mileage",
    image_url="https://example.com/camry.jpg",
    created_at=datetime.utcnow(),
    updated_at=datetime.utcnow()
)

price_bucket = get_price_bucket(price)
CarByPriceRange.create(
    price_bucket=price_bucket,
    price=price,
    vin=vin,
    make=make,
    model=model,
    year=year,
    mileage=15000,
    color="Silver",
    transmission="Automatic",
    fuel_type="Gasoline",
    description="Well-maintained Toyota Camry with low mileage",
    image_url="https://example.com/camry.jpg",
    created_at=datetime.utcnow(),
    updated_at=datetime.utcnow()
)
```

### 2. Test API Endpoints

```bash
# List all cars
curl http://localhost:8000/api/cars/

# Filter by make
curl http://localhost:8000/api/cars/?make=Toyota

# Filter by price range
curl http://localhost:8000/api/cars/?price_min=20000&price_max=40000

# Get single car
curl http://localhost:8000/api/cars/1HGBH41JXMN109186/
```

### 3. Test Frontend

1. Open browser to `http://localhost:3000`
2. You should see the car inventory grid
3. Click on a car to view details
4. Use filters to search by make or price
5. Click the heart icon to save cars
6. Navigate to "Saved" to view saved cars

## Performance Considerations

### Cassandra Best Practices

1. **Partition Size**: Keep partitions under 100MB
   - For `cars_by_make`, popular makes may have large partitions
   - Consider adding year to partition key if needed: `PRIMARY KEY ((make, year), model, vin)`

2. **Query Patterns**: Always include partition key in queries
   - ✅ Good: `SELECT * FROM cars_by_make WHERE make = 'Toyota'`
   - ❌ Bad: `SELECT * FROM cars_by_make WHERE model = 'Camry'` (requires ALLOW FILTERING)

3. **Write Consistency**: Use `LOCAL_QUORUM` for production
   - Configured in `settings.py`: `'consistency': 'LOCAL_QUORUM'`

4. **Read Consistency**: Use `ONE` or `LOCAL_ONE` for reads
   - Faster reads with eventual consistency

### Scaling Considerations

1. **Horizontal Scaling**: Add more Cassandra nodes as data grows
2. **Replication**: Use replication factor of 3 in production
3. **Caching**: Add Redis for frequently accessed data
4. **CDN**: Use CDN for car images

## Troubleshooting

### Connection Issues

**Problem**: Cannot connect to Cassandra
```
cassandra.cluster.NoHostAvailable: ('Unable to connect to any servers')
```

**Solution**:
- Verify Cassandra is running: `cqlsh`
- Check `CASSANDRA_HOST` and `CASSANDRA_PORT` in `.env`
- For Astra DB, verify secure bundle path and credentials

### Schema Sync Issues

**Problem**: Models not syncing
```
django_cassandra_engine.management.commands.sync_cassandra: Error syncing models
```

**Solution**:
- Manually create keyspace in CQL
- Verify keyspace name matches `CASSANDRA_KEYSPACE`
- Check Cassandra logs for errors

### CORS Issues

**Problem**: Frontend cannot access API
```
Access to XMLHttpRequest blocked by CORS policy
```

**Solution**:
- Verify `CORS_ALLOWED_ORIGINS` in `settings.py` includes `http://localhost:3000`
- Ensure `corsheaders` middleware is enabled

## Production Deployment

### Backend (Django)

1. Set `DEBUG=False` in production
2. Use strong `DJANGO_SECRET_KEY`
3. Configure proper `ALLOWED_HOSTS`
4. Use HTTPS for all connections
5. Set up proper logging
6. Use Gunicorn or uWSGI as WSGI server
7. Configure Nginx as reverse proxy

### Frontend (React)

1. Build production bundle: `npm run build`
2. Serve static files via Nginx or CDN
3. Set production API URL in environment variables
4. Enable gzip compression
5. Implement proper error boundaries

### Database (Cassandra)

1. Use DataStax Astra DB for managed service
2. Configure replication factor of 3
3. Set up monitoring and alerts
4. Implement backup strategy
5. Use connection pooling

## Security Checklist

- [ ] Change default `DJANGO_SECRET_KEY`
- [ ] Use environment variables for sensitive data
- [ ] Enable HTTPS in production
- [ ] Implement rate limiting
- [ ] Validate all user inputs
- [ ] Use parameterized queries (handled by ORM)
- [ ] Implement proper authentication and authorization
- [ ] Secure Cassandra with authentication
- [ ] Use secure connect bundle for Astra DB
- [ ] Implement CSRF protection (enabled by default)
- [ ] Set secure cookie flags in production

## Next Steps

1. Implement user authentication flow in frontend
2. Add pagination for large result sets
3. Implement advanced search (multiple filters)
4. Add car comparison feature
5. Implement admin dashboard for car management
6. Add image upload functionality
7. Implement email notifications
8. Add analytics and tracking
9. Implement caching layer (Redis)
10. Set up CI/CD pipeline
