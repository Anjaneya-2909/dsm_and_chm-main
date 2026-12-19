numbers = [2, 4, 7, 9, 3, 1, 6, 0, 8, 5]


class Node:
    def __init__(self, data):
        self.data = data
        self.next = None
        self.prev = None


class DoublyLinkedList:
    def __init__(self):
        self.head = None

    def convert(self, numbers):
        for number in numbers:
            new_node = Node(number)
            if self.head is None:
                self.head = new_node
            else:
                current = self.head
                while current.next:
                    current = current.next
                current.next = new_node
                new_node.prev = current

    # sorting logic crammed inside the linked list class — wrong place
    def find_middle(self, head):
        slow = head
        fast = head.next
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
        return slow

    def merge(self, left, right):
        if left is None:
            return right
        if right is None:
            return left
        if left.data <= right.data:
            left.next = self.merge(left.next, right)
            if left.next:
                left.next.prev = left
            left.prev = None
            return left
        else:
            right.next = self.merge(left, right.next)
            if right.next:
                right.next.prev = right
            right.prev = None
            return right

    def merge_sort(self, head):
        if head is None or head.next is None:
            return head
        middle = self.find_middle(head)
        right_half = middle.next
        middle.next = None
        if right_half:
            right_half.prev = None
        left_sorted = self.merge_sort(head)
        right_sorted = self.merge_sort(right_half)
        return self.merge(left_sorted, right_sorted)

    def sort(self):
        self.head = self.merge_sort(self.head)

    def display(self):
        current = self.head
        elements = []
        while current:
            elements.append(str(current.data))
            current = current.next
        print(" -> ".join(elements))


if __name__ == "__main__":
    dll = DoublyLinkedList()
    dll.convert(numbers)

    print("Original:")
    dll.display()

    dll.sort()

    print("Sorted:")
    dll.display()