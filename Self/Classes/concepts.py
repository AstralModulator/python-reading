import math

class Shapes:
    """Parent Class for the Shapes"""
    def __init__(self):
        pass 
    def calc_area(self):
        pass
    def calc_perimeter(self):
        pass

class Rectangle(Shapes):
    """Class for Rectangle"""
    def __init__(self, length: float, breadth: float) -> float:
        self.length = length
        self.breadth = breadth
    def calc_area(self) -> float:
        """Calculate the area of Rectangle"""
        return self.length * self.breadth
    def calc_perimeter(self) -> float:
        """Calculates the preimeter of a Recatngle"""
        return 2 * (l * b)


class Circle(Shapes):
    """Class for Circle"""
    def __init__(self, radius: float) -> float:
        self.radius = radius
    def calc_area(self) -> float:
        """Calculates the area of the circle"""
        return math.pi * self.radius**2

    def calc_perimeter(self) -> float:
        """Caclulates the perimeter of the circle"""
        return 2 * math.pi * self.radius

if __name__ == '__main__':
    rectangle = Rectangle(10,30)
    circle = Circle(10.8)

    print('Area of Rectangle: {}'.format(rectangle.calc_area()))
    print('Area of Circle: {:.2f}'.format(circle.calc_area()))
