class Point:
    """
    A class representing a point on a Cartesian coordinates.

    Attributes:
        coordinates (tuple): coordinates of the point at the form of tuple (x_point, y_point)
        _x (float): x coordinate
        _y (float): y coordinate
    """
    def __init__(self, _coordinates=(0, 0)):
        """
        Initializes a Point object.

        Paraneters:
            _coordinates (tuple): coordinates of the point at the form of tuple (x, y)
        """
        self.set_point(_coordinates)

    def get_point(self):
        """
        Gets point coordinates (x, y).
        """
        return (self._x, self._y)

    def set_point(self, _coordinates):
        """
        Sets Point coordinates.

        Parameters:
             _coordinates (tuple): coordinates of the point at the form of tuple (x, y)
        """
        if not isinstance(_coordinates, tuple):
            print(f"Expected tuple type, got {type(_coordinates)}")
        elif len(_coordinates) != 2:
            print(f"Expected tuple length of 2, got {len(_coordinates)}")
        elif isinstance(_coordinates[0], (int, float)) and isinstance(_coordinates[1], (int, float)):
            self._x = float(_coordinates[0])
            self._y = float(_coordinates[1])
        else:
            print(f"Expected int / float coordinates, got x: {type(_coordinates[0])}, y: {type(_coordinates[1])}")

    def del_point(self):
        print("You have no permissions to delete point")

    coordinates = property(get_point, set_point, del_point, "Point coordinates representation - (x, y)")

p1 = Point()
p1.coordinates = (1, 2)
print(p1.coordinates)
del p1.coordinates
help(Point)
