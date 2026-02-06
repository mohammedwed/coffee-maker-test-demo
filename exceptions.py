"""
Custom exceptions for the CoffeeMaker system.

Copyright (c) 2009, Sarah Heckman, Laurie Williams, Dright Ho
Python implementation by Mo, 2026
"""


class RecipeException(Exception):
    """Exception raised for errors in recipe creation or modification."""
    pass


class InventoryException(Exception):
    """Exception raised for errors in inventory management."""
    pass
