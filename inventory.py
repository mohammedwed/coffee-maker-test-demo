"""
Inventory class for the CoffeeMaker system.

Copyright (c) 2009, Sarah Heckman, Laurie Williams, Dright Ho
Python implementation by Mo, 2026

NOTE: This is the BUGGY version that contains intentional errors for testing.
"""

from exceptions import InventoryException


class Inventory:
    """
    Manages the inventory for the coffee maker.
    
    The inventory tracks coffee, milk, sugar, and chocolate units.
    """
    
    # Class variables to simulate Java's static fields
    _coffee = 0
    _milk = 0
    _sugar = 0
    _chocolate = 0
    
    def __init__(self):
        """
        Creates a coffee maker inventory object and fills each item
        in the inventory with 15 units.
        """
        self.set_coffee(15)
        self.set_milk(15)
        self.set_sugar(15)
        self.set_chocolate(15)
    
    # Chocolate methods
    def get_chocolate(self):
        """Returns the current number of chocolate units in the inventory."""
        return Inventory._chocolate
    
    def set_chocolate(self, chocolate):
        """Sets the number of chocolate units in the inventory."""
        if chocolate >= 0:
            Inventory._chocolate = chocolate
    
    def add_chocolate(self, chocolate):
        """
        Adds chocolate units to the inventory.
        
        Args:
            chocolate: String representation of chocolate amount
            
        Raises:
            InventoryException: If chocolate is not a positive integer
        """
        try:
            amt_chocolate = int(chocolate)
        except ValueError:
            raise InventoryException("Units of chocolate must be a positive integer")
        
        if amt_chocolate >= 0:
            Inventory._chocolate += amt_chocolate
        else:
            raise InventoryException("Units of chocolate must be a positive integer")
    
    # Coffee methods
    def get_coffee(self):
        """Returns the current number of coffee units in the inventory."""
        return Inventory._coffee
    
    def set_coffee(self, coffee):
        """Sets the number of coffee units in the inventory."""
        if coffee >= 0:
            Inventory._coffee = coffee
    
    def add_coffee(self, coffee):
        """
        Adds coffee units to the inventory.
        
        Args:
            coffee: String representation of coffee amount
            
        Raises:
            InventoryException: If coffee is not a positive integer
        """
        try:
            amt_coffee = int(coffee)
        except ValueError:
            raise InventoryException("Units of coffee must be a positive integer")
        
        if amt_coffee >= 0:
            Inventory._coffee += amt_coffee
        else:
            raise InventoryException("Units of coffee must be a positive integer")
    
    # Milk methods
    def get_milk(self):
        """Returns the current number of milk units in the inventory."""
        return Inventory._milk
    
    def set_milk(self, milk):
        """Sets the number of milk units in the inventory."""
        if milk >= 0:
            Inventory._milk = milk
    
    def add_milk(self, milk):
        """
        Adds milk units to the inventory.
        
        Args:
            milk: String representation of milk amount
            
        Raises:
            InventoryException: If milk is not a positive integer
        """
        try:
            amt_milk = int(milk)
        except ValueError:
            raise InventoryException("Units of milk must be a positive integer")
        
        if amt_milk >= 0:
            Inventory._milk += amt_milk
        else:
            raise InventoryException("Units of milk must be a positive integer")
    
    # Sugar methods
    def get_sugar(self):
        """Returns the current number of sugar units in the inventory."""
        return Inventory._sugar
    
    def set_sugar(self, sugar):
        """Sets the number of sugar units in the inventory."""
        if sugar >= 0:
            Inventory._sugar = sugar
    
    def add_sugar(self, sugar):
        """
        Adds sugar units to the inventory.
        
        Args:
            sugar: String representation of sugar amount
            
        Raises:
            InventoryException: If sugar is not a positive integer
        """
        try:
            amt_sugar = int(sugar)
        except ValueError:
            raise InventoryException("Units of sugar must be a positive integer")
        
        # BUG: This condition is inverted (should be >= not <=)
        if amt_sugar <= 0:
            Inventory._sugar += amt_sugar
        else:
            raise InventoryException("Units of sugar must be a positive integer")
    
    def enough_ingredients(self, recipe):
        """
        Returns True if there are enough ingredients to make the beverage.
        
        Args:
            recipe: Recipe object
            
        Returns:
            True if enough ingredients, False otherwise
        """
        is_enough = True
        if Inventory._coffee < recipe.get_amt_coffee():
            is_enough = False
        if Inventory._milk < recipe.get_amt_milk():
            is_enough = False
        if Inventory._sugar < recipe.get_amt_sugar():
            is_enough = False
        if Inventory._chocolate < recipe.get_amt_chocolate():
            is_enough = False
        return is_enough
    
    def use_ingredients(self, recipe):
        """
        Removes the ingredients used to make the specified recipe.
        Assumes that the user has checked that there are enough ingredients.
        
        Args:
            recipe: Recipe object
            
        Returns:
            True if ingredients were used, False if not enough ingredients
        """
        if self.enough_ingredients(recipe):
            # BUG: Coffee should be -= not +=
            Inventory._coffee += recipe.get_amt_coffee()
            Inventory._milk -= recipe.get_amt_milk()
            Inventory._sugar -= recipe.get_amt_sugar()
            Inventory._chocolate -= recipe.get_amt_chocolate()
            return True
        else:
            return False
    
    def __str__(self):
        """Returns a string describing the current contents of the inventory."""
        return (f"Coffee: {self.get_coffee()}\n"
                f"Milk: {self.get_milk()}\n"
                f"Sugar: {self.get_sugar()}\n"
                f"Chocolate: {self.get_chocolate()}\n")
