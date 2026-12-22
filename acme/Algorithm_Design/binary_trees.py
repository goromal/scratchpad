# binary_trees.py
"""Volume 2: Binary Trees."""

import random
from time import perf_counter as time

import networkx as nx
import numpy as np
from matplotlib import pyplot as plt


class DoublyLinkedListNode:
    """A node with a value and references to the previous and next nodes."""
    def __init__(self, data):
        self.value = data
        self.prev, self.next = None, None


class DoublyLinkedList:
    """A doubly linked list with a head and a tail."""
    def __init__(self):
        self.head, self.tail = None, None

    def __len__(self):
        '''Return the number of nodes in the list.'''
        count = 0
        current = self.head
        while current:
            count += 1
            current = current.next
        return count

    def __str__(self):
        '''Format and return the list like a standard Python list.'''
        result = []
        current = self.head
        while current:
            result.append(str(current.value))
            current = current.next
        return '[' + ', '.join(result) + ']'

    # Problem 1
    def insert(self, index, data):
        '''Insert a piece of data as a new node before the given
        index so that the new node is now at index.
        '''
        n = len(self)
        if index < 0 or index > n:
            raise IndexError(f"index {index} out of range for list of length {n}")
        new = DoublyLinkedListNode(data)
        if n == 0:
            self.head = self.tail = new
        elif index == n:
            new.prev = self.tail
            self.tail.next = new
            self.tail = new
        else:
            after = self.head
            for _ in range(index):
                after = after.next
            new.next, new.prev = after, after.prev
            if after.prev is None:
                self.head = new
            else:
                after.prev.next = new
            after.prev = new

    def iterative_find(self, data):
        """Search iteratively for a node containing the data.
        If there is no such node in the list, including if the list is empty,
        raise a ValueError.
        """
        current = self.head
        while current is not None:
            if current.value == data:
                return current
            current = current.next
        raise ValueError(str(data) + " is not in the list")

    # Problem 2
    def recursive_find(self, data):
        """Search recursively for the node containing the data.
        If there is no such node in the list, including if the list is empty,
        raise a ValueError.
        """
        def _check(node):
            if node is None:
                raise ValueError(str(data) + " is not in the list")
            if node.value == data:
                return node
            return _check(node.next)
        return _check(self.head)


class BSTNode:
    """A node class for binary search trees. Contains a value, a
    reference to the parent node, and references to two child nodes.
    """
    def __init__(self, data):
        self.value = data
        self.prev = None        # A reference to this node's parent node.
        self.left = None        # self.left.value < self.value
        self.right = None       # self.value < self.right.value


class BST:
    """Binary search tree data structure class.
    The root attribute references the first node in the tree.
    """
    def __init__(self):
        self.root = None

    def find(self, data):
        """Return the node containing the data. If there is no such node
        in the tree, including if the tree is empty, raise a ValueError.
        """
        def _step(current):
            if current is None:
                raise ValueError(str(data) + " is not in the tree.")
            if data == current.value:
                return current
            if data < current.value:
                return _step(current.left)
            else:
                return _step(current.right)
        return _step(self.root)

    # Problem 3
    def insert(self, data):
        """Insert a new node containing the specified data.

        Raises:
            ValueError: if the data is already in the tree.
        """
        new = BSTNode(data)
        if self.root is None:
            self.root = new
            return

        def _step(current):
            if data == current.value:
                raise ValueError(f"{data} is already in the tree")
            side = "left" if data < current.value else "right"
            child = getattr(current, side)
            if child is None:
                setattr(current, side, new)
                new.prev = current
            else:
                _step(child)
        _step(self.root)

    # Problem 4
    def remove(self, data):
        """Remove the node containing the specified data.

        Raises:
            ValueError: if there is no node containing the data, including if
                the tree is empty.
        """
        target = self.find(data)

        if target.left is not None and target.right is not None:
            pred = target.left
            while pred.right is not None:
                pred = pred.right
            value = pred.value
            self.remove(value)
            target.value = value
            return

        child = target.left if target.left is not None else target.right
        parent = target.prev
        if child is not None:
            child.prev = parent
        if parent is None:
            self.root = child
        elif parent.left is target:
            parent.left = child
        else:
            parent.right = child

    def __str__(self):
        """String representation: the node values level by level."""
        if self.root is None:
            return "[]"
        out, current_level = [], [self.root]
        while current_level:
            next_level, values = [], []
            for node in current_level:
                values.append(node.value)
                for child in [node.left, node.right]:
                    if child is not None:
                        next_level.append(child)
            out.append(values)
            current_level = next_level
        return "\n".join([str(x) for x in out])

    def draw(self, ax=None, title=None):
        """Draw the tree with NetworkX. Each node sits at x = in-order rank, y = -depth."""
        if self.root is None:
            return
        G, pos = nx.DiGraph(), {}
        rank = [0]

        def _place(node, depth):
            if node is None:
                return
            _place(node.left, depth + 1)
            pos[node.value] = (rank[0], -depth)
            rank[0] += 1
            _place(node.right, depth + 1)
            G.add_node(node.value)
            for child in (node.left, node.right):
                if child is not None:
                    G.add_edge(node.value, child.value)
        _place(self.root, 0)
        ax = ax or plt.gca()
        nx.draw(G, pos=pos, ax=ax, arrows=True, with_labels=True,
                node_color="C1", node_size=450, font_size=9)
        if title:
            ax.set_title(title)


class AVL(BST):
    """Adelson-Velsky Landis binary search tree data structure class.
    Rebalances after insertion when needed.
    """
    def insert(self, data):
        """Insert a node containing the data into the tree, then rebalance."""
        BST.insert(self, data)
        n = self.find(data)
        while n:
            n = self._rebalance(n).prev

    def remove(*args, **kwargs):
        """Disable remove() to keep the tree in balance."""
        raise NotImplementedError("remove() is disabled for this class")

    def _rebalance(self, n):
        """Rebalance the subtree starting at the specified node."""
        balance = AVL._balance_factor(n)
        if balance == -2:
            if AVL._height(n.left.left) > AVL._height(n.left.right):
                n = self._rotate_left_left(n)
            else:
                n = self._rotate_left_right(n)
        elif balance == 2:
            if AVL._height(n.right.right) > AVL._height(n.right.left):
                n = self._rotate_right_right(n)
            else:
                n = self._rotate_right_left(n)
        return n

    @staticmethod
    def _height(current):
        if current is None:
            return -1
        return 1 + max(AVL._height(current.right), AVL._height(current.left))

    @staticmethod
    def _balance_factor(n):
        return AVL._height(n.right) - AVL._height(n.left)

    def _rotate_left_left(self, n):
        temp = n.left
        n.left = temp.right
        if temp.right:
            temp.right.prev = n
        temp.right = n
        temp.prev = n.prev
        n.prev = temp
        if temp.prev:
            if temp.prev.value > temp.value:
                temp.prev.left = temp
            else:
                temp.prev.right = temp
        if n is self.root:
            self.root = temp
        return temp

    def _rotate_right_right(self, n):
        temp = n.right
        n.right = temp.left
        if temp.left:
            temp.left.prev = n
        temp.left = n
        temp.prev = n.prev
        n.prev = temp
        if temp.prev:
            if temp.prev.value > temp.value:
                temp.prev.left = temp
            else:
                temp.prev.right = temp
        if n is self.root:
            self.root = temp
        return temp

    def _rotate_left_right(self, n):
        temp1 = n.left
        temp2 = temp1.right
        temp1.right = temp2.left
        if temp2.left:
            temp2.left.prev = temp1
        temp2.prev = n
        temp2.left = temp1
        temp1.prev = temp2
        n.left = temp2
        return self._rotate_left_left(n)

    def _rotate_right_left(self, n):
        temp1 = n.right
        temp2 = temp1.left
        temp1.left = temp2.right
        if temp2.right:
            temp2.right.prev = temp1
        temp2.prev = n
        temp2.right = temp1
        temp1.prev = temp2
        n.right = temp2
        return self._rotate_right_right(n)
