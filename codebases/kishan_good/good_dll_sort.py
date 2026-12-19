"""Good implementation: clean, validated, and maintainable."""


class Node:
    """Represents one node in a doubly linked list."""

    def __init__(self, value):
        self.value = value
        self.previous = None
        self.next = None


class DoublyLinkedList:
    """Doubly linked list with append/convert helpers."""

    def __init__(self):
        self.head = None
        self.tail = None

    def append(self, value):
        new_node = Node(value)

        if self.head is None:
            self.head = new_node
            self.tail = new_node
            return

        self.tail.next = new_node
        new_node.previous = self.tail
        self.tail = new_node

    @classmethod
    def from_list(cls, numbers):
        if not isinstance(numbers, list):
            raise TypeError("Input must be a list of numbers.")

        linked_list = cls()
        for number in numbers:
            if isinstance(number, bool) or not isinstance(number, (int, float)):
                raise ValueError("All items must be numbers.")
            linked_list.append(number)
        return linked_list

    def to_list(self):
        values = []
        current = self.head
        while current is not None:
            values.append(current.value)
            current = current.next
        return values


class GoodLinkedListSorter:
    """
    Class-based API:
      - takes list input
      - converts to doubly linked list
      - performs merge sort
      - returns sorted list
    """

    def __init__(self, numbers):
        self.linked_list = DoublyLinkedList.from_list(numbers)

    def sort(self):
        self.linked_list.head = self._merge_sort(self.linked_list.head)
        self._refresh_tail()
        return self.linked_list.to_list()

    def _merge_sort(self, head):
        if head is None or head.next is None:
            return head

        second_half = self._split_list(head)
        left_sorted = self._merge_sort(head)
        right_sorted = self._merge_sort(second_half)
        return self._merge_sorted_lists(left_sorted, right_sorted)

    def _split_list(self, head):
        slow = head
        fast = head

        while fast.next is not None and fast.next.next is not None:
            slow = slow.next
            fast = fast.next.next

        second_half = slow.next
        slow.next = None
        if second_half is not None:
            second_half.previous = None
        return second_half

    def _merge_sorted_lists(self, left, right):
        if left is None:
            return right
        if right is None:
            return left

        if left.value <= right.value:
            left.next = self._merge_sorted_lists(left.next, right)
            if left.next is not None:
                left.next.previous = left
            left.previous = None
            return left

        right.next = self._merge_sorted_lists(left, right.next)
        if right.next is not None:
            right.next.previous = right
        right.previous = None
        return right

    def _refresh_tail(self):
        current = self.linked_list.head
        self.linked_list.tail = None
        while current is not None:
            self.linked_list.tail = current
            current = current.next


def sort_numbers(numbers):
    """Backwards-compatible function wrapper."""
    return GoodLinkedListSorter(numbers).sort()
