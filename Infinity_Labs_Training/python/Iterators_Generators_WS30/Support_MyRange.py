class MyRange:
    def __init__(self, start, stop=None, step=None):
        if not ((isinstance(start, int)) and (isinstance(stop, (int, type(None)))) and (isinstance(step, (int, type(None))))):
            raise TypeError
        if (stop is None) and (step is not None):
            raise ValueError
        self.start = start
        self.stop = stop
        self.step = step
        self.gen = self.__count_gen()

    def __iter__(self):
        return self

    def __next__(self):
        val = next(self.gen)
        if val is None:
            raise StopIteration
        return val

    def __count_gen(self):
        if self.stop is None:
            n = 0
            limit = self.start
        else:
            n = self.start
            limit = self.stop
        if self.step is None:
            step = 1
        else:
            step = self.step
        while n < limit:
            yield n
            n += step

# my_range = MyRange(4)
# for i in range_4:
#     print(i)

# my_range = MyRange(2, 10)
# for i in my_range:
#     print(i)

my_range = MyRange(2, 10, 2)
for i in my_range:
    print(i)

my_range = MyRange(5, step=5)
my_range = MyRange(5, 10, '1')