"""
Diagnostic script to test Astra DB connection with different methods.
"""
import requests
import json

TOKEN = "your_astra_token_here"
API_ENDPOINT = "https://your-database-id-region.apps.astra.datastax.com"

print("Testing Astra DB Connection...")
print(f"Token: {TOKEN[:50]}...")
print(f"Endpoint: {API_ENDPOINT}")
print("-" * 80)

# Test 1: Check if endpoint is reachable
print("\n1. Testing endpoint reachability...")
try:
    response = requests.get(API_ENDPOINT, timeout=10)
    print(f"   Status: {response.status_code}")
    print(f"   Response: {response.text[:200]}")
except Exception as e:
    print(f"   Error: {str(e)}")

# Test 2: Try with authentication header
print("\n2. Testing with authentication header...")
headers = {
    "X-Cassandra-Token": TOKEN,
    "Content-Type": "application/json"
}
try:
    response = requests.get(f"{API_ENDPOINT}/api/rest/v2/keyspaces", headers=headers, timeout=10)
    print(f"   Status: {response.status_code}")
    print(f"   Response: {response.text[:500]}")
except Exception as e:
    print(f"   Error: {str(e)}")

# Test 3: Try Data API v1
print("\n3. Testing Data API v1...")
try:
    response = requests.get(
        f"{API_ENDPOINT}/api/json/v1",
        headers=headers,
        timeout=10
    )
    print(f"   Status: {response.status_code}")
    print(f"   Response: {response.text[:500]}")
except Exception as e:
    print(f"   Error: {str(e)}")

# Test 4: Try to list namespaces
print("\n4. Testing namespace listing...")
try:
    response = requests.get(
        f"{API_ENDPOINT}/api/json/v1",
        headers={"Token": TOKEN, "Content-Type": "application/json"},
        timeout=10
    )
    print(f"   Status: {response.status_code}")
    print(f"   Response: {response.text[:500]}")
except Exception as e:
    print(f"   Error: {str(e)}")

# Test 5: Check token format
print("\n5. Token Analysis...")
token_parts = TOKEN.split(":")
print(f"   Token parts: {len(token_parts)}")
print(f"   Format: {'Valid' if len(token_parts) == 3 else 'Invalid'}")
if len(token_parts) == 3:
    print(f"   Prefix: {token_parts[0]}")
    print(f"   Client ID: {token_parts[1]}")
    print(f"   Secret length: {len(token_parts[2])}")

print("\n" + "=" * 80)
print("RECOMMENDATIONS:")
print("1. Verify the token is active in Astra DB Console")
print("2. Check if the database is in 'Active' state")
print("3. Ensure the token has 'Database Administrator' role")
print("4. Try generating a new token from the Astra DB Console")
print("5. Verify the API endpoint URL is correct")
