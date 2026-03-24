class X(object):
    def __init__(self):
        self.a = 1
        self._a = 2
        self.__a = 3

    def get_hidden(self):
        print(self.__dict__)
        return self.__a

    def set_hidden(self, val):
        self.__a = val

    hidden_attr = property(get_hidden, set_hidden)
    
x = X()
print(x.a)
print(x._a)
print(x.__dict__)
print(x._X__a)
x._X__a = 5
print(x._X__a)
x.hidden_attr = 7
print(x.hidden_attr)
print(x._X__a)