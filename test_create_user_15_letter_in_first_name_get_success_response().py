import requests

BASE_URL = "https://cnt-3e221f64-2858-49ba-b2fd-1f3df0761237.containerhub.tripleten-services.com"

def test_create_user_15_letter_in_first_name_get_success_response():
    payload = {
        "firstName": "abcdefghijklmnñ",
        "lastName": "Test",
        "email": "test_user@example.com",
        "phone": "+521234567890"
    }

    response = requests.post(f"{BASE_URL}/users", json=payload)

    assert response.status_code == 201
    data = response.json()

    assert "id" in data
    assert data["firstName"] == payload["firstName"]