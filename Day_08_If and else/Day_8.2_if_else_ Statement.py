# If else Statement



# Material=int(input("Enter the Quantity of material Available :"))
# Required_Stock=180
# if Material>=Required_Stock:
#     print("Required Stock is Available")
# else:
#     print("Stock is insufficient")

# if executes when the condition is True.
# else executes when the condition is False.


# Assignment 8.2
# Topic: If-Else Statements
# Problem Statement:
# Check the available material stock against the reorder point.
# If the available stock is greater than or equal to the reorder point,
# display "Stock is Sufficient".
# Otherwise, display "Generate Purchase Requisition".

# Program:

Material_Stock = int(input("Enter the Available Material Stock: "))

Reorder_Point = 287

if Material_Stock >= Reorder_Point:
    print("Stock is Sufficient")

else:
    print("Generate Purchase Requisition")
