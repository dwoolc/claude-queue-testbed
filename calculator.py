def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    return a / b    # bug: no zero-division guard

def average(numbers):
    return sum(numbers) / len(numbers)  # bug: crashes on empty list
