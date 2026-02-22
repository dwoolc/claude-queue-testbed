from calculator import add, subtract, multiply, divide, average

def test_add():
    assert add(2, 3) == 5

def test_subtract():
    assert subtract(5, 3) == 2

def test_divide():
    assert divide(10, 2) == 5.0

def test_divide_by_zero():
    # This test will fail — divide(1, 0) raises ZeroDivisionError
    result = divide(1, 0)
    assert result is None  # expected: handle gracefully

def test_average_empty():
    # This test will fail — average([]) raises ZeroDivisionError
    result = average([])
    assert result == 0  # expected: return 0 for empty list
