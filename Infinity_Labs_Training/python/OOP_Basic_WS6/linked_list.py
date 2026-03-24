class LinkedList:
    nodes_count = 0
    first_node = None
    last_node = None

    def __init__(self, val, next_node=None):
        self.next_node = next_node
        self.val = val

    def push(self):
        if LinkedList.is_Empty():
            LinkedList.first_node = self
        else:
            LinkedList.last_node.next_node = self
        LinkedList.last_node = self
        LinkedList.nodes_count += 1
        return self.val

    def pop(self):
        if self.is_Empty():
            print("Error: linked list is empty")
            return None
        tmp_node = LinkedList.first_node
        pop_node_val = LinkedList.last_node.val
        if LinkedList.nodes_count == 1:
            LinkedList.first_node = None
            LinkedList.last_node = None
            LinkedList.nodes_count = 0
            return pop_node_val
        while tmp_node.next_node.next_node is not None:
            tmp_node = tmp_node.next_node
        tmp_node.next_node = None
        LinkedList.last_node = tmp_node
        LinkedList.nodes_count -= 1
        return pop_node_val

    def head(self):
        if self.is_Empty():
            print("Error: linked list is empty")
            return None
        return LinkedList.first_node.val

    def __len__(self):
        return self.nodes_count

    @classmethod
    def is_Empty(cls):
        if cls.nodes_count == 0:
            return True
        return False

n1 = LinkedList(5)
print(n1.is_Empty())
n2 = LinkedList(6)
n3 = LinkedList(7)
n4 = LinkedList(8)
print(n1.push())
print(n2.push())
print(n3.push())
print(n4.push())
print(f"Head method call: {n2.head()}")
print(f"Len of linked list: {len(n1)}")
print(n1.first_node.val, n1.last_node.val)
print(n1.pop())
print(n1.pop())
print(len(n1))
print(n1.pop())
print(n1.pop())
print(n1.pop())
a = 5