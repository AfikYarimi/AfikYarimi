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
                        flag = gen()
                        if flag is False:
                            raise StopIteration
                        self._pri_queue.push(key=exec_time + timedelta(seconds=freq), value=gen)
                        self._freq_queue.push(key=exec_time + timedelta(seconds=freq), value=freq)
                        break
                    except StopIteration:
                        break

def wrapper():
    counter = 0
    def inner():
        nonlocal counter
        print(counter)
        counter += 1
        if counter >= 4:
            return False
    return inner

def main():
    sche = Scheduler()
    sche.add(datetime.now(), wrapper(),5)
    sche.run()

if __name__ == '__main__':
    main()