# CoffeeMaker Python Testing Assignment - Setup Guide

## Quick Setup (5 minutes)

### Step 1: Verify Python Installation
```bash
python --version  # Should be Python 3.7+
pip --version     # Should be installed
```

If Python is not installed:
- **Windows**: Download from python.org
- **Mac**: `brew install python3`
- **Linux**: `sudo apt-get install python3 python3-pip`

### Step 2: Install pytest
```bash
pip install pytest
# Or: pip3 install pytest
```

### Step 3: Download Project Files
Place all files in the following structure:
```
your-workspace/
├── python_coffeemaker/          # Buggy version
│   ├── coffee_maker.py
│   ├── recipe.py
│   ├── recipe_book.py
│   ├── inventory.py
│   ├── exceptions.py
│   ├── test_coffee_maker.py
│   ├── requirements.txt
│   └── README.md
└── python_coffeemaker_golden/   # Golden version (reference)
    ├── coffee_maker.py
    ├── recipe.py
    ├── recipe_book.py          # Fixed version
    ├── inventory.py            # Fixed version
    └── exceptions.py
```

### Step 4: Run Tests
```bash
cd python_coffeemaker
pytest test_coffee_maker.py -v
```

You should see some tests FAIL - that's expected! Your job is to fix the bugs.

## Detailed Setup

### Option 1: Using Virtual Environment (Recommended)
```bash
# Create virtual environment
python -m venv venv

# Activate it
# On Windows:
venv\Scripts\activate
# On Mac/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Run tests
pytest test_coffee_maker.py -v
```

### Option 2: Global Installation
```bash
# Install dependencies globally
pip install pytest pytest-cov

# Run tests
cd python_coffeemaker
pytest test_coffee_maker.py -v
```

### Option 3: Using Conda
```bash
# Create conda environment
conda create -n coffeemaker python=3.9
conda activate coffeemaker

# Install pytest
conda install pytest

# Run tests
pytest test_coffee_maker.py -v
```

## Verifying Installation

### Test 1: Check pytest works
```bash
pytest --version
# Should output: pytest 7.x.x
```

### Test 2: Run a simple test
```bash
cd python_coffeemaker
pytest test_coffee_maker.py::TestCoffeeMaker::test_add_recipe -v
# Should run and show result
```

### Test 3: Check all files are present
```bash
cd python_coffeemaker
ls -la
# Should show: coffee_maker.py, recipe.py, inventory.py, etc.
```

## Common Installation Issues

### Issue: "pytest: command not found"
**Solution**: 
```bash
# Try pip3 instead of pip
pip3 install pytest

# Or add Python scripts to PATH
export PATH=$PATH:~/.local/bin
```

### Issue: "ModuleNotFoundError: No module named 'exceptions'"
**Solution**: Make sure you're in the correct directory
```bash
cd python_coffeemaker  # Must be in this directory
pytest test_coffee_maker.py
```

### Issue: "Permission denied"
**Solution**: Use --user flag
```bash
pip install --user pytest
```

### Issue: Tests show "skipped" or "xfail"
**Solution**: This is normal - some tests are expected to fail in buggy version

## IDE Setup (Optional but Recommended)

### VS Code
1. Install Python extension
2. Open folder: python_coffeemaker
3. Select Python interpreter (Ctrl+Shift+P → Python: Select Interpreter)
4. Install pytest: Terminal → pip install pytest
5. Run tests: Click "Run Test" above test functions

### PyCharm
1. Open project: python_coffeemaker
2. Configure interpreter: Settings → Project → Python Interpreter
3. Install pytest: Click "+" and search for pytest
4. Right-click test_coffee_maker.py → Run 'pytest in test_...'

### Jupyter Notebook (Not Recommended for This Assignment)
While you can use Jupyter, pytest is better run from terminal/IDE.

## Testing Your Setup

Create a file `test_setup.py` with this content:
```python
def test_pytest_works():
    assert 1 + 1 == 2
    
def test_imports():
    from coffee_maker import CoffeeMaker
    from recipe import Recipe
    cm = CoffeeMaker()
    r = Recipe()
    assert cm is not None
    assert r is not None
```

Run it:
```bash
pytest test_setup.py -v
```

If both tests pass, your setup is complete!

## Next Steps

1. ✅ Setup complete
2. Read README.md for project overview
3. Run tests on buggy version: `pytest test_coffee_maker.py -v`
4. Identify failing tests
5. Find and fix bugs
6. Re-run tests to verify fixes
7. Compare with golden version

## Getting Help

### Check pytest documentation
```bash
pytest --help
```

### Run tests with more verbosity
```bash
pytest test_coffee_maker.py -vv -s
```

### See which tests pass/fail
```bash
pytest test_coffee_maker.py --tb=short
```

### Generate coverage report
```bash
pytest test_coffee_maker.py --cov=. --cov-report=html
```

## Assignment Workflow

```
1. Setup environment ✓
   ↓
2. Run tests on buggy version
   ↓
3. Observe failures (expected)
   ↓
4. Read test code to understand expectations
   ↓
5. Find bugs in source code
   ↓
6. Fix bugs
   ↓
7. Re-run tests
   ↓
8. Repeat until all tests pass ✓
```

## Troubleshooting Checklist

- [ ] Python 3.7+ installed
- [ ] pip installed and working
- [ ] pytest installed (`pytest --version` works)
- [ ] In correct directory (`cd python_coffeemaker`)
- [ ] All files present (coffee_maker.py, recipe.py, etc.)
- [ ] Tests run (even if some fail)

If all checked and still having issues, check:
- Python PATH environment variable
- Virtual environment activated (if using one)
- Firewall not blocking pip install
- Sufficient disk space
- User permissions for installing packages

## Platform-Specific Notes

### Windows
- Use `py` instead of `python` if Python not in PATH
- Use backslashes in paths: `cd python_coffeemaker\`
- Activate venv: `venv\Scripts\activate`

### Mac
- Use `python3` instead of `python`
- Use `pip3` instead of `pip`
- May need to install Xcode Command Line Tools

### Linux
- May need `sudo` for system-wide installs
- Better to use `pip install --user pytest`
- Or use virtual environments

## Success!

When you see output like this, you're ready to start:
```
=================== test session starts ===================
platform linux -- Python 3.9.x
collected 43 items

test_coffee_maker.py::TestCoffeeMaker::test_add_recipe PASSED
test_coffee_maker.py::TestCoffeeMaker::test_add_multiple_recipes PASSED
...
test_coffee_maker.py::TestCoffeeMaker::test_add_inventory_negative_sugar FAILED
...
=============== 38 passed, 5 failed in 0.45s ===============
```

The failures are expected - now fix the bugs!
