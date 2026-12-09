# List Function

'''

List Functions in Python:

1. sort(): This function sorts the elements of a list in ascending order.
2. sorted(): This function returns a new sorted list from the elements of any iterable (like a list, tuple, or string).
3. min(): This function returns the smallest element from a list.       
4. max(): This function returns the largest element from a list.
5. sum(): This function returns the sum of all elements in a list.  
6. count(): This function counts the number of occurrences of a specified element in a list.
7. index(): This function returns the index of the first occurrence of a specified element in a list.
8. extend(): This function adds the elements of an iterable (like a list, tuple, or string) to the end of a list.
9. append(): This function adds a single element to the end of a list.
10. insert(): This function inserts an element at a specified index in a list.
11. remove(): This function removes the first occurrence of a specified element from a list.
12. pop(): This function removes and returns the element at a specified index in a list. If no index is specified, it removes and returns the last element.
13. clear(): This function removes all elements from a list, making it empty.
14. reverse(): This function reverses the order of elements in a list.
15. copy(): This function returns a shallow copy of a list.
16. len(): This function returns the number of elements in a list.
17. any(): This function returns True if any element in the list is true, otherwise it returns False.
18. all(): This function returns True if all elements in the list are true, otherwise it returns False.
19. enumerate(): This function returns an enumerate object that contains pairs of index and value for each element in the list.
20. filter(): This function filters elements from a list based on a specified condition and returns an iterator.


'''

# 1. List Functions_Sort()

# num=[11,13,12,4,5,7,1,9,5,5]
# num.sort()                     #sorting
# print(num)

# 2. List Functions_Sorted()

# fruits=["Banana","Apple","Pear","Papaya","Watermelon","pineapple","Grapes"]
# fruits.sort()
# print("Sorted fruits:",fruits)

# fruits = ["Banana", "Apple", "Pear", "Papaya", "Watermelon", "pineapple", "Grapes"]
# fruits.sort()
# print(fruits)
# print(sorted(fruits, key=str.lower))

# 3. List Functions_Min,Max and Sum

# marks=[10,20,30]
# print(min(marks),max(marks),sum(marks))

# 4. List Functions_Count and Index

list=[11,12,14,1,2,3,4,8,9,6,7,4,6,7,9,1,5]
print(list.count(6))  # Counting @ in the list
print(list.index(2)) # here we are finding position of 2 from counting 0 to...

# 5. List Functions_extended

a=[2,3,5,9,7,5]
b=[2,8,9,6,1,4,6,7,3,2,5]
a.extend(b)
print(a)

# 6. List Functions_extended

a=[2,3,5,9,7,5]
b=[2,8,9,6,1,4,6,7,3,2,5]
a.extend(b)
print(a)