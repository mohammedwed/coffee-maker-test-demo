"""
RecipeBook class for the CoffeeMaker system.

Copyright (c) 2009, Sarah Heckman, Laurie Williams, Dright Ho
Python implementation by Mo, 2026

NOTE: This is the BUGGY version that contains intentional errors for testing.
"""

from recipe import Recipe


class RecipeBook:
    """
    Manages the collection of recipes in the coffee maker.
    
    The recipe book can hold a maximum of 4 recipes.
    """
    
    def __init__(self):
        """Creates a RecipeBook with empty recipe slots."""
        self.NUM_RECIPES = 4
        self._recipe_array = [None] * self.NUM_RECIPES
    
    def get_recipes(self):
        """
        Returns the recipe array.
        
        Returns:
            List of Recipe objects (may contain None values)
        """
        return self._recipe_array
    
    def add_recipe(self, recipe):
        """
        Adds a recipe to the recipe book.
        
        Args:
            recipe: Recipe object to add
            
        Returns:
            True if recipe was added, False if it already exists or no space
        """
        # Assume recipe doesn't exist until we find out otherwise
        exists = False
        
        # Check that recipe doesn't already exist in array
        for i in range(len(self._recipe_array)):
            if recipe == self._recipe_array[i]:
                exists = True
        
        # Assume recipe cannot be added until we find an empty spot
        added = False
        
        # Check for first empty spot in array
        if not exists:
            for i in range(len(self._recipe_array)):
                if self._recipe_array[i] is None:
                    self._recipe_array[i] = recipe
                    added = True
                    break
        
        return added
    
    def delete_recipe(self, recipe_to_delete):
        """
        Deletes a recipe at the specified position.
        
        Args:
            recipe_to_delete: Index of recipe to delete
            
        Returns:
            Name of deleted recipe, or None if recipe doesn't exist
        """
        try:
            if self._recipe_array[recipe_to_delete] is not None:
                recipe_name = self._recipe_array[recipe_to_delete].get_name()
                # BUG: Should set to None, not create new Recipe
                self._recipe_array[recipe_to_delete] = Recipe()
                return recipe_name
            else:
                return None
        except IndexError:
            return None
    
    def edit_recipe(self, recipe_to_edit, new_recipe):
        """
        Edits a recipe at the specified position.
        
        Args:
            recipe_to_edit: Index of recipe to edit
            new_recipe: New Recipe object
            
        Returns:
            Name of old recipe, or None if recipe doesn't exist
        """
        try:
            if self._recipe_array[recipe_to_edit] is not None:
                recipe_name = self._recipe_array[recipe_to_edit].get_name()
                # BUG: Shouldn't clear the name of the new recipe
                new_recipe.set_name("")
                self._recipe_array[recipe_to_edit] = new_recipe
                return recipe_name
            else:
                return None
        except IndexError:
            return None
