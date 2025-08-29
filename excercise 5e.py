#is number prime ? 1 is a prime number
import math

n = int(input("enter number: "))
is_prime = True

for i in range (2,int(math.sqrt(n))+1):
    if (n % i ) == 0:
        is_prime = False

if is_prime:
    print(n,"is prime")
else:
    print(n,"is not prime")
