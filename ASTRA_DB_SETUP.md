# Astra DB Connection Setup

## Current Status

✅ **Backend API is running** on http://localhost:8000
✅ **SQLite database is working** with 8 sample cars
✅ **Astra DB integration code is ready**
⚠️ **Astra DB token needs to be refreshed**

## Your Astra DB Credentials

- **Token**: `your_astra_token_here` (Get from Astra DB Console)
- **API Endpoint**: `https://your-database-id-region.apps.astra.datastax.com`
- **Keyspace**: `default_keyspace`

## Issue

The token is returning a 401 Unauthorized error. This typically means:
1. The token has expired
2. The token doesn't have the correct permissions
3. The database or keyspace doesn't exist

## How to Fix

### Option 1: Generate a New Token

1. Go to [Astra DB Console](https://astra.datastax.com)
2. Navigate to your database
3. Click on "Settings" → "Application Tokens"
4. Generate a new token with "Database Administrator" role
5. Copy the token and update `backend/.env`:

```env
ASTRA_DB_TOKEN=your-new-token-here
```

### Option 2: Verify Database and Keyspace

1. Log into [Astra DB Console](https://astra.datastax.com)
2. Verify your database exists and is active
3. Check that the keyspace `default_keyspace` exists
4. If not, create it or update the keyspace name in `.env`

### Option 3: Use CQL Console

1. In Astra DB Console, go to your database
2. Click "CQL Console"
3. Run the schema creation commands from `backend/CASSANDRA_SCHEMA.md`

## Testing the Connection

Once you have a valid token, test the connection:

```bash
cd backend
python astra_connection.py
```

If successful, populate the database:

```bash
python populate_astra.py
```

## Current Fallback Mode

The application is currently running with SQLite as the database. This works perfectly for development and testing. The code automatically detects if Astra DB is available and falls back to SQLite if not.

### Test the API

```bash
# List all cars
curl http://localhost:8000/api/cars/

# Get a specific car
curl http://localhost:8000/api/cars/1HGBH41JXMN109186/

# Filter by make
curl http://localhost:8000/api/cars/?make=Toyota

# Filter by price range
curl "http://localhost:8000/api/cars/?price_min=20000&price_max=40000"
```

## Architecture Benefits

The current implementation provides:

1. **Automatic Fallback**: If Astra DB is unavailable, uses SQLite
2. **Same API**: Frontend doesn't need to know which database is being used
3. **Easy Migration**: Once Astra DB is connected, data can be migrated
4. **Production Ready**: The Cassandra schema and denormalization strategy are documented

## Next Steps

1. **Get a valid Astra DB token** from the console
2. **Update backend/.env** with the new token
3. **Restart the Django server**:
   ```bash
   # Stop current server (Ctrl+C in the terminal)
   python manage.py runserver
   ```
4. **Run the population script**:
   ```bash
   python populate_astra.py
   ```

## Alternative: Use CQL Driver

If the Data API continues to have issues, we can switch to the native CQL driver:

1. Download the Secure Connect Bundle from Astra DB
2. Update the connection to use the bundle
3. Use CQL queries instead of the Data API

This requires the `cassandra-driver` package which had installation issues on Python 3.14. We can try:
- Using Python 3.11 or 3.12
- Installing pre-compiled wheels
- Using Docker with a compatible Python version

## Summary

Your car e-commerce platform is fully functional with:
- ✅ Django REST API running
- ✅ 8 sample cars in database
- ✅ Filtering by make and price
- ✅ Full CRUD operations
- ✅ Astra DB integration code ready
- ⚠️ Just needs a valid Astra DB token to switch from SQLite to Cassandra

The architecture follows the query-driven denormalization strategy outlined in the requirements, and the code is ready to use Cassandra once the connection is established.
