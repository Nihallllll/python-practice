from functools import wraps
def my_decorator(func):
    def wrapper(*args, **kwargs):
        print("Before calling function")
        result = func(*args, **kwargs)
        print("After calling function")
        return result
    return wrapper

@my_decorator
def greet(name):
    return f"Hello {name}"

greet("Alice")
# Prints:
# Before calling function
# Hello Alice
# After calling function


def logging(func):
    @wraps(func) #this preserves the function metadata
    def wrapper(*args,**kwargs):
        print(f"calling {func.__name__}")
        result= func(*args,**kwargs)
        print(f"ended {func.__name__}")
        return result
    return wrapper


@logging
def badman():
    print("voilence voilence voilence ")

badman()