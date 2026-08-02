def memorize(func): 
    cache = {}
    def wrapper(*args):
        if args not in cache:
            cache[args] = func(*args)
        return cache[args]
    return wrapper
@memorize
def slow_square(n):
    print(f"Computing square of {n}") 
    return n * n
print(slow_square(4))
print(slow_square(4))   




