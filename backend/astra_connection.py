"""
Astra DB connection using DataStax astrapy client.
"""
from astrapy import DataAPIClient
import os
from dotenv import load_dotenv

load_dotenv()

# Astra DB credentials
ASTRA_DB_TOKEN = os.getenv('ASTRA_DB_TOKEN', 'your_astra_token_here')
ASTRA_DB_API_ENDPOINT = os.getenv('ASTRA_DB_API_ENDPOINT', 'https://your-database-id-region.apps.astra.datastax.com')

# Initialize the client
client = DataAPIClient(ASTRA_DB_TOKEN)
db = client.get_database_by_api_endpoint(ASTRA_DB_API_ENDPOINT)

def get_database():
    """Get the Astra DB database instance."""
    return db

def test_connection():
    """Test the connection to Astra DB."""
    try:
        collections = db.list_collection_names()
        print(f"✓ Connected to Astra DB successfully!")
        print(f"✓ Available collections: {collections}")
        return True
    except Exception as e:
        print(f"✗ Failed to connect to Astra DB: {str(e)}")
        return False

if __name__ == '__main__':
    test_connection()
