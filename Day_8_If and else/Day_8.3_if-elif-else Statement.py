
# If-Elif-Else Statement

# Example: Material Stock Availability

Material_Stock = int(input("Enter Available Material Stock: "))

if Material_Stock >= 500:
    print("Stock Status: Excess Stock")

elif Material_Stock >= 200:
    print("Stock Status: Sufficient Stock")

elif Material_Stock >= 100:
    print("Stock Status: Low Stock")

else:
    print("Stock Status: Critical Stock - Generate Purchase Requisition")