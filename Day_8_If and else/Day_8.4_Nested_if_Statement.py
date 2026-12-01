# Example 1: Nested If Statement


# Entry Eligibility Checker

print("Welcome to Check your Eligibility")

# Step 1: Enter Age
Age = int(input("Enter your Age: "))

# Step 2: Age Verification (Outer Condition)
if Age >= 18:

    # Step 3: Enter ID Number
    ID_Number = int(input("Enter your Numeric ID Number: "))

    # Step 4: ID Verification (Inner Condition)
    if ID_Number >= 2026 and ID_Number <= 98999:
        print("You can enter to Vote")
    else:
        print("Wrong ID Number")

else:
    print("You are not eligible to enter")



# Topic: Material Availability Check

Available_Stock = int(input("Enter Available Material Stock: "))
Required_Stock = 180

if Available_Stock >= Required_Stock:

    print("Sufficient Material Stock Available")

    if Available_Stock >= 300:
        print("Stock Status: Excess Inventory")

    else:
        print("Stock Status: Normal Inventory")

else:
    print("Insufficient Material Stock")
    print("Generate Purchase Requisition")


# Assignment 10.1
# Topic: Nested If Statements
# Problem Statement:
# Check Purchase Order approval based on PO amount and manager approval.
# Objective:
# Understand nested conditional statements
# and dependent decision-making in Python.

PO_Amount = float(input("Enter Purchase Order Amount: "))

if PO_Amount <= 100000:

    Manager_Approval = input("Is Manager Approval Available? (yes/no): ")

    if Manager_Approval.lower() == "yes":
        print("Purchase Order Approved")

    else:
        print("Manager Approval Required")

else:
    print("Higher-Level Approval Required")

