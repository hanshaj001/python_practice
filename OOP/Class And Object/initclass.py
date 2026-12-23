class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __add__(self, other):
        return Point(self.x + other.x, self.y + other.y)

    def __sub__(self, other):
        return Point(self.x - other.x, self.y - other.y)

    def __mul__(self, other):
        return Point(self.x * other.x, self.y * other.y)

    def __str__(self):
        return f'({self.x},{self.y})'

    def __repr__(self):
        return f'({self.x},{self.y})'

point1 = Point(4, 5)
point2 = Point(2, 3)

print(point1 + point2)  # Output: (6,8)
print(point1 - point2)  # Output: (2,2)
print(point1 * point2)  # Output: (8,15)
