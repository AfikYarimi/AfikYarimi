from dataclasses import dataclass
import datetime
from types import coroutine


@dataclass
class PriorityQueue:
    @dataclass
    class Node:
        key: datetime
        value: coroutine = None
        next: 'Node' = None
    root: Node = None

    def push(self, key, value):
        new_node = self.Node(key, value)
        if self.root is None:
            self.root = new_node
            new_node.next = self.root
            return True
        if self.root.key > key:
            last = self.root
            while last.next != self.root:
                last = last.next
            last.next = new_node
            new_node.next = self.root
            self.root = new_node
            return True
        cur_node = self.root
        while (key >= cur_node.next.key) and (cur_node.next is not self.root):
            cur_node = cur_node.next
        new_node.next = cur_node.next
        cur_node.next = new_node
        return True

    def pop(self):
        if self.root is None:
            return None
        old_root = self.root
        if self.root.next is self.root:
            self.root = None
            return (old_root.key, old_root.value)
        last = self.root
        while last.next is not self.root:
            last = last.next
        last.next = old_root.next
        self.root = old_root.next
        return (old_root.key, old_root.value)

    def peek(self):
        if self.root is None:
            return None
        max_num = (self.root.key, self.root.value)
        cur_node = self.root
        while cur_node.next != self.root:
            if max_num < cur_node.next.key:
                max_num = (cur_node.next.key, cur_node.next.value)
            cur_node = cur_node.next
        return max_num

    def is_empty(self):
        return self.root is None

    def __len__(self):
        if self.is_empty():
            return 0
        count = 1
        cur_node = self.root
        while cur_node.next != self.root:
            count += 1
            cur_node = cur_node.next
        return count

    def print_queue(self):
        if self.is_empty():
            return None
        cur_node = self.root
        print(f"Index: {0} (Root), key: {cur_node.key}")
        i = 1
        while cur_node.next is not self.root:
            print(f"Index: {i}, key: {cur_node.next.key}")
            i += 1
            cur_node = cur_node.next
        return None

def main():
    pri_queue = PriorityQueue()
    print(pri_queue.pop())
    print(pri_queue.is_empty())
    pri_queue.push(1)
    pri_queue.push(17)
    pri_queue.push(5)
    pri_queue.print_queue()
    pri_queue.push(3)
    pri_queue.print_queue()
    pri_queue.push(7)
    pri_queue.push(9)
    print(pri_queue.peek())
    print(len(pri_queue))
    print(pri_queue.is_empty())
    pri_queue.print_queue()
    print(pri_queue.pop())
    print(pri_queue.pop())
    pri_queue.print_queue()

if __name__ == '__main__':
    main()

