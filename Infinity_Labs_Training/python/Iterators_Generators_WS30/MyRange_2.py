class MyRange:
    def __init__(self, limit):
        if not isinstance(limit, int):
            raise TypeError
        self.current = 0
        self.limit = limit
        self.count_gen = self.__count_gen()

    def __iter__(self):
        return self

    def __next__(self):
        val = next(self.count_gen)
        if val is None:
            raise StopIteration
        return val

    def __len__(self):
        return self.limit

    def __count_gen(self):
        n = 0
        while n < self.limit:
            yield n
            n += 1
        yield None


range_4 = MyRange(4)
for i in range_4:
    print(i)

print(len(range_4))
range_5 = MyRange('5')