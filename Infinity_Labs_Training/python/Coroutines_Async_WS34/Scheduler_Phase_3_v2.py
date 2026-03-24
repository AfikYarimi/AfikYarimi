from datetime import datetime, timedelta
from Priority_Queue import PriorityQueue

class Scheduler:
    _pri_queue = PriorityQueue()
    _freq_queue = PriorityQueue()

    def add(self, exec_time, gen, freq):
        self._pri_queue.push(key=exec_time, value=gen)
        self._freq_queue.push(key=exec_time, value=freq)

    def run(self):
        while not self._pri_queue.is_empty():
            exec_time, gen = self._pri_queue.pop()
            exec_time, freq = self._freq_queue.pop()
            while True:
                if datetime.now() > exec_time:
                    try:
                        next(gen)
                        self._pri_queue.push(key=exec_time + timedelta(seconds=freq), value=gen)
                        self._freq_queue.push(key=exec_time + timedelta(seconds=freq), value=freq)
                        break
                    except StopIteration:
                        break

def task1():
    print("Task 1 Started")
    yield 1
    print("Task 1 Middle")
    yield 1
    print("Task 1 Finished")

def task2():
    print("Task 2 Started")
    yield 3
    print("Task 2 Middle")
    yield 3
    print("Task 2 Finished")

def task3():
    print("Task 3 Started")
    yield 7
    print("Task 3 Middle")
    yield 7
    print("Task 3 Finished")

def main():
    sche = Scheduler()
    sche.add(datetime.now(), task1(),5)
    sche.add(datetime.now() + timedelta(seconds=0.1), task2(), 7)
    sche.add(datetime.now() + timedelta(seconds=0.2), task3(), 12)
    sche.run()

if __name__ == '__main__':
    main()