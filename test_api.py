"""
Simple script to test Django JWT Authentication API
Run this script to test all endpoints
"""

import requests
import json

BASE_URL = "http://127.0.0.1:8000/api"

print("=" * 60)
print("Django JWT Authentication API Test")
print("=" * 60)

# Test 1: User Registration
print("\n1. Testing User Registration...")
print("-" * 60)

register_data = {
    "username": "testuser",
    "email": "test@example.com",
    "password": "SecurePass123!",
    "password2": "SecurePass123!"
}

try:
    response = requests.post(f"{BASE_URL}/register/", json=register_data)
    print(f"Status Code: {response.status_code}")
    print(f"Response: {json.dumps(response.json(), indent=2)}")
    
    if response.status_code == 201:
        print("✅ Registration Successful!")
    elif response.status_code == 400:
        print("⚠️  User might already exist. Continuing with login...")
    else:
        print("❌ Registration Failed")
except Exception as e:
    print(f"❌ Error: {e}")

# Test 2: User Login
print("\n2. Testing User Login...")
print("-" * 60)

login_data = {
    "username": "testuser",
    "password": "SecurePass123!"
}

try:
    response = requests.post(f"{BASE_URL}/login/", json=login_data)
    print(f"Status Code: {response.status_code}")
    response_data = response.json()
    print(f"Response: {json.dumps(response_data, indent=2)}")
    
    if response.status_code == 200:
        print("✅ Login Successful!")
        access_token = response_data.get('access')
        refresh_token = response_data.get('refresh')
        print(f"\nAccess Token: {access_token[:50]}...")
        print(f"Refresh Token: {refresh_token[:50]}...")
    else:
        print("❌ Login Failed")
        exit()
except Exception as e:
    print(f"❌ Error: {e}")
    exit()

# Test 3: Access Protected Endpoint (Profile)
print("\n3. Testing Protected Endpoint - User Profile...")
print("-" * 60)

headers = {
    "Authorization": f"Bearer {access_token}"
}

try:
    response = requests.get(f"{BASE_URL}/profile/", headers=headers)
    print(f"Status Code: {response.status_code}")
    print(f"Response: {json.dumps(response.json(), indent=2)}")
    
    if response.status_code == 200:
        print("✅ Profile Access Successful (with token)!")
    else:
        print("❌ Profile Access Failed")
except Exception as e:
    print(f"❌ Error: {e}")

# Test 4: Access Protected Endpoint Without Token
print("\n4. Testing Protected Endpoint WITHOUT Token...")
print("-" * 60)

try:
    response = requests.get(f"{BASE_URL}/profile/")
    print(f"Status Code: {response.status_code}")
    print(f"Response: {json.dumps(response.json(), indent=2)}")
    
    if response.status_code == 401:
        print("✅ Correctly returned 401 Unauthorized!")
    else:
        print("❌ Should have returned 401")
except Exception as e:
    print(f"❌ Error: {e}")

# Test 5: Access Dashboard
print("\n5. Testing Dashboard Endpoint...")
print("-" * 60)

try:
    response = requests.get(f"{BASE_URL}/dashboard/", headers=headers)
    print(f"Status Code: {response.status_code}")
    print(f"Response: {json.dumps(response.json(), indent=2)}")
    
    if response.status_code == 200:
        print("✅ Dashboard Access Successful!")
    else:
        print("❌ Dashboard Access Failed")
except Exception as e:
    print(f"❌ Error: {e}")

# Test 6: Token Refresh
print("\n6. Testing Token Refresh...")
print("-" * 60)

refresh_data = {
    "refresh": refresh_token
}

try:
    response = requests.post(f"{BASE_URL}/token/refresh/", json=refresh_data)
    print(f"Status Code: {response.status_code}")
    response_data = response.json()
    print(f"Response: {json.dumps(response_data, indent=2)}")
    
    if response.status_code == 200:
        print("✅ Token Refresh Successful!")
        new_access_token = response_data.get('access')
        print(f"\nNew Access Token: {new_access_token[:50]}...")
    else:
        print("❌ Token Refresh Failed")
except Exception as e:
    print(f"❌ Error: {e}")

print("\n" + "=" * 60)
print("All Tests Completed!")
print("=" * 60)
