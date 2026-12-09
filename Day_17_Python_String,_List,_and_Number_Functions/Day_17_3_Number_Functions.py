# Number functions

'''
Number functions:

Number functions are built-in functions in Python that perform various operations on numbers.
These functions can be used to manipulate and analyze numerical data. 

1. round(): This function rounds a number to a specified number of decimal places.
2. abs(): This function returns the absolute value of a number, which is the non-negative value of the number.
3. pow(): This function raises a number to the power of another number. 
4. divmod(): This function takes two numbers and returns a tuple containing the quotient and remainder of their division.
5. sum(): This function takes an iterable (like a list or tuple) and returns the sum of its elements.
6. min(): This function returns the smallest element from a list or iterable.
7. max(): This function returns the largest element from a list or iterable.
8. int(): This function converts a number or string to an integer.
9. float(): This function converts a number or string to a floating-point number.
10. complex(): This function creates a complex number from two numbers, representing the real and imaginary parts.
11. bin(): This function converts an integer to its binary representation as a string.
12. oct(): This function converts an integer to its octal representation as a string.   
13. hex(): This function converts an integer to its hexadecimal representation as a string.
14. is_integer(): This function checks if a floating-point number is an integer (i.e., has no decimal part).
15. isfinite(): This function checks if a number is finite (i.e., not infinity or NaN).
16. isinf(): This function checks if a number is positive or negative infinity.
17. isnan(): This function checks if a number is NaN (Not a Number).
18. gcd(): This function returns the greatest common divisor of two numbers.
19. lcm(): This function returns the least common multiple of two numbers.
20. factorial(): This function returns the factorial of a non-negative integer.

'''

# # 1.Number functions_ Round,abs,pow,divmod,sum

Number=float(input("Enter any Number"))
print(round(Number,2))   #Here 2 indicate only two decimal after 1212.055544 only 1212.05
print(round(Number,1)) 
print(round(Number,0)) 

# # 2.Number functions_ abs

Number=int(input("Enter any Number"))
print(abs(Number))  # Here negative number convert into Positive

# 3.Number functions_ Power function

print(pow(3,4)) #power 

# 4.Number functions_ Divmod_Division and mode

print(divmod(10,3))



