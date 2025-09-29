from http.client import responses

import allure
import pytest

from utils.api_client import ApiClient

BASE_URL = "https://petstore.swagger.io"
petId = 12345
pet_name = "Glepka"
new_pet_name = "Ilia"

@pytest.fixture
def api_client():
    return ApiClient(BASE_URL)

@allure.feature("[api test] Sozdanie petomca")
@allure.story("Pozitive test")
def test_create_pet(api_client):
    with allure.step("Telo zaprosa na sozdanie pitomca"):
     data = {
        "id": petId,
        "name": "Glepka",
        "photoUrls": ["https://example.com/photo.jpg"],
        "status": "available"
     }

    with allure.step("Otpravit POST zapros"):
     response = api_client.post("/v2/pet", data=data)

    with allure.step("Proverka otveta"):
     assert response.status_code == 200
     assert response.json() ["name"] == pet_name
    #print(data)

@allure.feature("[api test] Poluchenie petomca po id")
@allure.story("Pozitive test")
def test_get_pet(api_client):
    with allure.step("Otpravka GET zaprosa"):
     response = api_client.get(f"/v2/pet/{petId}")
    with allure.step("Proverka GET zapros"):
     assert response.status_code == 200
     assert response.json()["id"] == petId

@allure.feature("[api test] Obnovlenie petomca po id")
@allure.story("Pozitive test")
def test_put_pet(api_client):
    with allure.step("Telo zaprosa na obnovlenie pitomca"):
     data = {
        "id": petId,
        "name": new_pet_name,
        "status": "available"
     }

    with allure.step("Otpravit PUT zapros"):
     response = api_client.put("/v2/pet", data=data)
    with allure.step("Proverka PUT zapros"):
     assert response.status_code == 200
     assert response.json()["name"] == new_pet_name

@allure.feature("[api test] Udalenie petomca po id")
@allure.story("Pozitive test")
def test_delete_pet(api_client):
    with allure.step("Otpravit DEL zapros"):
     response = api_client.delete(f"/v2/pet/{petId}")
    with allure.step("Proverka DEL zapros"):
     assert response.status_code == 200

@allure.feature("[api test] Poluchenie petomca po id")
@allure.story("Negative test")
def test_get_pet_negative(api_client):
    with allure.step("Otpravit GET zapros"):
     response = api_client.get(f"/v2/pet/9999235")
    with allure.step("Proverka GET zapros"):
     assert response.status_code == 404