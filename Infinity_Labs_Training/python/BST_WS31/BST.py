from dataclasses import dataclass


@dataclass
class BST:
    @dataclass
    class Node:
        value: int
        left: 'Node' = None
        right: 'Node' = None
    root: Node = None

    def is_empty(self):
        return True if self.root is None else False

    def insert(self, value):
        if self.root is None:
            self.root = self.Node(value)
            return True
        parent = self.__search(self.root, value)
        if (parent is None) or (parent.value == value):
            return False
        new_node = self.Node(value)
        side = 'left' if parent.value > value else 'right'
        setattr(new_node, side, getattr(parent, side))
        setattr(parent, side, new_node)
        return True

    def remove(self, value):
        if self.root == value:
            self.root = None
            return True
        parent = self.__search(self.root, value)
        if parent is None:
            return False
        remove_node_side = 'left' if (parent.left is not None) and (parent.left.value == value) else 'right'
        remove_node = getattr(parent, remove_node_side)
        left_subtree, right_subtree = remove_node.left, remove_node.right
        if (left_subtree is None) and (right_subtree is None):
            setattr(parent, remove_node_side, None)
            return True
        if (left_subtree is None) or (right_subtree is None):
            subtree_side = 'left' if right_subtree is None else 'right'
            setattr(parent, remove_node_side, getattr(remove_node, subtree_side))
            return True
        leaf = self.__find_leaf(left_subtree)
        leaf.right = right_subtree
        setattr(parent, remove_node_side, left_subtree)
        return True

    def __find_leaf(self, node, side='right'):
        while getattr(node, side) is not None:
            node = getattr(node, side)
        return node

    def traverse(self, order='inorder'):
        if order not in ['preorder', 'inorder', 'postorder']:
            raise ValueError
        if order == 'inorder':
            return [i for i in self.__inorder_gen(self.root)]
        elif order == 'preorder':
            return [i for i in self.__preorder_gen(self.root)]
        return [i for i in self.__postorder_gen(self.root)]

    def find(self, value):
        if self.root == value:
            return self.root
        parent = self.__search(self.root, value)
        if parent is None:
            return None
        side = 'left' if (parent.left is not None) and (parent.left.value == value) else 'right'
        return getattr(parent, side)

    def __search(self, node, value):
        if (node is None) or (node.value == value):
            return None
        side = 'left' if node.value > value else 'right'
        tmp_node = self.__search(getattr(node, side), value)
        return node if tmp_node is None else tmp_node

    def __inorder_gen(self, node):
        if node is not None:
            yield from self.__inorder_gen(node.left)
            yield node.value
            yield from self.__inorder_gen(node.right)

    def __preorder_gen(self, node):
        if node is not None:
            yield node.value
            yield from self.__preorder_gen(node.left)
            yield from self.__preorder_gen(node.right)

    def __postorder_gen(self, node):
        if node is not None:
            yield from self.__postorder_gen(node.left)
            yield from self.__postorder_gen(node.right)
            yield node.value

    def get_height(self):  # Optional
        pass

    def __iter__(self):
        return self.__inorder_gen(self.root)

    def __len__(self):
        return len(self.traverse())

    def __contains__(self, value):
        return value in [i for i in self.__inorder_gen(self.root)]

    def __bool__(self):
        return self.is_empty()


def test1():
    my_bst = BST()
    if my_bst:
        print('my_bst is empty')
    else:
        print('my_bst is not empty')
    print(my_bst.is_empty())
    my_bst.insert(5)
    my_bst.insert(3)
    my_bst.insert(4)
    my_bst.insert(1)
    my_bst.insert(9)
    my_bst.insert(7)
    my_bst.insert(8)
    node_3 = my_bst.find(3)
    print(f'Inorder: {my_bst.traverse()} Expected: [1, 3, 4, 5, 7, 8, 9]')
    print(f'Preorder: {my_bst.traverse(order='preorder')} Expected: [5, 3, 1, 4, 9, 7, 8]')
    print(f'Postorder: {my_bst.traverse(order='postorder')} Expected: [1, 4, 3, 8, 7, 9, 5]')
    print(my_bst.is_empty())
    my_bst.remove(3)
    print(my_bst.traverse())
    my_bst.remove(8)
    print(my_bst.traverse())
    print(len(my_bst))
    tmp_lst = []
    for num in my_bst:
        tmp_lst.append(num)
    print(tmp_lst)
    print(5 in my_bst)
    print(3 in my_bst)
    if my_bst:
        print('my_bst is empty')
    else:
        print('my_bst is not empty')

def main():
    test1()

if __name__ == '__main__':
    main()

    # def __inorder(self, node, val_list=[]):
    #     if node is None:
    #         return val_list
    #     val_list = self.__inorder(node.left, val_list)
    #     val_list += [node.value]
    #     val_list = self.__inorder(node.right, val_list)
    #     return val_list