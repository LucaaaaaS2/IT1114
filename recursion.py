def factorial_rec(n):
    if n <= 0:
        return 1
    else:
        return factorial_rec(n-1) * n

def factorial_itr(n):
    f = 1
    for i in range (n, 0, -1):
        f = f * i
    return f

print("itr:",factorial_itr(50))

print("rec:",factorial_rec(50))

def fib_rec(n):
    if n ==  1 or n == 0:
        return 1
    else:
        return fib_rec(n-1) + fib_rec(n-2)

def fib_itr(n):
    a = 1
    b = 1
    for i in range(n-1):
        c = a + b
        a = b
        b = c
    return c


print("itr", fib_itr(50))
print("fib", fib_rec(50))
