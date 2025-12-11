# tests.py
import nose.tools as nt
from app import welcome_message, add

def test_welcome_message():
    """Test that the welcome message is correct."""
    nt.assert_equal(welcome_message(), "Hello from the Final Project Application!")

def test_add_function():
    """Test the add function."""
    nt.assert_equal(add(5, 3), 8)
    nt.assert_equal(add(1, -1), 0)
    nt.assert_equal(add(0, 0), 0)