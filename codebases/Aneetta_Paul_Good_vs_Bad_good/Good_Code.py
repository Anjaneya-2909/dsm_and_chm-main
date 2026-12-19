"""
Doubly Linked List Merge Sort

Creates a doubly linked list from user-provided numbers and sorts it
in ascending order using merge sort.

The input may contain positive numbers, negative numbers, decimals,
and duplicates.
"""


class Node:
    """Represents one node in a doubly linked list."""

    def __init__(self, data):
        self.data = data
        self.previous = None
        self.next = None


class DoublyLinkedList:
    """Doubly linked list with merge sort support."""

    def __init__(self):
        self.head = None

    def append(self, data):
        """Add a new node at the end of the list."""
        new_node = Node(data)

        if self.head is None:
            self.head = new_node
            return

        current = self.head
        while current.next is not None:
            current = current.next

        current.next = new_node
        new_node.previous = current

    def print_list(self):
        """Print all values in the list from head to tail."""
        current = self.head

        while current is not None:
            print(current.data, end=" ")
            current = current.next

        print()

    def split_list(self, head):
        """Split the linked list into two halves."""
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

    def merge_sorted_lists(self, left, right):
        """Merge two sorted linked lists into one sorted list."""
        if left is None:
            return right

        if right is None:
            return left

        if left.data <= right.data:
            left.next = self.merge_sorted_lists(left.next, right)

            if left.next is not None:
                left.next.previous = left

            left.previous = None
            return left

        right.next = self.merge_sorted_lists(left, right.next)

        if right.next is not None:
            right.next.previous = right

        right.previous = None
        return right

    def merge_sort(self, head):
        """Sort the doubly linked list using merge sort."""
        if head is None or head.next is None:
            return head

        second_half = self.split_list(head)

        left = self.merge_sort(head)
        right = self.merge_sort(second_half)

        return self.merge_sorted_lists(left, right)


def get_number_of_elements():
    """Ask the user for a valid number of elements."""
    while True:
        try:
            number_of_elements = int(input("Enter the number of elements: "))

            if number_of_elements <= 0:
                print("Please enter a positive integer.")
            else:
                return number_of_elements

        except ValueError:
            print("Invalid input. Please enter a whole number.")


def get_values(number_of_elements):
    """Ask the user for valid numeric values."""
    while True:
        try:
            input_data = input(
                f"Enter {number_of_elements} numbers separated by spaces: "
            )
            values = list(map(float, input_data.split()))

            if len(values) != number_of_elements:
                print(f"Please enter exactly {number_of_elements} numbers.")
            else:
                return values

        except ValueError:
            print("Invalid input. Please enter numbers only.")


def main():
    linked_list = DoublyLinkedList()

    number_of_elements = get_number_of_elements()
    values = get_values(number_of_elements)

    for value in values:
        linked_list.append(value)

    print("Original list:")
    linked_list.print_list()

    linked_list.head = linked_list.merge_sort(linked_list.head)

    print("Sorted list:")
    linked_list.print_list()


if __name__ == "__main__":
    main()
