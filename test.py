import requests

BASE_URL = "http://127.0.0.1:8000"

# Update these to match your user credentials
USERNAME = "anu123"
PASSWORD = "StrongPass123"

# Set to True to use an existing token instead of logging in
USE_EXISTING_ACCESS_TOKEN = False
EXISTING_ACCESS_TOKEN = ""  

def login_and_get_token():
    """Login and return the Access Token"""
    url = f"{BASE_URL}/api/auth/login/"
    response = requests.post(url, json={
        "username": USERNAME,
        "password": PASSWORD
    })
    
    if response.status_code == 200:
        print(" Logged in successfully!")
        token = response.json()["access"]
        print(" Access Token:", token)
        return token
    else:
        print(" Login failed:", response.status_code, response.text)
        return None

def auth_header(token):
    return {"Authorization": f"Bearer {token}"}

def add_medication(token):
    url = f"{BASE_URL}/api/medications/"
    data = {
        "taken_at": "2025-11-09T10:00:00Z",
        "dose": "0.5 ml",
        "injection_site": "LEFT_ARM",
        "notes": "Some notes..."
    }
    r = requests.post(url, json=data, headers=auth_header(token))
    print(" Add Medication:", r.status_code, r.json())

def get_medications(token):
    url = f"{BASE_URL}/api/medications/"
    r = requests.get(url, headers=auth_header(token))
    print(" Medications List:", r.status_code, r.json())

def add_wellness(token):
    url = f"{BASE_URL}/api/wellness/"
    data = {
        "date": "2025-11-09",
        "symptoms": "Headache",
        "severity": 3,
        "notes": "Mild headache"
    }
    r = requests.post(url, json=data, headers=auth_header(token))
    print(" Add Wellness Log:", r.status_code, r.json())

def get_wellness(token):
    url = f"{BASE_URL}/api/wellness/"
    r = requests.get(url, headers=auth_header(token))
    print(" Wellness Logs:", r.status_code, r.json())

def get_reminders(token):
    url = f"{BASE_URL}/api/medications/reminders/"
    r = requests.get(url, headers=auth_header(token))
    print(" Reminders:", r.status_code, r.json())

def get_analytics(token):
    url = f"{BASE_URL}/api/medications/analytics/"
    r = requests.get(url, headers=auth_header(token))
    print(" Analytics:", r.status_code, r.json())

if __name__ == "__main__":
    # Use existing token or login
    if USE_EXISTING_ACCESS_TOKEN and EXISTING_ACCESS_TOKEN:
        token = EXISTING_ACCESS_TOKEN
        print("🔁 Using existing token...")
    else:
        token = login_and_get_token()

    if token:
        add_medication(token)
        get_medications(token)
        add_wellness(token)
        get_wellness(token)
        get_reminders(token)
        get_analytics(token)
