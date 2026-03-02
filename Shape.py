import math
class Shape:
    def __init__(self,color1):
        self.color= color1
    def area(self):
        return 0.0

class Rectangle(Shape):
    def __init__(self,length,width,color):
        super().__init__(color)
        self.length = length
        self.width = width
    def area(self):
        return self.length * self.width

class Circle(Shape):
    def __init__(self,radius,color):
        super().__init__(color)
        self.radius = radius
    def area(self):
        return math.pi * self.radius * self.radius

new= Rectangle(100,100,'blue')
print(new.area())
new2 = Circle(100,'blue')
print(new2.area())