"""
CoffeeMaker class for the CoffeeMaker system.

Copyright (c) 2009, Sarah Heckman, Laurie Williams, Dright Ho
Python implementation by Mo, 2026
"""

from recipe_book import RecipeBook
from inventory import Inventory
from exceptions import InventoryException


class CoffeeMaker:
    """
    Main coffee maker class that coordinates recipes and inventory.
    """
    
    def __init__(self):
        """Constructor for the coffee maker."""
        self._recipe_book = RecipeBook()
        self._inventory = Inventory()
    
    def add_recipe(self, recipe):
        """
        Adds a recipe to the list of recipes in the CoffeeMaker.
        
        Args:
            recipe: Recipe object to add
            
        Returns:
            True if recipe was added, False otherwise
        """
        return self._recipe_book.add_recipe(recipe)
    
    def delete_recipe(self, recipe_to_delete):
        """
        Deletes a recipe from the CoffeeMaker.
        
        Args:
            recipe_to_delete: Index of recipe to delete
            
        Returns:
            Name of deleted recipe, or None if recipe cannot be deleted
        """
        return self._recipe_book.delete_recipe(recipe_to_delete)
    
    def edit_recipe(self, recipe_to_edit, new_recipe):
        """
        Edits a recipe in the CoffeeMaker.
        
        Args:
            recipe_to_edit: Index of recipe to edit
            new_recipe: New Recipe object
            
        Returns:
            Name of old recipe, or None if recipe cannot be edited
        """
        return self._recipe_book.edit_recipe(recipe_to_edit, new_recipe)
    
    def add_inventory(self, amt_coffee, amt_milk, amt_sugar, amt_chocolate):
        """
        Adds inventory to the coffee maker.
        
        Args:
            amt_coffee: String amount of coffee to add
            amt_milk: String amount of milk to add
            amt_sugar: String amount of sugar to add
            amt_chocolate: String amount of chocolate to add
            
        Raises:
            InventoryException: If any amount is invalid
        """
        self._inventory.add_coffee(amt_coffee)
        self._inventory.add_milk(amt_milk)
        self._inventory.add_sugar(amt_sugar)
        self._inventory.add_chocolate(amt_chocolate)
    
    def check_inventory(self):
        """
        Returns the inventory of the coffee maker.
        
        Returns:
            String representation of inventory
        """
        return str(self._inventory)
    
    def make_coffee(self, recipe_to_purchase, amt_paid):
        """
        Makes coffee and returns the change.
        
        Args:
            recipe_to_purchase: Index of recipe to purchase
            amt_paid: Amount of money paid
            
        Returns:
            Change to return to user, or full amount if purchase failed
        """
        change = 0
        
        try:
            recipes = self.get_recipes()
            
            if recipes[recipe_to_purchase] is None:
                change = amt_paid
            elif recipes[recipe_to_purchase].get_price() <= amt_paid:
                if self._inventory.use_ingredients(recipes[recipe_to_purchase]):
                    change = amt_paid - recipes[recipe_to_purchase].get_price()
                else:
                    change = amt_paid
            else:
                change = amt_paid
        except (IndexError, TypeError):
            change = amt_paid
        
        return change
    
    def get_recipes(self):
        """
        Returns the list of recipes in the RecipeBook.
        
        Returns:
            List of Recipe objects
        """
        return self._recipe_book.get_recipes()
