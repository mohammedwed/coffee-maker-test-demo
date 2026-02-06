# CoffeeMaker System - Python Implementation

## Overview
This is a Python implementation of the CoffeeMaker system, originally designed by Sarah Heckman, Laurie Williams, and Dright Ho at NC State University for software engineering education. This version includes both a **buggy** implementation (for testing practice) and a **golden** implementation (correct version).

## Project Structure

```
python_coffeemaker/          # Buggy version (contains intentional bugs)
├── coffee_maker.py          # Main CoffeeMaker class
├── recipe.py                # Recipe class
├── recipe_book.py           # RecipeBook class (BUG: wrong delete/edit behavior)
├── inventory.py             # Inventory class (BUG: sugar and coffee bugs)
├── exceptions.py            # Custom exceptions
├── test_coffee_maker.py     # Comprehensive test suite (43 tests)
└── requirements.txt         # Python dependencies

python_coffeemaker_golden/   # Golden version (all bugs fixed)
├── coffee_maker.py          # Main CoffeeMaker class
├── recipe.py                # Recipe class  
├── recipe_book.py           # RecipeBook class (FIXED)
├── inventory.py             # Inventory class (FIXED)
└── exceptions.py            # Custom exceptions
```

## Intentional Bugs in Buggy Version

The buggy version contains the following intentional errors:

### 1. Inventory Bug - Sugar Addition (inventory.py, line ~157)
```python
# BUGGY:
if amt_sugar <= 0:  # Wrong operator
    Inventory._sugar += amt_sugar

# SHOULD BE:
if amt_sugar >= 0:  # Correct operator
    Inventory._sugar += amt_sugar
```

### 2. Inventory Bug - Coffee Usage (inventory.py, line ~233)
```python
# BUGGY:
Inventory._coffee += recipe.get_amt_coffee()  # Adding instead of subtracting

# SHOULD BE:
Inventory._coffee -= recipe.get_amt_coffee()  # Subtract to use ingredients
```

### 3. RecipeBook Bug - Delete Recipe (recipe_book.py, line ~73)
```python
# BUGGY:
self._recipe_array[recipe_to_delete] = Recipe()  # Creates empty Recipe object

# SHOULD BE:
self._recipe_array[recipe_to_delete] = None  # Truly clear the slot
```

### 4. RecipeBook Bug - Edit Recipe (recipe_book.py, line ~90)
```python
# BUGGY:
new_recipe.set_name("")  # Clears the name of new recipe

# SHOULD BE:
# Don't modify the new recipe - just use it as-is
```

## Installation

### Prerequisites
- Python 3.7 or higher
- pip (Python package manager)

### Setup
```bash
# Clone or download the project
cd python_coffeemaker

# Install dependencies
pip install -r requirements.txt

# Or install pytest directly
pip install pytest pytest-cov
```

## Running the Tests

### Option 1: Using Simple Test Runner (No Installation Required!)
The easiest way to run tests without installing pytest:

```bash
cd python_coffeemaker_standalone
python3 run_tests.py
```

This will run 11 key tests and show which ones pass/fail. Perfect for quick testing!

### Option 2: Using pytest (Full Test Suite - 46 Tests)
For the complete test suite:

```bash
# From the python_coffeemaker directory
pytest test_coffee_maker.py -v

# With coverage report
pytest test_coffee_maker.py --cov=. --cov-report=html

# Run specific test
pytest test_coffee_maker.py::TestCoffeeMaker::test_add_recipe -v
```

### Expected Results

#### Testing Buggy Version
When running tests against the buggy version:
```bash
cd python_coffeemaker
pytest test_coffee_maker.py -v
```

**Expected**: Several tests will **FAIL**, revealing the bugs:
- `test_add_inventory_negative_sugar` - Will FAIL (bug in sugar validation)
- `test_inventory_depletion_after_purchase` - Will FAIL (coffee += instead of -=)
- `test_recipe_slot_reuse` - Will FAIL (delete creates Recipe() not None)
- Additional failures related to inventory management

#### Testing Golden Version
When running tests against the golden version:
```bash
cd python_coffeemaker_golden
# Copy test file from buggy version
cp ../python_coffeemaker/test_coffee_maker.py .
pytest test_coffee_maker.py -v
```

**Expected**: All tests should **PASS** ✓

## Test Suite Details

### Test Categories (43 total tests)

#### Recipe Management (13 tests)
- `test_add_recipe` - Basic recipe addition
- `test_add_multiple_recipes` - Add multiple recipes
- `test_add_recipe_when_full` - Capacity limit (4 recipes)
- `test_add_duplicate_recipe` - Duplicate name detection
- `test_delete_recipe` - Normal deletion
- `test_delete_nonexistent_recipe` - Delete empty slot
- `test_delete_recipe_invalid_index_*` - Invalid indices (2 tests)
- `test_edit_recipe` - Normal editing
- `test_edit_nonexistent_recipe` - Edit empty slot
- `test_edit_recipe_invalid_index` - Invalid index
- `test_recipe_slot_reuse` - Complex interaction
- `test_recipe_name_case_sensitivity` - Case handling

#### Inventory Management (12 tests)
- `test_check_inventory_initial` - Initial state
- `test_add_inventory_valid` - Add positive amounts
- `test_add_inventory_zero` - Add zero
- `test_add_inventory_negative_*` - Negative validation (4 tests)
- `test_add_inventory_non_numeric_*` - Non-numeric validation (4 tests)

#### Purchase Beverage (16 tests)
- `test_make_coffee_exact_payment` - Exact price
- `test_make_coffee_with_overpayment` - Overpayment
- `test_make_coffee_insufficient_payment` - Underpayment
- `test_make_coffee_zero_payment` - Zero payment
- `test_make_coffee_empty_slot` - Empty recipe slot
- `test_make_coffee_invalid_index_*` - Invalid indices (2 tests)
- `test_make_coffee_insufficient_*_inventory` - Insufficient ingredients (4 tests)
- `test_inventory_depletion_after_purchase` - Inventory tracking
- `test_multiple_purchases` - Multiple operations
- `test_purchase_until_inventory_depleted` - Depletion scenario

#### Integration & Recipe Class (4 tests)
- `test_complete_workflow` - End-to-end scenario
- Recipe class tests (4 tests)

## Usage Examples

### Creating a Recipe
```python
from recipe import Recipe

# Create a coffee recipe
recipe = Recipe()
recipe.set_name("Espresso")
recipe.set_price("50")
recipe.set_amt_coffee("10")
recipe.set_amt_milk("0")
recipe.set_amt_sugar("1")
recipe.set_amt_chocolate("0")
```

### Making Coffee
```python
from coffee_maker import CoffeeMaker

# Initialize coffee maker
cm = CoffeeMaker()

# Add a recipe
cm.add_recipe(recipe)

# Make coffee with payment
change = cm.make_coffee(0, 75)  # Recipe index 0, paid $75
print(f"Your change: ${change}")  # Should print: Your change: $25
```

### Managing Inventory
```python
# Check current inventory
print(cm.check_inventory())

# Add more inventory
try:
    cm.add_inventory("10", "5", "8", "3")  # coffee, milk, sugar, chocolate
except InventoryException as e:
    print(f"Error: {e}")
```

## Running Individual Tests

### Test a Specific Feature
```bash
# Test only recipe management
pytest test_coffee_maker.py::TestCoffeeMaker -k "recipe" -v

# Test only inventory
pytest test_coffee_maker.py::TestCoffeeMaker -k "inventory" -v

# Test only purchases
pytest test_coffee_maker.py::TestCoffeeMaker -k "make_coffee" -v
```

### Run with Verbose Output
```bash
pytest test_coffee_maker.py -v -s
```

### Generate Coverage Report
```bash
pytest test_coffee_maker.py --cov=. --cov-report=html
# Open htmlcov/index.html in browser
```

## Debugging Failed Tests

When a test fails:

1. **Read the assertion message**
   ```python
   assert change == 25, "Should return correct change"
   # The message tells you what should happen
   ```

2. **Check the traceback**
   ```
   E       assert 50 == 25
   E        +  where 50 = change
   ```

3. **Look at the test setup**
   ```python
   recipe.set_price("50")  # Recipe costs $50
   change = cm.make_coffee(0, 75)  # Paid $75
   assert change == 25  # Should get $25 change
   ```

4. **Examine the source code**
   Find the bug in the implementation!

## Common Issues & Solutions

### Import Errors
```bash
# If you get "ModuleNotFoundError"
# Make sure you're in the correct directory
cd python_coffeemaker
pytest test_coffee_maker.py
```

### State Pollution Between Tests
The test suite resets class variables in the `setup` fixture:
```python
@pytest.fixture(autouse=True)
def setup(self):
    # Reset inventory class variables
    Inventory._coffee = 0
    Inventory._milk = 0
    # ...
```

### Running Tests from Different Directory
```bash
# Use PYTHONPATH
PYTHONPATH=/path/to/python_coffeemaker pytest test_coffee_maker.py
```

## Learning Objectives

This project helps you practice:

1. **Unit Testing**: Writing comprehensive test suites
2. **Bug Detection**: Finding errors through systematic testing
3. **Test-Driven Development**: Tests define expected behavior
4. **Error Handling**: Testing exception scenarios
5. **State Management**: Testing stateful systems
6. **Boundary Testing**: Edge cases and limits

## Comparison with Java Version

### Similarities
- Same class structure (CoffeeMaker, Recipe, RecipeBook, Inventory)
- Same business logic and requirements
- Same intentional bugs for learning
- Same test coverage (43 tests)

### Differences
- Python uses properties and methods instead of getters/setters
- Exception handling uses Python's exception model
- No explicit synchronization (Python GIL handles thread safety differently)
- Class variables used instead of Java's static fields
- Pytest instead of JUnit

## Additional Resources

- Original CoffeeMaker: https://github.com/SE-Teaching/CoffeeMaker
- Pytest documentation: https://docs.pytest.org/
- NC State CSC 326 course materials

## License
Based on the CoffeeMaker example from NC State University CSC 326.
Original Copyright © 2003-2009 Sarah Heckman, Laurie Williams, Dright Ho
Python implementation © 2026

## Version History
- v1.0 (2026-02-06): Initial Python implementation
  - Complete buggy and golden versions
  - 43 comprehensive tests
  - Full documentation

## Assignment Instructions

### For Students

1. **Study the requirements** (in the Java documentation PDFs)
2. **Run the tests** on the buggy version
3. **Identify which tests fail**
4. **Find and fix the bugs** in the code
5. **Re-run tests** to verify fixes
6. **Compare with golden version**

### For Instructors

Use this project to teach:
- Unit testing with pytest
- Bug detection through testing
- Software quality assurance
- Test coverage analysis
- Regression testing

## Quick Start Guide

```bash
# 1. Install dependencies
pip install pytest

# 2. Navigate to buggy version
cd python_coffeemaker

# 3. Run tests and see failures
pytest test_coffee_maker.py -v

# 4. Fix bugs in:
#    - inventory.py (lines ~157 and ~233)
#    - recipe_book.py (lines ~73 and ~90)

# 5. Re-run tests until all pass
pytest test_coffee_maker.py -v

# 6. Compare with golden version
cd ../python_coffeemaker_golden
cp ../python_coffeemaker/test_coffee_maker.py .
pytest test_coffee_maker.py -v  # Should all pass
```

## Success Criteria

✅ **Buggy Version**: Multiple tests fail (bugs detected)  
✅ **Golden Version**: All 43 tests pass  
✅ **Your Fixed Version**: All 43 tests pass after fixing bugs
