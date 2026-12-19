from linked_list import DoublyLinkedList


class GoodMergeSort:
    def sort(self, linked_list):
        linked_list.head = self._merge_sort(linked_list.head)
        return linked_list

    def _merge_sort(self, head):
        if head is None or head.next is None:
            return head

        left_half, right_half = self._split(head)

        sorted_left = self._merge_sort(left_half)
        sorted_right = self._merge_sort(right_half)

        return self._merge(sorted_left, sorted_right)

    def _split(self, head):
        slow = head
        fast = head

        while fast.next is not None and fast.next.next is not None:
            slow = slow.next
            fast = fast.next.next

        right_half = slow.next
        slow.next = None

        if right_half is not None:
            right_half.prev = None

        return head, right_half

    def _merge(self, left, right):
        if left is None:
            return right

        if right is None:
            return left

        if left.value <= right.value:
            left.next = self._merge(left.next, right)

            if left.next is not None:
                left.next.prev = left

            left.prev = None
            return left

        right.next = self._merge(left, right.next)

        if right.next is not None:
            right.next.prev = right

        right.prev = None
        return right