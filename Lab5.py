import math

def is_prime(n):
    if n < 2:
        return False
    for i in range (2, int(math.sqrt(n))+1):
        if n % i == 0:
            return False
    return True

a = int(input("start number: "))
b = int(input("end number: "))
if a == 1:
    print("1")
for num in range (a, b + 1):
    if is_prime(num):
        print(num)
