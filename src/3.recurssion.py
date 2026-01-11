# recursion using lambda
fib = lambda x: x if (x == 0 or x == 1) else fib(x-1) + fib(x-2)

# normal function recurssion
def fib(n):
    if(n == 0 or n == 1):
        return n
    return fib(n-2) + fib(n-1)
# Test the function
print(f"fib(0) = {fib(0)}")
print(f"fib(1) = {fib(1)}")
print(f"fib(5) = {fib(5)}")
print(f"fib(10) = {fib(10)}")