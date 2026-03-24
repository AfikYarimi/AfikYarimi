class MyRange:
    def __init__(self, limit):
        if not isinstance(limit, int):
            raise TypeError
        self.current = 0
        self.limit = limit

    def __iter__(self):
        return self

    def __next__(self):
        if self.current == self.limit:
            raise StopIteration
        self.current += 1
        return self.current - 1

    def __len__(self):
        return self.limit


range_4 = MyRange(4)
for i in range_4:
    print(i)

print(len(range_4))
range_5 = MyRange('5')
