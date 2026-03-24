import time


def InfiniteRange():
    n = 0
    while True:
        yield n
        n += 1

a = InfiniteRange()

for i in a:
    print(i)
    time.sleep(0.5)