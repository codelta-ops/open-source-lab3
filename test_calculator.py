from calculator import add, multiply


def test_add_returns_sum_for_positive_numbers():
    assert add(2, 3) == 5


def test_add_handles_negative_numbers_and_zero():
    assert add(-1, 1) == 0
    assert add(0, 0) == 0


def test_multiply_returns_product_for_positive_numbers():
    assert multiply(3, 4) == 12


def test_multiply_handles_negative_numbers_and_zero():
    assert multiply(-2, 3) == -6
    assert multiply(5, 0) == 0
