# app.py

def welcome_message():
    """Returns a simple welcome message."""
    return "Hello from the Final Project Application!"

def add(a, b):
    """Returns the sum of two numbers."""
    return a + b

if __name__ == "__main__":
    print(welcome_message())
    print(f"2 + 3 = {add(2, 3)}")