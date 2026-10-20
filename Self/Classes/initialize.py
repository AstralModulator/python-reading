import math

class Shape:
    def __init__(self, x: float, y: float):
        self.x = x
        self.y = y

    def calc_area(self):
        raise NotImplementedError

    def calc_perimeter(self):
        raise NotImplementedError


class Circle(Shape):
    def __init__(self, x, y, radius: float):
        super().__init__(x, y)
        self.radius = radius

    def calc_area(self) -> float:
        return math.pi * self.radius ** 2

    def calc_perimeter(self) -> float:
        return 2 * math.pi * self.radius

class Rectangle(Shape):
    def __init__(self, x, y, length: float, breadth: float):
        super().__init__(x, y)
        self.length = length
        self.breadth = breadth

    def calc_area(self) -> float:
        return self.length * self.breadth

    def calc_perimeter(self) -> float:
        return 2 * self.length + 2 * self.breadth

if __name__ == '__main__':
    shapes = [Circle(0, 0, 5), Rectangle(0, 0, 10, 10)]
    for shape in shapes:
        print(shape.calc_area())
        print(shape.calc_perimeter())