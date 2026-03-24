class MyRange:
    def __init__(self, start, stop=None, step=None):
        if not ((isinstance(start, int)) and (isinstance(stop, (int, type(None)))) and (isinstance(step, (int, type(None))))):
            raise TypeError
        if (stop is None) and (step is not None):
            raise ValueError
        self.start = start
        self.stop = stop
        self.step = step

    def __getitem__(self, item):
        if self.stop is None:
            start = 0
            limit = self.start
        else:
            start = self.start
            limit = self.stop
        if self.step is None:
            step = 1
        else:
            step = self.step
        result = start + step * (item - 1)
        if result >= limit:
            raise IndexError
        return result

r = MyRange(2, 100)
print(r[14])
print(r[130])
