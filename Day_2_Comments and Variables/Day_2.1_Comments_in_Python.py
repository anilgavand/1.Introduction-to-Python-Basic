
# 2.1 Comments in Python

'''
1. Comments in Python

Comments are non-executable statements written in a Python program to explain the code and make it more readable and understandable.

Comments are ignored during Python code execution.

1.1 Single-Line Comments

In Python, single-line comments are created using the hash symbol (`#`).

- Used to explain a particular line of code or provide additional information.
- Comments are ignored by the Python interpreter during execution.
- They improve code readability and maintainability.

Example:

```python
# Display welcome messages
print("Welcome to Python")
print("Go along with the Way")
print("That's the perfect way")
```

Shortcut: Ctrl + /

Used to comment or uncomment the selected line(s) of code quickly in editors such as VS Code and Jupyter Notebook.

### 1.2 Multi-Line Comments

Python does not have a dedicated syntax for multi-line comments.

However, we can write multiple single-line comments using the hash symbol (`#`) or use triple-quoted strings (`''' '''` or `""" """`) to write multi-line text.

Method 1: Using the Hash Symbol (#)

```python
# Python is a programming language.
# It is widely used in Data Science.
# It is also used in Supply Chain Analytics.
```

Method 2: Using Triple Quotes**

```python
"""
Python is a programming language.
It is widely used in Data Science.
It is also used in Supply Chain Analytics.
"""
```

Important Note:

- Triple-quoted text is technically a string literal, not a comment.
- If it is not assigned to a variable or used as a docstring, it generally has no effect on program execution.
- Python's official documentation recommends using `#` for actual comments.


'''



print("Welcome to Pyt")
print("Go along with Way")
print("that the perfect way")

print("Welcome to Pyt")
print("Go along with Way")
print("that the perfect way")