# CoffeeMaker Python - Quick Start Guide

## 🚀 Super Quick Start (2 minutes)

### 1. Extract the files
```bash
# You should have these files:
python_coffeemaker_standalone/
├── coffee_maker.py
├── recipe.py
├── recipe_book.py
├── inventory.py
├── exceptions.py
├── run_tests.py          # ← Simple test runner (no installation needed!)
├── test_coffee_maker.py  # ← Full pytest suite (requires pytest)
├── README.md
├── SETUP.md
└── requirements.txt
```

### 2. Run the tests
```bash
cd python_coffeemaker_standalone
python3 run_tests.py
```

That's it! No installation required!

## 📊 What You'll See

### Buggy Version (Expected Output)
```
CoffeeMaker Test Suite

======================================================================
RECIPE MANAGEMENT TESTS
======================================================================
✓ test_add_recipe
✓ test_add_multiple_recipes
✓ test_add_duplicate_recipe
✓ test_delete_recipe

======================================================================
INVENTORY MANAGEMENT TESTS
======================================================================
✓ test_check_inventory
✗ test_add_inventory_valid
  Units of sugar must be a positive integer
✗ test_add_inventory_negative_sugar
  Expected InventoryException to be raised

======================================================================
PURCHASE BEVERAGE TESTS
======================================================================
✓ test_make_coffee_exact_payment
✓ test_make_coffee_overpayment
✓ test_make_coffee_insufficient_payment
    ⚠️  BUG DETECTED: Coffee increased instead of decreased!
✗ test_inventory_depletion
  Coffee should decrease, not increase (bug: += instead of -=)

======================================================================
Tests run: 11
Passed: 8
Failed: 3
======================================================================
```

**This is EXPECTED!** The buggy version has intentional errors for you to find and fix.

### Golden Version (All Pass)
```
======================================================================
Tests run: 11
Passed: 11
Failed: 0
======================================================================
```

## 🐛 Your Mission

1. **Run the tests** - See which ones fail
2. **Read the error messages** - They tell you what's wrong
3. **Find the bugs** - Look in the files indicated
4. **Fix the bugs** - Edit the code
5. **Re-run tests** - Keep going until all pass!

## 🔍 The Bugs (Spoiler Alert!)

There are **4 bugs** to find:

### Bug #1: Sugar Validation ⭐ Easy
- **File**: `inventory.py`
- **Hint**: Look at line ~157 in `add_sugar()` method
- **Clue**: The test says "Units of sugar must be a positive integer"
- **What's wrong?**: The comparison operator is backwards

### Bug #2: Coffee Depletion ⭐⭐ Medium
- **File**: `inventory.py`
- **Hint**: Look at line ~233 in `use_ingredients()` method
- **Clue**: The test says "Coffee increased instead of decreased"
- **What's wrong?**: Using `+=` instead of `-=`

### Bug #3: Recipe Deletion ⭐⭐ Medium
- **File**: `recipe_book.py`
- **Hint**: Look at line ~73 in `delete_recipe()` method
- **Clue**: Deleted recipes should make the slot truly empty
- **What's wrong?**: Creates `Recipe()` object instead of setting to `None`

### Bug #4: Recipe Editing ⭐⭐⭐ Hard
- **File**: `recipe_book.py`
- **Hint**: Look at line ~90 in `edit_recipe()` method
- **Clue**: The new recipe's name gets cleared
- **What's wrong?**: Shouldn't modify the new recipe at all

## 🎯 Test Descriptions

### Recipe Management Tests
- `test_add_recipe` - Can you add a recipe?
- `test_add_multiple_recipes` - Can you add several recipes?
- `test_add_duplicate_recipe` - Does it prevent duplicate names?
- `test_delete_recipe` - Can you delete a recipe?

### Inventory Management Tests
- `test_check_inventory` - Can you view the inventory?
- `test_add_inventory_valid` - Can you add positive amounts?
- `test_add_inventory_negative_sugar` - Does it reject negative amounts?

### Purchase Beverage Tests
- `test_make_coffee_exact_payment` - Paying exactly the right amount
- `test_make_coffee_overpayment` - Paying more and getting change
- `test_make_coffee_insufficient_payment` - Paying too little
- `test_inventory_depletion` - Does inventory decrease after purchase?

## 💻 Two Ways to Test

### Method 1: Simple Runner (Recommended for Beginners)
```bash
python3 run_tests.py
```
- ✅ No installation needed
- ✅ Clear output
- ✅ Shows bugs immediately
- ✅ 11 key tests

### Method 2: pytest (Advanced - Full Suite)
```bash
pip install pytest
pytest test_coffee_maker.py -v
```
- ✅ 46 comprehensive tests
- ✅ Better for detailed testing
- ✅ Industry standard tool
- ❌ Requires installation

## 🛠️ Fixing the Bugs

### Step-by-Step Process

1. **Run the tests first**
   ```bash
   python3 run_tests.py
   ```

2. **Pick ONE failing test**
   Start with: `test_add_inventory_valid`

3. **Read the error message**
   ```
   Units of sugar must be a positive integer
   ```

4. **Open the relevant file**
   ```bash
   # Use any text editor
   nano inventory.py
   # Or: vim inventory.py
   # Or: code inventory.py  (VS Code)
   ```

5. **Find the bug**
   Look around line 157 in the `add_sugar()` method
   ```python
   # BUGGY CODE:
   if amt_sugar <= 0:  # ← This is wrong!
       Inventory._sugar += amt_sugar
   ```

6. **Fix it**
   ```python
   # FIXED CODE:
   if amt_sugar >= 0:  # ← Changed <= to >=
       Inventory._sugar += amt_sugar
   ```

7. **Save and re-run tests**
   ```bash
   python3 run_tests.py
   ```

8. **Repeat until all pass!**

## 📚 More Help

### Understanding the Error Messages

**"Units of sugar must be a positive integer"**
→ The validation logic is wrong

**"Coffee increased instead of decreased"**
→ Wrong operator (using + instead of -)

**"Expected InventoryException to be raised"**
→ The validation isn't working correctly

### Common Questions

**Q: Can I look at the golden version?**
A: Try to fix bugs yourself first! But yes, you can compare with `python_coffeemaker_golden/` if stuck.

**Q: What if I break something?**
A: Just re-extract the original files and start over!

**Q: How do I know which bug to fix first?**
A: Start with the first failing test - they're in order of difficulty.

**Q: Can I change the tests?**
A: No! The tests define correct behavior. Fix the code, not the tests.

## 🎓 Learning Objectives

By completing this assignment, you'll learn:
- ✅ How to read and understand test failures
- ✅ How to debug code systematically
- ✅ How to use tests to guide development
- ✅ Common programming errors (operator mistakes, logic errors)
- ✅ The value of automated testing

## 🏆 Success!

When you see this, you've won:
```
======================================================================
Tests run: 11
Passed: 11
Failed: 0
======================================================================
```

Congratulations! You've successfully debugged the CoffeeMaker! 🎉

## 🔗 Next Steps

1. Compare your fixes with `python_coffeemaker_golden/`
2. Try running the full pytest suite (46 tests)
3. Add your own tests for edge cases
4. Modify the CoffeeMaker to add new features

## 📝 Need More Help?

- Read `README.md` for detailed documentation
- Check `SETUP.md` for installation help
- Review `INSTRUCTOR_GUIDE.md` (if available)
- Ask your instructor or TA

Good luck debugging! 🐛🔨
