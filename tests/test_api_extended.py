import requests

def test_get_users_list():
    response = requests.get("https://reqres.in/api/users?page=2")
    assert response.status_code == 200
    assert len(response.json()["data"]) > 0

def test_create_user():
    payload = {"name": "Sushant", "job": "QA"}
    response = requests.post("https://reqres.in/api/users", json=payload)

    assert response.status_code == 201
    assert response.json()["name"] == "Sushant"

def test_user_not_found():
    response = requests.get("https://reqres.in/api/users/23")
    assert response.status_code == 404
