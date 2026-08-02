def chai_counter():
    chai_order = "Lemon"
    def print_order():
        chai_order = "Ginger"
        print("Inner : chai_order")
    print("Outer : chai_order")