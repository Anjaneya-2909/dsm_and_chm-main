class MergeSort:
    """Handles merge sort logic for a doubly linked list."""

    def find_middle(self, head):
        """Find the middle node using slow/fast pointers."""
        slow = head
        fast = head.next
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
        return slow

    def merge(self, left, right):
        """Merge two sorted halves into one sorted chain."""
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
        """Recursively split and merge to sort the chain."""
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