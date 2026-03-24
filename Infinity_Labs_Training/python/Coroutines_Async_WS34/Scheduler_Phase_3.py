from datetime import datetime, timedelta
from Priority_Queue import PriorityQueue
import types

class Scheduler:
    _pri_queue = PriorityQueue()
    _freq_queue = PriorityQueue()
    def add(self, exec_time, func, freq):
        self._pri_queue.push(key=exec_time, value=func)
        self._freq_queue.push(key=exec_time, value=freq)

    def run(self):
        while not self._pri_queue.is_empty():
            exec_time, func = self._pri_queue.pop()
            exec_time, freq = self._freq_queue.pop()
            if isinstance(func, types.FunctionType):
                self._pri_queue.push(key=exec_time + timedelta(freq), value=func)
                self._freq_queue.push(key=exec_time + timedelta(freq), value=freq)
            while True:
                if datetime.now() > exec_time:
                    if isinstance(func, types.GeneratorType):
                        self._exec_gen(func)
                    elif isinstance(func, types.FunctionType):
                        self._exec_gen(func())
                    break

    def _exec_gen(self, gen):
        while True:
            try:
                action, sec_delay = next(gen)
                if action == 'sleep':
                    wake_time = datetime.now() + timedelta(seconds=sec_delay)
                    print(f"Wake at: {wake_time}")
                    self._pri_queue.push(wake_time, value=gen)
                    break
            except StopIteration:
                break

    def _exec_func(self, func):
        return func()


def task1():
    print("Task 1 Started")
    yield ('sleep', 12)
    print("Task 1 Finished")

def task2():
    print("Task 2 Started")
    yield ('sleep', 12)
    print("Task 2 Finished")

def task3():
    print("Task 3 Started")
    yield ('sleep', 12)
    print("Task 3 Finished")

def main():
    sche = Scheduler()
    sche.add(datetime.now(), task1, 5)
    sche.add(datetime.now() + timedelta(seconds=0.01), task2, 5)
    sche.add(datetime.now() + timedelta(seconds=0.02), task3, 5)
    sche.run()

if __name__ == '__main__':
    main()