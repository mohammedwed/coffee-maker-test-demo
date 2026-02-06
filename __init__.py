"""
CoffeeMaker System - Python Implementation

A pedagogical example for software testing and quality assurance.

Original design by Sarah Heckman, Laurie Williams, and Dright Ho
at NC State University.

Python implementation by Mo, 2026.
"""

__version__ = "1.0.0"
__author__ = "Mo (based on work by Sarah Heckman, Laurie Williams, Dright Ho)"

from coffee_maker import CoffeeMaker
from recipe import Recipe
from inventory import Inventory
from recipe_book import RecipeBook
from exceptions import RecipeException, InventoryException

__all__ = [
    'CoffeeMaker',
    'Recipe',
    'Inventory',
    'RecipeBook',
    'RecipeException',
    'InventoryException',
]
