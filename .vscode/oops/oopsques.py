class Dog:
    def __init__(self , name):
        self.name = name
d = Dog("Rex")
print(d.name)


#
class Person:
    def __init__ (self , name , age):
        self.name = name
        self.age = age
    def introduce(self):
        print(f"I am {self.name} , {self.age}years old")
p = Person("Saloni" , 19)
p.introduce() 


#
class Rectangle:
    def __init__ (self , width , height):
        self.width = width
        self.height = height
    def area(self):
        return self.width * self.height
r = Rectangle( 5 , 3)
print(r.area()) 


#
class Car:
    wheels = 4
    
    def __init__(self, brand):
        self.brand = brand 
c1 = Car("Toyota")
c2 = Car("Honda")
print(c1.wheels , c2.wheels)
print(c1.brand , c2.brand) 
    
    
class BankAccount:
    def __init__(self , balance = 0):
        self.balance = balance
        
    def deposit(self , amount):
        self.balance += amount
        
    def withdraw(self , amount):
        if amount > self.balance:
            print("Insufficient funds")
        else:
            self.balance -= amount
            
acc = BankAccount(100)
acc.deposit(50)
acc.withdraw(30)
print(acc.balance)


#
class Book:
    def __init__(self , title , author):
        self.title = title
        self.author = author
    def __str__(self):
        return f" '{self.title}' by {self.author} "
b = Book("1984" , "Orwell")
print(b)
                            
         
    
#
class Circle:
    pi = 3.14
    
    def __init__(self , radius):
        self.radius = radius
    @classmethod
    def unit_circle(cls):
        return cls(1)
    @staticmethod
    def is_valid_radius(r):
        return r > 0
c = Circle.unit_circle()
print(c.radius)
print(Circle.is_valid_radius(-2))   

    
    
    

    
    
