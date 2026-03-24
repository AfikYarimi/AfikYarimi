from collections import namedtuple
from datetime import datetime, timedelta
from Priority_Queue import PriorityQueue

Sleep = namedtuple('Sleep', 'seconds')

class Scheduler:
    _pri_queue = PriorityQueue()
    _freq_queue = PriorityQueue()

    def add(self, exec_time, gen):
        self._pri_queue.push(key=exec_time, value=gen)

    def run(self):
        while not self._pri_queue.is_empty():
            exec_time, gen = self._pri_queue.pop()
            while True:
                if datetime.now() > exec_time:
                    try:
                        sleep = next(gen)
                        if sleep is None:
                            self._pri_queue.push(key=exec_time , value=gen)
                        else:
                            self._pri_queue.push(key=exec_time + timedelta(seconds=sleep.seconds), value=gen)
                        break
                    except StopIteration:
                        break

def task1():
    print("Task 1 Started")
    yield Sleep(1)
    print("Task 1 Middle")
    yield Sleep(1)
    print("Task 1 Finished")

def task2():
    print("Task 2 Started")
    yield Sleep(3)
    print("Task 2 Middle")
    yield Sleep(3)
    print("Task 2 Finished")

def task3():
    print("Task 3 Started")
    yield
    print("Task 3 Middle")
    yield Sleep(7)
    print("Task 3 Finished")

def main():
    sche = Scheduler()
    sche.add(datetime.now(), task1())
    sche.add(datetime.now() + timedelta(seconds=0.1), task2())
    sche.add(datetime.now() + timedelta(seconds=0.2), task3())
    sche.run()

if __name__ == '__main__':
    main()