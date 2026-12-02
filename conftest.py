import pytest

@pytest.fixture
def sample_cart():
    return [
        {"name": "Ноутбук", "price": 50000, "quantity": 1},
        {"name": "Мышь", "price": 1500, "quantity": 2}
    ]