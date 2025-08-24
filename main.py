class Circle:
    def __init__(self,radius,):
        self.radius = radius

    def __repr__(self):
        return f"Circle(radius={self.radius})"

    def __eq__(self, other):
        return self.radius == other.radius

    def __lt__(self, other):
        return self.radius < other.radius

    def __gt__(self, other):
        return self.radius > other.radius

    def __le__(self, other):
        return self.radius <= other.radius

    def __ge__(self, other):
        return self.radius >= other.radius

    def __add__(self, value):
        return Circle(self.radius + value)


    def __sub__(self, value):
        return Circle(self.radius - value)

    def __iadd__(self, value):
        self.radius += value
        return self

    def __isub__(self, value):
        self.radius -= value
        return self





x1 = Circle(4)

x2 = Circle(6)

print(x1 == x2)
print(x1 < x2)
print(x1 <= x2)


x1 += 4
print(x1)

x2 -= 5
print(x2)