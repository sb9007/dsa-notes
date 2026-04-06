#----------------------------Array's and Strings----------------------------------

#1 This is regarding the Python Lists -> equivalent of arrays in C++

# Creating a List (Python's Array)

arr = [1,4,8,9,10,6,18,22]

# # Accessing by index (0-based, just like C++ arrays)

print(arr[0]) # 1 -> first element
print(arr[4]) # 10 -> fifth element
print(arr[-3]) # 6 -> third element from last (Python bonus: negative indexing)

# #2 Valid (hoomogeneous - preferred for DSA)

nums = [1,2,3,4,5]

chars = ['a','b','c']

# # Also valid in Python (but avoid in DSA problems - not array-like)

mixed = [0,'a','b',5,True]

#3 Creating a List

# Empty List

arr = []

# List with initial values

arr = [1,4,3,8,4,9]

# List of a fixed size, initialized to 0 (like int arr[6] = {0})

arr = [0] * 6

print(arr) # [0,0,0,0,0,0]

arr = list(range(1,7))

print(arr) # [1,2,3,4,5,6] meaning left value i.e. '1' is inclusive and '7' is exclusive

arr = [1,4,3,8]

# Append to end - O(1)

arr.append(9)
print(arr) # [1,4,3,8,9]

# Insert at index - O(n)

arr.insert(2,99) # Here '2' represents the index where the values needs to be inserted and '99' is the value
print(arr) # [1,4,99,3,8,9]

# Remove from end - O(1)

arr.pop()
print(arr) # [1,4,3]

# Remove from index - O(n)

arr.pop(2)
print(arr) # [1,4,3,8]