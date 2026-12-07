# 8.1 If Statements

# Assignment 8.1
# Topic: If Statements in Python
# Problem Statement: Write a Python program using an if statement to check
# whether the available material stock is sufficient
# to meet the required production quantity.

Material=int(input("Enter the Quantity of material Available :"))
Required_Stock=180
if Material>=Required_Stock:
    print("Required Stock is Available")

# if executes when the condition is True.
# else executes when the condition is False.

Material=int(input("Enter the Quantity of material Available :"))
Required_Stock=180
if Material>=Required_Stock:
    print("Required Stock is Available")
else:
    print("Stock is insufficient")
