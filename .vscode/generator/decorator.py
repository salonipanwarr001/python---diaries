def my_decorator(func):
    def wrapper():
        print("Before function runs")
        func()
        print("After function runs")
    return wrapper
@my_decorator
def greet():
    print("Hello World!")
    greet()
    print(greet.__name__)
    
    
    
from functools import wraps
def log_activity(func):
    @wraps(func)
    def wrapper (*args,**kwargs):
        print(f"calling:{func.__name__}")
        result = func(*args,**kwargs)
        print(f"finished:{func.__name__}")
        return result
    return wrapper
@log_activity
def brew_chai(type,milk="no"):
    print(f"Brewing{type}chai and milk status{milk}")
brew_chai("Masala")
    