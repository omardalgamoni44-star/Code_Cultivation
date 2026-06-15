# Code Cultivation — Object-Oriented Garden Systems

*This activity has been created as part of the 42 curriculum by <your_login>.*

---

## What is this?

A Python OOP project where you build a digital garden management system from scratch. Starting from a simple program structure, you progressively design and improve a `Plant` class across 7 exercises, learning core object-oriented concepts along the way.

This is the second project in the garden series, building directly on the functions written in **Growing Code**.

---

## What you will learn

- How Python programs start and execute (`__main__`, shebang)
- How to model real-world objects using classes and attributes
- How to give objects behaviors through methods
- How to initialize objects cleanly with constructors
- How to protect data using encapsulation and validation
- How to reuse code through inheritance and `super()`
- How to use static methods, class methods, and nested classes

---

## Project structure

```
ex0/    ft_garden_intro.py       → program entry point, variables
ex1/    ft_garden_data.py        → Plant class, show() method
ex2/    ft_plant_growth.py       → grow() and age() methods
ex3/    ft_plant_factory.py      → __init__ constructor
ex4/    ft_garden_security.py    → encapsulation, getters/setters
ex5/    ft_plant_types.py        → Flower, Tree, Vegetable subclasses
ex6/    ft_garden_analytics.py   → static/class methods, nested class, Seed
```

---

## How to run

```bash
# Run a specific exercise
python3 ex1/ft_garden_data.py

# Check code style (required)
flake8 ex1/ft_garden_data.py

# Check type hints (required)
mypy ex1/ft_garden_data.py
```

**Requirements:** Python 3.10+, flake8, mypy

---

## Resources

- [Python Classes — Official Docs](https://docs.python.org/3/tutorial/classes.html)
- [Real Python — OOP in Python](https://realpython.com/python3-object-oriented-programming/)
- [mypy — Type Checking](https://mypy.readthedocs.io/)
- [flake8 — Style Guide](https://flake8.pycqa.org/)
