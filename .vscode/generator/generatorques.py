#write a generator that yields squares of numbers from 1 to n . 

def squares(n):
    for i in range(1,n+1):
        yield i*i
for sq in squares(5):
        print(sq) 
        
# convert the list comprehension into a generator expression .

list = [x**2 for x in range(10)]
 # ans gen = (x**2 for x in range(10))

# what happens when a generator is exhausted and next() is called again ?
def gen():
    yield 1
g = gen()
next(g)
next(g)

# how do you get all values from a generator at once ?
def gen():
    yield 1
    yield 2 
    yield 3 
print(list(gen()))


# write a generator that yields even numbers up to n .
def even_numbers(n):
    for i in range (0,n+1,2):
        yield i 
print(list(even_numbers(10)))

# write an infinite generator that yields natural numbers,and print the first 5 values . 
def natural_numbers():
  n=1
  while True:
    yield n
    n+=1
gen = natural_numbers()
for _ in range(10000):
   print(next(gen))
   
#write a fibonacci sequence generator up to n terms.
def fibonacci(n):
    a,b = 0,1
    for _ in range(n):
        yield a
        a,b = b, a + b 
print(list(fibonacci(8)))

#
def gen():
    print("start")
    yield 1
    print("middle")
    yield 2
    print("end")
g = gen()
next(g)
next(g)
    
#write a generator that reads a large file line by line without loading it fully into memory (conceptually - simualate with a list).
def read_lines(lines):
    for line in lines:
        yield line.strip()
data = ["hello\n","world\n","python\n"]
for line in read_lines(data):
    print(line) 

#use of send() in generator 
# ans - resumes the generator and passes value in as the result of current yield expression .
def echo():
    while True:
        received = yield 
        print("Got", received)
g = echo()
next(g)
g.send("hello")
g.send("world")

#write a generator-based counter that can b reset using send()

def counter():
    n = 0
    while True:
        cmd = yield n
        if cmd == "reset":
            n = 0
        else :
            n += 1
c = counter()
print(next(c))
print(c.send("go"))
print(c.send("go"))
print(c.send("reset"))    

#what does generator.throw() do ?

def gen():
    try:
        yield 1
        yield 2
    except ValueError:
        print("caught inside generator")
        yield"recovered"
g = gen()
print(next(g))
print(g.throw(ValueError))
         
#what does generator.close() do?
def gen():
    try:
        yield 1
        yield 2
    finally:
        print("cleanup done")
g = gen()
next(g)
g.close()       

##write a generator that yields prime numbers infinitely.
def primes():
    n = 2
    while True:
        is_prime = all(n % i ! = 0 for i in range(2,int(n**0.5)+ 1))
        if is_prime:
            yield n 
        n += 1
p = primes()
first_10 = [next(p)for _ in range(10)]
print(first_10)
        
         








 

    

    


    

    

        
        
        
   

