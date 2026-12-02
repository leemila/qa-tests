def calculate_total(items, delivery_cost):
    subtotal = sum(item["price"] * item["quantity"] for item in items)
    return subtotal + delivery_cost

def test_total_without_delivery(sample_cart):
    actual = calculate_total(sample_cart, 0)
    assert actual == 53000, f"Ожидали 53000, получили {actual}"

def test_total_with_delivery(sample_cart):
    actual = calculate_total(sample_cart, 500)
    assert actual == 53500, f"Ожидали 53500, получили {actual}"