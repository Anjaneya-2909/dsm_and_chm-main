# GoodAlgo.py

class Node:
    def __init__(self, value):
        self.value = value
        self.prev = None
        self.next = None


class DoublyLinkedList:
    def __init__(self):
        self.head = None

    def append(self, value):
        new = Node(value)
        if not self.head:
            self.head = new
            return
        curr = self.head
        while curr.next:
            curr = curr.next
        curr.next = new
        new.prev = curr

    # Merge Sort Helpers

    def _split(self, head):
        slow = head
        fast = head

        while fast and fast.next:
            fast = fast.next.next 
            if fast:
                slow = slow.next

        second = slow.next
        slow.next = None
        if second:
            second.prev = None

        return head, second

    def _merge(self, a, b):
        if not a:
            return b
        if not b:
            return a

        if a.value <= b.value:
            a.next = self._merge(a.next, b)
            if a.next:
                a.next.prev = a
            a.prev = None
            return a
        else:
            b.next = self._merge(a, b.next)
            if b.next:
                b.next.prev = b
            b.prev = None
            return b

    def _merge_sort(self, head):
        if not head or not head.next:
            return head

        first, second = self._split(head)
        first = self._merge_sort(first)
        second = self._merge_sort(second)

        return self._merge(first, second)

    def sort(self):
        self.head = self._merge_sort(self.head)

    def to_list(self):
        result = []
        curr = self.head
        while curr:
            result.append(curr.value)
            curr = curr.next
        return result


def run_good_algo(numbers):
    dll = DoublyLinkedList()
    for n in numbers:
        dll.append(n)

    dll.sort()
    return dll.to_list()
