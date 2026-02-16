# Cassandra Data Model for Car E-Commerce

## Query-Driven Design Philosophy

Cassandra requires denormalization to avoid JOINs. We create multiple tables optimized for specific query patterns.

## Keyspace Creation

```cql
CREATE KEYSPACE IF NOT EXISTS car_ecommerce
WITH replication = {
    'class': 'NetworkTopologyStrategy',
    'datacenter1': 3
}
AND durable_writes = true;
```

## Table 1: cars_by_id (Primary Lookup)

**Query Pattern**: Fetch car by VIN (unique identifier)

```cql
CREATE TABLE car_ecommerce.cars_by_id (
    vin TEXT,                    -- Vehicle Identification Number (Partition Key)
    make TEXT,
    model TEXT,
    year INT,
    price DECIMAL,
    mileage INT,
    color TEXT,
    transmission TEXT,
    fuel_type TEXT,
    description TEXT,
    image_url TEXT,
    created_at TIMESTAMP,
    updated_at TIMESTAMP,
    PRIMARY KEY (vin)
);
```

**Partition Key**: `vin` - Ensures even distribution and fast single-car lookups

## Table 2: cars_by_make (Filter by Manufacturer)

**Query Pattern**: List all cars by a specific make, ordered by model and year

```cql
CREATE TABLE car_ecommerce.cars_by_make (
    make TEXT,                   -- Partition Key
    model TEXT,                  -- Clustering Column 1
    year INT,                    -- Clustering Column 2
    vin TEXT,                    -- Clustering Column 3
    price DECIMAL,
    mileage INT,
    color TEXT,
    transmission TEXT,
    fuel_type TEXT,
    description TEXT,
    image_url TEXT,
    created_at TIMESTAMP,
    updated_at TIMESTAMP,
    PRIMARY KEY ((make), model, year, vin)
) WITH CLUSTERING ORDER BY (model ASC, year DESC, vin ASC);
```

**Partition Key**: `make` - Groups all cars by manufacturer
**Clustering Columns**: `model, year, vin` - Enables sorting and filtering within partition

## Table 3: cars_by_price_range (Price-Based Queries)

**Query Pattern**: Find cars within price buckets

```cql
CREATE TABLE car_ecommerce.cars_by_price_range (
    price_bucket TEXT,           -- Partition Key (e.g., "0-20000", "20000-40000")
    price DECIMAL,               -- Clustering Column 1
    vin TEXT,                    -- Clustering Column 2
    make TEXT,
    model TEXT,
    year INT,
    mileage INT,
    color TEXT,
    transmission TEXT,
    fuel_type TEXT,
    description TEXT,
    image_url TEXT,
    created_at TIMESTAMP,
    updated_at TIMESTAMP,
    PRIMARY KEY ((price_bucket), price, vin)
) WITH CLUSTERING ORDER BY (price ASC, vin ASC);
```

**Partition Key**: `price_bucket` - Pre-computed price ranges
**Clustering Columns**: `price, vin` - Enables price sorting within bucket

## Table 4: users (Authentication)

```cql
CREATE TABLE car_ecommerce.users (
    user_id UUID,                -- Partition Key
    email TEXT,
    username TEXT,
    password_hash TEXT,
    first_name TEXT,
    last_name TEXT,
    created_at TIMESTAMP,
    updated_at TIMESTAMP,
    PRIMARY KEY (user_id)
);

CREATE INDEX ON car_ecommerce.users (email);
```

## Table 5: users_by_email (Login Lookup)

```cql
CREATE TABLE car_ecommerce.users_by_email (
    email TEXT,                  -- Partition Key
    user_id UUID,
    username TEXT,
    password_hash TEXT,
    first_name TEXT,
    last_name TEXT,
    created_at TIMESTAMP,
    updated_at TIMESTAMP,
    PRIMARY KEY (email)
);
```

## Write Strategy

When inserting/updating a car, write to ALL relevant tables:
1. `cars_by_id` - Always
2. `cars_by_make` - Always
3. `cars_by_price_range` - Calculate bucket and insert

This ensures data consistency across denormalized tables.

## Price Bucket Calculation

```python
def get_price_bucket(price):
    if price < 20000:
        return "0-20000"
    elif price < 40000:
        return "20000-40000"
    elif price < 60000:
        return "40000-60000"
    elif price < 80000:
        return "60000-80000"
    else:
        return "80000-plus"
```
