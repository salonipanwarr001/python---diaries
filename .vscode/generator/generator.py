def serve_chai():
    yield "Cup1 : Masala Chai"
    yield "Cup2 : Ginger Chai"
    yield "Cup3 : Elaichi Chai"
stall = serve_chai()
for cup in stall:
    print(cup)
    
    



def infinite_chai():
    count = 1
    while True:
        yield f"Refil#{count}"
        count +=1
refill = infinite_chai()

for _ in range(5):
    print(next(refill))
for _ in range(6):
    print(next(refill))
    
    
    
def chai_customer():
    print("Welcome ! What chai would you like?")
    order = yield
    while True :
        print(f"Preparing : {order}")
        order = yield
stall = chai_customer()
next(stall)#start the generator

stall.send("Masala CHAI")
stall.send("Lemon CHAI")



