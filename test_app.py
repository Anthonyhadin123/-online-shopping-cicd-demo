from app import calculate_cart_total

def test_cart_total():
    assert calculate_cart_total([100, 200]) == 300

def test_cart_discount():
    assert calculate_cart_total([500, 500], 10) == 900
