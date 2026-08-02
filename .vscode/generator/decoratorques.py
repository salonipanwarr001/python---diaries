#what is decorator in python ?
#ANS -A decorator is a function that takes another function as input,
# adds extra behaviour to it, and returns a new (usually wraped) function - without modifying the original function's 
# source code .

def my_decorator(func):
    def wrapper():
        print("Before function runs")
        func()
        print("After functions runs")
    return wrapper
@my_decorator 
def greet():
    print("Hello")
greet()

#write a decorator that prints "Function started" and "Function ended" around any function call.

def log_execution(func):
    def wrapper():
        print("Function started")
        func()
        print("Function ended")
    return wrapper
@log_execution
def say_hi():
    print("hi")
say_hi()

#Why does this decorator fail when the decorated function takes arguments ?it wrks with any number of arguments 
def my_decorator(func):
    def wrapper(*args , **kwargs):
        return func(*args , **kwargs)
    return wrapper
@my_decorator
def add(a,b):
    return a + b
print(add(2 , 3))

**# wrapper() accepts no arguments, but add(2,3) is called with two - the wrapper must forward them
#using *args , **kwargs 




#write a decorator that returns the result of a function along with its double.
def double_result(func):
    def wrapper(*args , **kwargs):
        result = func(*args , **kwargs)
        return result , result * 2
    return wrapper
@double_result
def square(x):
    return x * x
print(square(4)) 


#write a timing decorator that prints how long a function takes to run . 
import time
from functools import wraps 
def timer(func):
    @wraps(func)
     def wrapper(*args, **kwargs):
        start = time.time()
        result = func(*args , **kwargs)
        end = time.time()
        print(f"{func.__name__} took{end - start:.4f}s ")
        return result 
    return wrapper
@timer
def slow_add(a , b):
    time.sleep(0.1) 
    return a + b
slow_add(2 , 3) 


#write a decorator that caches (memorizes ) the result of a function for a given set of arguments . 





    



