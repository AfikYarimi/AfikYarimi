class Node:
    def __init__(self, value):
        if isinstance(value, (int, float)):
            self.value = value
            self.next_node = None
        else:
            self.value = value
            print(f"Node did not initialized: Expected int / float type, got {type(value)}")

class LinkedList:
    _nodes_count = 0
    _last_node = None

    def __init__(self):
        self._head = Node(0)

    def push(self, new_node):
        if not isinstance(new_node, Node):
            raise TypeError(f"Expected Node tyoe, got {type(new_node)}")
        if self.is_empty():
            self._head.next_node = new_node
        else:
            self._last_node.next_node = new_node
        self._last_node = new_node
        self._nodes_count += 1
        return new_node.value

    def pop(self):
        if self.is_empty():
            print("Error: linked list is empty")
            return None
        if self._nodes_count == 1:
            pop_node = self._last_node
            self._head.next_node = None
            self._last_node = None
            self._nodes_count = 0
            return pop_node
        tmp_node = self._head.next_node
        while tmp_node.next_node.next_node is not None:
            tmp_node = tmp_node.next_node
        pop_node = self._last_node
        tmp_node.next_node = None
        self._last_node = tmp_node
        self._nodes_count -= 1
        return pop_node

    def head(self):
        if self.is_empty():
            print("Error: linked list is empty")
            return None
        return self._head.next_node.value

    def __len__(self):
        return self._nodes_count

    def is_empty(self):
        if self._head.next_node is None:
            return True
        return False

my_ll = LinkedList()
print(my_ll.is_empty())
my_ll.push(Node(5))
my_ll.push(Node(6))
my_ll.push(Node(7))
my_ll.push(Node(8))
print(f"head method call: {my_ll.head()}")
print(f"Len of linked list: {len(my_ll)}")
print(my_ll.pop().value)
print(my_ll.pop().value)
print(len(my_ll))
print(my_ll.pop().value)
print(my_ll.pop().value)
print(my_ll.pop())
# a = 5