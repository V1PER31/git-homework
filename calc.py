def add(a, b):
    """Return the sum of a and b."""
    return a + b

def div(a, b):
    """Return a divided by b."""
    if b == 0:
        raise ZeroDivisionError("b must not be 0")
    return a / b
