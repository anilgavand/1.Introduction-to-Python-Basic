
# 8. If-Else Statements in Python

'''

8.1 Introduction to If-Else Statements

In Python, if-else statements are used to make decisions based on specific conditions.

They allow a program to execute different blocks of code depending on whether a condition is True or False.


Python provides the following conditional statements:

1. if Statement

if condition:
    # Code to execute if condition is True
    
The if statement executes a block of code only when the given condition is True.

2. if-else Statement

if condition:
    # Executes when condition is True
else:
    # Executes when condition is False


3. if-elif-else Statement

The if-elif-else statement is used when we need to check multiple conditions.
- if: Checks the first condition.
- elif: Checks additional conditions if the previous condition is False.
- else: Executes when none of the above conditions are True.

if condition1:
    # Code for condition1
elif condition2:
    # Code for condition2
elif condition3:
    # Code for condition3
else:
    # Code when all conditions are False


4. Nested if Statement

A nested if statement means using an if statement inside another if statement.

It is useful when we need to check multiple dependent conditions.

if condition1:
    if condition2:
        # Code executes when both conditions are True
    else:
        # Code executes when condition2 is False
else:
    # Code executes when condition1 is False


    
    
8.2 Important Points to Remember

1. Python uses if, elif, and else for conditional decision-making.
2. A colon (:) is mandatory after if, elif, and else.
3. Indentation (spaces) is mandatory in Python.
4. The if statement executes only when the condition is True.
5. The else statement executes when the preceding condition is False.
6. Multiple conditions can be checked using elif.
7. Nested if statements allow conditional statements inside other conditional statements.
8. Comparison operators and logical operators are commonly used with conditional statements.



Indentation in Python (If-Else Statements)

1. What is Indentation in Python?

Indentation refers to the spaces at the beginning of a line of code.

In Python, indentation is used to define a block of code. It tells Python which statements belong to a particular block, such as if, else, loops, functions, etc.

Unlike other programming languages, Python uses indentation instead of curly brackets {} to define code blocks.

Standard Rule:
- Python generally uses 4 spaces for indentation.
- Statements inside the if block must have the same indentation.
- Statements inside the else block must have the same indentation.
- The else statement must be aligned with its corresponding if statement.

In Visual Studio Code:
- Tab: Adds indentation.
- Shift + Tab: Removes indentation.
- Ctrl + ]: Indents selected lines.
- Ctrl + [: Outdents selected lines.
- Ctrl + Shift + P: Open Command Palette to format your Python code.


'''

