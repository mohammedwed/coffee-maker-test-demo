#!/usr/bin/env python3
"""
Simple test runner for CoffeeMaker - no pytest required.

This runs the same tests as the pytest version but uses standard Python.
"""

import sys
import traceback
from coffee_maker import CoffeeMaker
from recipe import Recipe
from inventory import Inventory
from exceptions import RecipeException, InventoryException


class TestRunner:
    """Simple test runner."""
    
    def __init__(self):
        self.passed = 0
        self.failed = 0
        self.errors = []
    
    def assert_equal(self, actual, expected, message=""):
        """Assert two values are equal."""
        if actual != expected:
            raise AssertionError(
                f"{message}\n  Expected: {expected}\n  Actual: {actual}"
            )
    
    def assert_true(self, value, message=""):
        """Assert value is True."""
        if not value:
            raise AssertionError(f"{message}\n  Expected: True\n  Actual: {value}")
    
    def assert_false(self, value, message=""):
        """Assert value is False."""
        if value:
            raise AssertionError(f"{message}\n  Expected: False\n  Actual: {value}")
    
    def assert_in(self, substring, string, message=""):
        """Assert substring is in string."""
        if substring not in string:
            raise AssertionError(
                f"{message}\n  '{substring}' not found in '{string}'"
            )
    
    def assert_raises(self, exception_type, func, *args):
        """Assert function raises exception."""
        try:
            func(*args)
            raise AssertionError(f"Expected {exception_type.__name__} to be raised")
        except exception_type:
            pass  # Expected
    
    def setup(self):
        """Set up test fixtures."""
        # Reset inventory class variables
        Inventory._coffee = 0
        Inventory._milk = 0
        Inventory._sugar = 0
        Inventory._chocolate = 0
        
        self.coffee_maker = CoffeeMaker()
        
        # Create Recipe 1: Coffee
        self.recipe1 = Recipe()
        self.recipe1.set_name("Coffee")
        self.recipe1.set_price("50")
        self.recipe1.set_amt_coffee("6")
        self.recipe1.set_amt_milk("1")
        self.recipe1.set_amt_sugar("1")
        self.recipe1.set_amt_chocolate("0")
        
        # Create Recipe 2: Mocha
        self.recipe2 = Recipe()
        self.recipe2.set_name("Mocha")
        self.recipe2.set_price("75")
        self.recipe2.set_amt_coffee("6")
        self.recipe2.set_amt_milk("1")
        self.recipe2.set_amt_sugar("1")
        self.recipe2.set_amt_chocolate("2")
    
    def run_test(self, test_name, test_func):
        """Run a single test."""
        try:
            self.setup()
            test_func()
            self.passed += 1
            print(f"✓ {test_name}")
            return True
        except Exception as e:
            self.failed += 1
            self.errors.append((test_name, str(e), traceback.format_exc()))
            print(f"✗ {test_name}")
            print(f"  {str(e)}")
            return False
    
    def print_summary(self):
        """Print test summary."""
        print("\n" + "="*70)
        print(f"Tests run: {self.passed + self.failed}")
        print(f"Passed: {self.passed}")
        print(f"Failed: {self.failed}")
        print("="*70)
        
        if self.failed > 0:
            print("\nFailed tests:")
            for name, error, tb in self.errors:
                print(f"\n{name}:")
                print(f"  {error}")


def main():
    """Run all tests."""
    runner = TestRunner()
    
    print("CoffeeMaker Test Suite\n")
    print("="*70)
    print("RECIPE MANAGEMENT TESTS")
    print("="*70)
    
    # Recipe management tests
    def test_add_recipe():
        runner.assert_true(
            runner.coffee_maker.add_recipe(runner.recipe1),
            "Should successfully add recipe"
        )
    runner.run_test("test_add_recipe", test_add_recipe)
    
    def test_add_multiple_recipes():
        runner.assert_true(runner.coffee_maker.add_recipe(runner.recipe1))
        runner.assert_true(runner.coffee_maker.add_recipe(runner.recipe2))
    runner.run_test("test_add_multiple_recipes", test_add_multiple_recipes)
    
    def test_add_duplicate_recipe():
        runner.coffee_maker.add_recipe(runner.recipe1)
        duplicate = Recipe()
        duplicate.set_name("Coffee")
        duplicate.set_price("60")
        runner.assert_false(
            runner.coffee_maker.add_recipe(duplicate),
            "Should not add duplicate"
        )
    runner.run_test("test_add_duplicate_recipe", test_add_duplicate_recipe)
    
    def test_delete_recipe():
        runner.coffee_maker.add_recipe(runner.recipe1)
        result = runner.coffee_maker.delete_recipe(0)
        runner.assert_equal(result, "Coffee", "Should return deleted recipe name")
    runner.run_test("test_delete_recipe", test_delete_recipe)
    
    print("\n" + "="*70)
    print("INVENTORY MANAGEMENT TESTS")
    print("="*70)
    
    def test_check_inventory():
        inventory = runner.coffee_maker.check_inventory()
        runner.assert_in("Coffee", inventory)
        runner.assert_in("Milk", inventory)
        runner.assert_in("Sugar", inventory)
        runner.assert_in("Chocolate", inventory)
    runner.run_test("test_check_inventory", test_check_inventory)
    
    def test_add_inventory_valid():
        runner.coffee_maker.add_inventory("5", "3", "7", "2")
        inventory = runner.coffee_maker.check_inventory()
        runner.assert_in("Coffee: 20", inventory)
        runner.assert_in("Milk: 18", inventory)
        runner.assert_in("Sugar: 22", inventory)
        runner.assert_in("Chocolate: 17", inventory)
    runner.run_test("test_add_inventory_valid", test_add_inventory_valid)
    
    def test_add_inventory_negative_sugar():
        runner.assert_raises(
            InventoryException,
            runner.coffee_maker.add_inventory,
            "5", "3", "-7", "2"
        )
    runner.run_test("test_add_inventory_negative_sugar", test_add_inventory_negative_sugar)
    
    print("\n" + "="*70)
    print("PURCHASE BEVERAGE TESTS")
    print("="*70)
    
    def test_make_coffee_exact_payment():
        runner.coffee_maker.add_recipe(runner.recipe1)
        change = runner.coffee_maker.make_coffee(0, 50)
        runner.assert_equal(change, 0, "Should return 0 change for exact payment")
    runner.run_test("test_make_coffee_exact_payment", test_make_coffee_exact_payment)
    
    def test_make_coffee_overpayment():
        runner.coffee_maker.add_recipe(runner.recipe1)
        change = runner.coffee_maker.make_coffee(0, 75)
        runner.assert_equal(change, 25, "Should return correct change")
    runner.run_test("test_make_coffee_overpayment", test_make_coffee_overpayment)
    
    def test_make_coffee_insufficient_payment():
        runner.coffee_maker.add_recipe(runner.recipe1)
        change = runner.coffee_maker.make_coffee(0, 25)
        runner.assert_equal(change, 25, "Should return full payment when insufficient")
    runner.run_test("test_make_coffee_insufficient_payment", test_make_coffee_insufficient_payment)
    
    def test_inventory_depletion():
        runner.coffee_maker.add_recipe(runner.recipe1)
        inventory_before = runner.coffee_maker.check_inventory()
        runner.coffee_maker.make_coffee(0, 50)
        inventory_after = runner.coffee_maker.check_inventory()
        
        # Check coffee decreased (should be 9, or 21 if bug)
        if "Coffee: 21" in inventory_after:
            print("    ⚠️  BUG DETECTED: Coffee increased instead of decreased!")
            raise AssertionError("Coffee should decrease, not increase (bug: += instead of -=)")
        elif "Coffee: 9" in inventory_after:
            pass  # Correct
        else:
            raise AssertionError(f"Unexpected coffee value in: {inventory_after}")
    runner.run_test("test_inventory_depletion", test_inventory_depletion)
    
    # Print summary
    runner.print_summary()
    
    # Return exit code
    return 0 if runner.failed == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
