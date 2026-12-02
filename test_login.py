import pytest

def validate_login(username, password):
    if not username or not password:
        return False
    if len(password) < 6:
        return False
    if "'" in username or ";" in username:
        return False
    return True

@pytest.mark.parametrize("user, pwd, expected, desc", [
    ("admin", "supersecret", True, "Валидные данные"),
    ("", "supersecret", False, "Пустой логин"),
    ("admin", "123", False, "Слишком короткий пароль"),
    ("admin' OR '1'='1", "supersecret", False, "Попытка SQL-инъекции")
])
def test_validate_login(user, pwd, expected, desc):
    actual = validate_login(user, pwd)
    
    assert actual == expected, f"Тест провален: {desc}. Ожидали {expected}, получили {actual}"