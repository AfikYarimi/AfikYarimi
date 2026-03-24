class Property:
    def __init__(self, fget=None, fset=None, fdel=None, doc=None):
        self.fget = fget
        self.fset = fset
        self.fdel = fdel
        self.doc = doc

    def __get__(self, instance, owner):
        return self.fget(instance)

    def __set__(self, instance, value):
        self.fset(instance, value)

    def __delete__(self, instance):
        self.fdel(instance)

    def Setter(self, fset):
        self.fset = fset
        return self

    def Deleter(self, fdel):
        self.fdel = fdel
        return self

class X:
    def __init__(self, val):
        self.__x = int(val)

    @Property # x = Property(x)
    def x(self):
        return self.__x

    @x.Setter # x = x.Setter(x)
    def x(self, val):
        self.__x = int(val)

    @x.Deleter # x = x.Deleter(x)
    def x(self):
        del self.__x

a = X(0)
print(a.x)

a.x = 1
print(a.x)

del a.x
b = 5
# print(a.x)