import random

# Prompt user for N
N = int(input("Enter a positive integer greater than 1: "))

# Create two arrays with N elements and populate with random numbers
array1 = [random.randint(0, 500) for i in range(N)]
array2 = [random.randint(0, 500) for i in range(N)]

# Combine the two arrays into a third array with distinct values
array3 = list(set(array1 + array2))

# Print the contents of the final array
print("The contents of the final array:")
for i in array3:
    print(i)