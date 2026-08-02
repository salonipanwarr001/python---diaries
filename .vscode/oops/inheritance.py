class Masala chai(Base chai):
    def add_spices(self):
        print("Adding caradomom,ginger,cloves.")
class chaishop:
    chai_cls = Basechai
    def__init__(self):
        self.chai = self.chai_cls("Regular")

    def serve(self):
        print(f"Serving()chai in the shop") 
        self.chai.prepare()
class Fncychaishop(chaishop):
    chai_cls = MasalaChai 
shop = chaisop
fancy = Fancychaishop()
shop.serve()
fancy.serve()
fancy.add

     
