from datetime import datetime, timedelta
from Priority_Queue import PriorityQueue

class Scheduler:
    _pri_queue = PriorityQueue()
    def add(self, exec_time, gen):
        self._pri_queue.push(key=exec_time, value=gen)
        a = 5

    def run(self):
        while not self._pri_queue.is_empty():
            exec_time, gen = self._pri_queue.pop()
            while True:
                if datetime.now() > exec_time:
                    self._exec_gen(gen)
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

def task1():
    print("Task 1 Started")
    yield ('sleep', 10)
    print("Task 1 Finished")

def task2():
    print("Task 2 Started")
    yield ('sleep', 20)
    print("Task 2 Finished")

def task3():
    print("Task 3 Started")
    yield ('sleep', 30)
    print("Task 3 Finished")

def main():
    sche = Scheduler()
    sche.add(datetime.now(), task1())
    sche.add(datetime.now() + timedelta(seconds=0.1), task2())
    sche.add(datetime.now() + timedelta(seconds=0.2), task3())
    sche.run()

if __name__ == '__main__':
    main()