class DoublyLinkedList:
    """Manages the doubly linked list chain."""

    def __init__(self, node_class):
        self.head = None
        self.Node = node_class  # Node passed in from main

    def convert(self, numbers):
        """Build the chain from a plain Python list."""
        for number in numbers:
            new_node = self.Node(number)
            if self.head is None:
                self.head = new_node
            else:
                current = self.head
                while current.next:
                    current = current.next
                current.next = new_node
                new_node.prev = current

    def display(self):
        """Print the chain from head to tail."""
        current = self.head
        elements = []
        while current:
            elements.append(str(current.data))
            current = current.next
        print(" -> ".join(elements))