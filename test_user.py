import pytest
import requests

@pytest.mark.parametrize("user_data", [
    {"name": "Камила", "username": "kamila_qa", "email": "kamila@test.com"},
    {"name": "Тестовый Пользователь", "username": "test_user", "email": "test@example.com"},
    {"name": "Admin", "username": "admin_root", "email": "admin@system.com"}
])
def test_create_user(user_data):
    response = requests.post("https://jsonplaceholder.typicode.com/users", json=user_data)
    
    assert response.status_code == 201, f"Ожидали 201, получили {response.status_code}"
    
    created_user = response.json()
    
    assert 'id' in created_user, f"В ответе нет поля id"
    assert isinstance(created_user['id'], int), f"ID должен быть числом"
    assert created_user['id'] > 0, f"ID должен быть положительным"
    
    assert created_user['name'] == user_data['name'], f"Ожидали '{user_data['name']}', получили '{created_user['name']}'"