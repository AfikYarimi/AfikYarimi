import time


def InfiniteRange():
    n = 0
    while True:
        yield n
        n += 1

def EvenNumGen():
    for n in InfiniteRange():
        yield n * 2

a = EvenNumGen()
for i in a:
    print(i)
    time.sleep(0.5)