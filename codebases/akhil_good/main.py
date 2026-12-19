from doublylinkedlist import DoublyLinkedList
from mergesort import MergeSort


class Node:
    """A single box in the chain."""

    def __init__(self, data):
        self.data = data
        self.next = None
        self.prev = None


numbers = [2, 4, 7, 9, 3, 1, 6, 0, 8, 5]

if __name__ == "__main__":
    dll = DoublyLinkedList(Node)
    dll.convert(numbers)

    print("Original:")
    dll.display()

    sorter = MergeSort()
    dll.head = sorter.merge_sort(dll.head)

    print("Sorted:")
    dll.display()