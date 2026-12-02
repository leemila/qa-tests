import pytest
import requests

@pytest.mark.parametrize("user_id, expected_name, expected_username", [
    (1, "Leanne Graham", "Bret"),
    (2, "Ervin Howell", "Antonette"),
    (3, "Clementine Bauch", "Samantha")
])
def test_get_user(user_id, expected_name, expected_username):
    response = requests.get(f"https://jsonplaceholder.typicode.com/users/{user_id}")
    
    assert response.status_code == 200, f"Ошибка! Ожидали 200, получили {response.status_code}"
    
    data = response.json()
    assert data["name"] == expected_name, f"Неверное имя для ID {user_id}. Ожидали '{expected_name}', получили '{data['name']}'"
    assert data["username"] == expected_username, f"Неверный никнейм для ID {user_id}. Ожидали '{expected_username}', получили '{data['username']}'"