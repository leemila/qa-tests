import pytest
from test_calc import calculate_total

@pytest.fixture(params=[0, 300, 500])
def delivery_cost(request):
    return request.param

def test_calculate_with_different_delivery(sample_cart, delivery_cost):
    expected = 53000 + delivery_cost
    
    actual = calculate_total(sample_cart, delivery_cost)
    
    assert actual == expected, f"Неверный результат"