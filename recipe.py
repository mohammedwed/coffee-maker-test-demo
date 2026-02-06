"""
Recipe class for the CoffeeMaker system.

Copyright (c) 2009, Sarah Heckman, Laurie Williams, Dright Ho
Python implementation by Mo, 2026
"""

from exceptions import RecipeException


class Recipe:
    """
    Represents a recipe for a beverage in the coffee maker.
    
    A recipe consists of a name, price, and the amounts of coffee, milk,
    sugar, and chocolate needed to make the beverage.
    """
    
    def __init__(self):
        """Creates a default recipe for the coffee maker."""
        self._name = ""
        self._price = 0
        self._amt_coffee = 0
        self._amt_milk = 0
        self._amt_sugar = 0
        self._amt_chocolate = 0
    
    # Chocolate methods
    def get_amt_chocolate(self):
        """Returns the amount of chocolate needed for this recipe."""
        return self._amt_chocolate
    
    def set_amt_chocolate(self, chocolate):
        """
        Sets the amount of chocolate.
        
        Args:
            chocolate: String representation of chocolate amount
            
        Raises:
            RecipeException: If chocolate is not a positive integer
        """
        try:
            amt_chocolate = int(chocolate)
        except ValueError:
            raise RecipeException("Units of chocolate must be a positive integer")
        
        if amt_chocolate >= 0:
            self._amt_chocolate = amt_chocolate
        else:
            raise RecipeException("Units of chocolate must be a positive integer")
    
    # Coffee methods
    def get_amt_coffee(self):
        """Returns the amount of coffee needed for this recipe."""
        return self._amt_coffee
    
    def set_amt_coffee(self, coffee):
        """
        Sets the amount of coffee.
        
        Args:
            coffee: String representation of coffee amount
            
        Raises:
            RecipeException: If coffee is not a positive integer
        """
        try:
            amt_coffee = int(coffee)
        except ValueError:
            raise RecipeException("Units of coffee must be a positive integer")
        
        if amt_coffee >= 0:
            self._amt_coffee = amt_coffee
        else:
            raise RecipeException("Units of coffee must be a positive integer")
    
    # Milk methods
    def get_amt_milk(self):
        """Returns the amount of milk needed for this recipe."""
        return self._amt_milk
    
    def set_amt_milk(self, milk):
        """
        Sets the amount of milk.
        
        Args:
            milk: String representation of milk amount
            
        Raises:
            RecipeException: If milk is not a positive integer
        """
        try:
            amt_milk = int(milk)
        except ValueError:
            raise RecipeException("Units of milk must be a positive integer")
        
        if amt_milk >= 0:
            self._amt_milk = amt_milk
        else:
            raise RecipeException("Units of milk must be a positive integer")
    
    # Sugar methods
    def get_amt_sugar(self):
        """Returns the amount of sugar needed for this recipe."""
        return self._amt_sugar
    
    def set_amt_sugar(self, sugar):
        """
        Sets the amount of sugar.
        
        Args:
            sugar: String representation of sugar amount
            
        Raises:
            RecipeException: If sugar is not a positive integer
        """
        try:
            amt_sugar = int(sugar)
        except ValueError:
            raise RecipeException("Units of sugar must be a positive integer")
        
        if amt_sugar >= 0:
            self._amt_sugar = amt_sugar
        else:
            raise RecipeException("Units of sugar must be a positive integer")
    
    # Name methods
    def get_name(self):
        """Returns the recipe name."""
        return self._name
    
    def set_name(self, name):
        """Sets the recipe name."""
        if name is not None:
            self._name = name
    
    # Price methods
    def get_price(self):
        """Returns the recipe price."""
        return self._price
    
    def set_price(self, price):
        """
        Sets the recipe price.
        
        Args:
            price: String representation of price
            
        Raises:
            RecipeException: If price is not a positive integer
        """
        try:
            amt_price = int(price)
        except ValueError:
            raise RecipeException("Price must be a positive integer")
        
        if amt_price >= 0:
            self._price = amt_price
        else:
            raise RecipeException("Price must be a positive integer")
    
    def __str__(self):
        """Returns the name of the recipe."""
        return self._name
    
    def __eq__(self, other):
        """
        Two recipes are equal if they have the same name.
        
        Args:
            other: Another Recipe object
            
        Returns:
            True if recipes have the same name, False otherwise
        """
        if self is other:
            return True
        if other is None:
            return False
        if not isinstance(other, Recipe):
            return False
        if self._name is None:
            if other._name is not None:
                return False
        elif self._name != other._name:
            return False
        return True
    
    def __hash__(self):
        """Returns hash code based on recipe name."""
        return hash(self._name) if self._name else 0
