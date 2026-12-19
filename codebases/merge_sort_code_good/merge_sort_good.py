import time
from testdaten import create_numbers

# This class represents one single element in the double linked list.
# Every node stores one value and also knows the node before and after it.
class Node:
    def __init__(self, value):
        self.value = value
        self.prev = None
        self.next = None


# This class represents the whole double linked list.
# It saves the first node, the last node and the current size of the list.
class DoubleLinkedList:
    def __init__(self):
        self.head = None
        self.tail = None
        self.size = 0

    # This method adds a new value at the end of the list.
    def append(self, value):
        new_node = Node(value)

        # If the list is empty, the new node is both the first and the last node.
        if self.head is None:
            self.head = new_node
            self.tail = new_node
        else:
            # If the list already has elements, the new node is connected after the old tail.
            self.tail.next = new_node
            new_node.prev = self.tail
            self.tail = new_node

        # After adding one node, the size has to increase by one.
        self.size += 1

    # This method adds several values to the list.
    # It simply calls append for every value in the given collection.
    def extend(self, values):
        for value in values:
            self.append(value)

    # This method converts the linked list into a normal Python list.
    # It starts at the head and moves forward until the end is reached.
    def to_list(self):
        values = []
        current = self.head

        while current is not None:
            values.append(current.value)
            current = current.next

        return values

    # This method also converts the linked list into a normal Python list,
    # but this time it starts at the tail and moves backwards.
    def to_list_backward(self):
        values = []
        current = self.tail

        while current is not None:
            values.append(current.value)
            current = current.prev

        return values

    # This method finds the middle node of the list.
    # The slow pointer moves one step at a time.
    # The fast pointer moves two steps at a time.
    # When fast reaches the end, slow is around the middle.
    def find_middle(self, head):
        slow = head
        fast = head

        while fast.next is not None and fast.next.next is not None:
            slow = slow.next
            fast = fast.next.next

        return slow

    # This method splits the list into two smaller lists.
    # It finds the middle and cuts the connection after the middle node.
    def split(self, head):
        middle = self.find_middle(head)
        second_half = middle.next

        # The first half should now end at the middle node.
        middle.next = None

        # The second half should not point back to the first half anymore.
        if second_half is not None:
            second_half.prev = None

        return head, second_half

    # This method merges two already sorted linked lists.
    # It compares the first values of both lists and always takes the smaller one.
    def merge(self, left, right):
        new_head = None
        new_tail = None

        # As long as both lists still have nodes, we compare their values.
        while left is not None and right is not None:
            if left.value <= right.value:
                selected = left
                left = left.next
            else:
                selected = right
                right = right.next

            # The selected node is added to the new sorted list.
            selected.prev = new_tail
            selected.next = None

            # If this is the first selected node, it becomes the new head.
            if new_head is None:
                new_head = selected
            else:
                new_tail.next = selected

            # The selected node is now the last node of the new list.
            new_tail = selected

        # At this point, one of the two lists might still have nodes left.
        # Since the rest is already sorted, it can be added directly.
        rest = left if left is not None else right

        while rest is not None:
            selected = rest
            rest = rest.next

            selected.prev = new_tail
            selected.next = None

            if new_head is None:
                new_head = selected
            else:
                new_tail.next = selected

            new_tail = selected

        return new_head, new_tail

    # This method sorts the nodes by using merge sort.
    # Merge sort works by splitting the list again and again,
    # sorting the small parts, and then merging them back together.
    def merge_sort_nodes(self, head):
        # If the list is empty or only has one node, it is already sorted.
        if head is None or head.next is None:
            return head, head

        # First, the list is split into two halves.
        left, right = self.split(head)

        # Then both halves are sorted recursively.
        left_head, left_tail = self.merge_sort_nodes(left)
        right_head, right_tail = self.merge_sort_nodes(right)

        # Finally, the sorted halves are merged into one sorted list.
        return self.merge(left_head, right_head)

    # This method starts the sorting process for the whole linked list.
    # After sorting, head and tail are updated.
    def sort(self):
        self.head, self.tail = self.merge_sort_nodes(self.head)


# A new double linked list is created.
liste = DoubleLinkedList()

# Some test numbers are created and added to the list.
zahlen = create_numbers(10)
liste.extend(zahlen)

# Here the time is measured before and after sorting.
# This helps to see how long the merge sort needs.
start = time.perf_counter()
liste.sort()
end = time.perf_counter()

print("Gute Version:", end - start)

print("Nach dem Sortieren:")
print(liste.to_list())

# New numbers are added after the list was already sorted once.
neue_zahlen = [10, 4, 6]
liste.extend(neue_zahlen)

print("Nach dem Einfuegen neuer Zahlen:")
print(liste.to_list())

# Since the new numbers may not be in the right order,
# the whole list is sorted again.
liste.sort()

print("Nach erneutem Merge Sort:")
print(liste.to_list())