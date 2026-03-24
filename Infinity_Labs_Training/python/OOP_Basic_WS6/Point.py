class Point:
    def __init__(self, x=0.0, y=0.0):
        if not isinstance(x, (int, float)):
            raise TypeError("Expected int / float, got {0}".format(type(x)))
        if not isinstance(y, (int, float)):
            raise TypeError("Expected int / float, got {0}".format(type(y)))
        self.x = x
        self.y = y

    def distance_from_origin(self):
        return (self.x ** 2 + self.y ** 2) ** 0.5

p1 = Point(3.0, 4)
p2 = Point()
# p3 = Point(3, "4")
p4 = p1
print(p1.distance_from_origin())
a = 5