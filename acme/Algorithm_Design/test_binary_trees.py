"""Unit testing file for binary_trees.py"""

from contextlib import contextmanager

import binary_trees


@contextmanager
def raises(exc_type):
    """Stand-in for pytest.raises."""
    try:
        yield
    except exc_type:
        pass
    else:
        raise AssertionError(f"{exc_type.__name__} was not raised")


def build_the_tree():
    tree_1 = binary_trees.BST()
    for i in [4, 3, 8, 1, 2, 9, 23, 6, 5, 7]:
        tree_1.insert(i)
    return tree_1


def test_dll_insert():
    list1 = binary_trees.DoublyLinkedList()
    list1.insert(0, 0)
    assert list1.__str__() == '[0]', 'failed to insert in an empty list'
    list1.insert(0, 1)
    assert list1.__str__() == '[1, 0]', 'failed to insert at beginning of list'
    list1.insert(2, 2)
    assert list1.__str__() == '[1, 0, 2]', 'failed to insert at end of list'
    list1.insert(2, 3)
    assert list1.__str__() == '[1, 0, 3, 2]', 'failed to insert in middle of list'
    assert list1.head.value == 1, 'failed to track head attribute'
    assert list1.tail.value == 2, 'failed to track tail attribute'
    with raises(IndexError):
        list1.insert(5, 4)
    with raises(IndexError):
        list1.insert(-1, 4)


def test_bst_insert():
    tree1 = build_the_tree()
    assert tree1.root.value == 4, "root inserted incorrectly"
    parent = tree1.root
    assert parent.right.value == 8, "right child of root inserted incorrectly"
    assert parent.left.value == 3, "left child of root inserted incorrectly"
    val1 = parent.left
    assert val1.left.value == 1, "left child with no right child inserted incorrectly"
    assert val1.right is None, "right child of node should be None"
    val2 = parent.right.left
    assert val2.left.value == 5, "left child of node in middle of tree is incorrect"
    assert val2.right.value == 7, "right child of node in middle of tree is incorrect"
    val3 = parent.right.right.right
    assert val3.left is None, "base level of tree should have no left child"
    assert val3.right is None, "base level of tree should have no right child"
    with raises(ValueError):
        tree1.insert(1)
    tree2 = binary_trees.BST()
    tree2.insert(1)
    val4 = tree2.root
    assert val4.left is None
    assert val4.right is None
    assert val4.prev is None


def test_bst_remove():
    #        4
    #      /   \
    #     3     8
    #    /     / \
    #   1     6   9
    #    \   / \   \
    #     2 5   7   23
    with raises(ValueError):
        binary_trees.BST().remove(1)
    with raises(ValueError):
        build_the_tree().remove(100)

    tree = build_the_tree()
    tree.remove(5)                       # leaf, left of its parent
    assert tree.root.right.left.left is None
    tree.remove(23)                      # leaf, right of its parent
    assert tree.root.right.right.right is None

    tree = build_the_tree()
    tree.remove(1)                       # one child (right), left of its parent
    assert tree.root.left.left.value == 2
    assert tree.root.left.left.prev is tree.root.left
    tree.remove(9)                       # one child (right), right of its parent
    assert tree.root.right.right.value == 23
    assert tree.root.right.right.prev is tree.root.right
    tree.remove(3)                       # one child (left), left of its parent
    assert tree.root.left.value == 2 and tree.root.left.prev is tree.root

    tree = build_the_tree()
    tree.remove(8)                       # two children: predecessor 7 replaces it
    assert tree.root.right.value == 7
    assert tree.root.right.left.right is None
    tree.remove(4)                       # root with two children: predecessor 3 moves up
    assert tree.root.value == 3 and tree.root.prev is None
    assert tree.root.left.value == 1
    assert str(tree) == "[3]\n[1, 7]\n[2, 6, 9]\n[5, 23]"

    tree = binary_trees.BST()
    for i in [2, 1]:
        tree.insert(i)
    tree.remove(2)                       # root with one child (left)
    assert tree.root.value == 1 and tree.root.prev is None
    tree.insert(5)
    tree.remove(1)                       # root with one child (right)
    assert tree.root.value == 5 and tree.root.prev is None
    tree.remove(5)                       # root leaf
    assert tree.root is None
    with raises(ValueError):
        tree.remove(5)
