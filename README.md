# 🌿 Garden Guardian

**Data Engineering for Smart Agriculture**

Garden Guardian is a Python project focused on exception handling and building resilient data pipelines for smart agriculture.

Through practical exercises based on agricultural monitoring systems, the project explores how to handle invalid sensor readings, detect different types of errors, create custom exceptions, and ensure reliable program execution even when unexpected failures occur.

## 📚 Exercises

| Exercise | Name                  | Description                                                                                  |
| -------- | --------------------- | -------------------------------------------------------------------------------------------- |
| EX00     | `ft_first_exception`  | Introduction to exception handling through temperature input validation and error catching.  |
| EX01     | `ft_raise_exception`  | Raising exceptions to validate agricultural temperature readings within an acceptable range. |
| EX02     | `ft_different_errors` | Understanding and handling different built-in exception types.                               |
| EX03     | `ft_custom_errors`    | Creating custom exception classes and organizing them through inheritance.                   |
| EX04     | `ft_finally_block`    | Using `finally` to guarantee cleanup, even when an exception occurs.                         |

## 🛠️ Concepts & Technologies

- Python 3.10+
- Exception Handling (`try`, `except`, `finally`)
- Raising Exceptions (`raise`)
- Built-in Exception Types
- Custom Exceptions
- Exception Inheritance
- Input Validation
- Error Handling and Recovery
- Type Hints
- Code Quality with flake8
- Static Type Checking with mypy

## 🎯 Learning Objectives

- Understand how exceptions work in Python.
- Validate and process potentially unreliable input data.
- Identify and handle different types of runtime errors.
- Create custom exceptions for application-specific problems.
- Use inheritance to organize exception hierarchies.
- Ensure essential cleanup operations run using `finally`.
- Build programs that handle unexpected situations gracefully.

## 📁 Project Structure

```text
Python3/
├── ex0/
│   └── ft_first_exception.py
├── ex1/
│   └── ft_raise_exception.py
├── ex2/
│   └── ft_different_errors.py
├── ex3/
│   └── ft_custom_errors.py
└── ex4/
    └── ft_finally_block.py
```

## ▶️ Running the Exercises

Run an individual exercise using Python:

```bash
python3 ex0/ft_first_exception.py
```

The same approach applies to the other exercises.

## 🔍 Code Standards

The project follows the subject's requirements:

- Python 3.10 or later.
- flake8 coding standards.
- Type hints for all functions and methods.
- Type checking with mypy.
- Each exercise implemented in its own file.
- Demonstrations of both normal operations and error scenarios.

## 🌱 Project Focus

The central idea of Garden Guardian is to build reliable agricultural monitoring systems.

In real-world smart agriculture, sensor readings and external data sources can produce unexpected or invalid information. Proper exception handling helps protect data integrity and allows programs to recover gracefully from failures.

---

**Part of the 42 Common Core curriculum.**
