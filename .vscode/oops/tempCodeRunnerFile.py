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