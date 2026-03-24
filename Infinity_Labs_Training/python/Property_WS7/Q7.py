class X(object):
    """This is docstring"""
    def __init__(self):
        self.__a = 1
    def get_a(self):
        print("Hello from get_a")
        return self.__a
    a = property(get_a)

x = X()
print(x.a)
help(X)