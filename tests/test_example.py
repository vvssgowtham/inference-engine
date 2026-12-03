def addition(a, b):
    return a + b


def multiplication(a, b, c):
    return a * b * c


def test_add():
    assert addition(2, 3) == 5


def test_multiply():
    assert multiplication(1, 2, 3) == 6
