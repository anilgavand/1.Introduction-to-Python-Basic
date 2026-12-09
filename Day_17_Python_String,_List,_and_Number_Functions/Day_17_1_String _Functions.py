# String Functions

'''
String Functions are built-in functions in Python that allow us to manipulate and work with strings.
These functions provide various operations such as counting occurrences, checking conditions, splitting lines, and more.

Strings are sequences of characters enclosed in single quotes (' ') or double quotes (" ").

String Functions in Python:

1. count(): This function counts the number of occurrences of a substring in a string.
2. endswith(): This function checks if a string ends with a specified suffix.   
3. startswith(): This function checks if a string starts with a specified prefix.
4. isdigit(): This function checks if all characters in a string are digits.
5. isalpha(): This function checks if all characters in a string are alphabetic.    
6. isalnum(): This function checks if all characters in a string are alphanumeric (letters and numbers).
7. splitlines(): This function splits a string into a list of lines based on newline characters.
8. \n (New Line): This is a special character used to create a new line in a string.
9. lower(): This function converts all characters in a string to lowercase.
10. upper(): This function converts all characters in a string to uppercase.
11. strip(): This function removes leading and trailing whitespace from a string.
12. replace(): This function replaces occurrences of a substring with another substring in a string.
13. find(): This function returns the index of the first occurrence of a substring in a string.
14. join(): This function joins elements of an iterable (like a list) into a single string with a specified separator.
15. format(): This function formats a string by replacing placeholders with specified values.
16. len(): This function returns the length (number of characters) of a string.
17. capitalize(): This function capitalizes the first character of a string and converts the rest to lowercase.
18. title(): This function capitalizes the first character of each word in a string.
19. swapcase(): This function swaps the case of each character in a string (uppercase to lowercase and vice versa).
20. isspace(): This function checks if all characters in a string are whitespace characters.

'''

# Readymade functions are available in python

# 1. String Function _ Count

Name =input("Enter The Name :")
print(" Total A Count :",Name.lower().count("a"))

# 2. String Function _ endswith

Name =input("Enter the python file Name :")
print(" Ends with py :",Name.endswith(".py"))
      
# #Ans= True / False

# 3. String Function _ endswith

Name =input("Enter the data file Name :")
print("Starts with Sales:",Name.startswith("Sales"))

##Ans= True / False

# 4. String Function _ isdigit,isalpha.isalnum

Name=(input("Enter The Variable :"))
print("Name is :",Name.isdigit())
print("Name is :",Name.isalphat())
print("Name is :",Name.isalnum())

# Name = input("Enter The Variable: ")

print("Name is digit:", Name.isdigit())
print("Name is alpha:", Name.isalpha())
print("Name is alnum:", Name.isalnum())

# 5. String Function _ \n_New Line

Name = input("Enter The Variable: ")
print("Line1\nLine2\nLine3",Name)

# 6. String Function _ Splitline()

Name = input("Enter The Variable: ")
print("Line1\nLine2\nLine3".splitlines()) 
# Calling splitlines() on a string containing newline characters (\n)
# Alternatively, if you want to use the input variable:
print(Name.splitlines())
