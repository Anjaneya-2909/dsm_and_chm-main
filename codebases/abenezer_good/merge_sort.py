from typing import Optional


class _Node:
    __slots__ = ("value", "prev", "next")

    def __init__(self, value: int) -> None:
        self.value: int | float = value
        self.prev: Optional[_Node] = None
        self.next: Optional[_Node] = None


class MergeSort:

    def __init__(self, values: list[int | float]) -> None:
        """
        Args:
            values: A Python list of numbers (int or float) to be sorted.

        Raises:
            TypeError:  If `values` is not a list.
            ValueError: If any element is not a number.
        """
        if not isinstance(values, list):
            raise TypeError(
                f"Expected a list, got {type(values).__name__!r}."
            )
        for index, element in enumerate(values):
            if not isinstance(element, (int, float)):
                raise ValueError(
                    f"All elements must be numbers. "
                    f"Found {type(element).__name__!r} at index {index}."
                )

        self._head: Optional[_Node] = self._build_doubly_linked_list(values)
        self._length: int = len(values)

    def merge_sort(self) -> list[int | float]:
        """
        Returns:
            A new Python list of integers in ascending order.
            Returns [] if the original input was empty.
        """
        if self._head is None or self._head.next is None:
            return self._collect_values()

        sublist_size = 1
        while sublist_size < self._length:
            self._head = self._run_one_pass(self._head, sublist_size)
            sublist_size *= 2

        return self._collect_values()

    def _build_doubly_linked_list(
        self, values: list[int | float]
    ) -> Optional[_Node]:
        """
        Args:
            values: A Python list of numbers.

        Returns:
            Head _Node of the doubly linked list, or None if `values` is empty.
        """
        if not values:
            return None

        head = _Node(values[0])
        current_node = head
        for value in values[1:]:
            new_node = _Node(value)
            current_node.next = new_node
            new_node.prev = current_node
            current_node = new_node

        return head

    def _run_one_pass(
        self, head: Optional[_Node], sublist_size: int
    ) -> Optional[_Node]:
        """
        Args:
            head:         Head of the list to process this pass.
            sublist_size: Length of each sorted run entering this pass.

        Returns:
            Head of the re-linked list after one pass.
        """
        result_head: Optional[_Node] = None
        result_tail: Optional[_Node] = None
        current_node = head

        while current_node is not None:
            left_head, current_node = self._take_sublist(
                current_node, sublist_size
            )
            right_head, current_node = self._take_sublist(
                current_node, sublist_size
            )

            merged_head, merged_tail = self._merge_two_sorted_sublists(
                left_head, right_head
            )

            if result_head is None:
                result_head = merged_head
            else:
                # Attach the merged sublist to the end of the result so far.
                result_tail.next = merged_head       # type: ignore[union-attr]
                merged_head.prev = result_tail       # type: ignore[union-attr]

            result_tail = merged_tail

        return result_head

    @staticmethod
    def _take_sublist(
        head: Optional[_Node], size: int
    ) -> tuple[Optional[_Node], Optional[_Node]]:
        """
        Args:
            head: The node at which to start detaching.
            size: Maximum number of nodes to include in the sublist.

        Returns:
            (sublist_head, remainder_head): sublist_head is the detached
            sublist of at most `size` nodes; remainder_head is what follows,
            or None if nothing remains.
        """
        if head is None:
            return None, None

        current_node = head
        for _ in range(size - 1):
            if current_node.next is None:
                break
            current_node = current_node.next

        remainder_head = current_node.next
        current_node.next = None
        if remainder_head is not None:
            remainder_head.prev = None

        return head, remainder_head

    @staticmethod
    def _merge_two_sorted_sublists(
        left: Optional[_Node],
        right: Optional[_Node],
    ) -> tuple[Optional[_Node], Optional[_Node]]:
        """
        Args:
            left:  Head of the first sorted sublist  (may be None).
            right: Head of the second sorted sublist (may be None).

        Returns:
            (merged_head, merged_tail) of the combined sorted sublist.
        """
        sentinel = _Node(0)
        tail = sentinel

        while left is not None and right is not None:
            if left.value <= right.value:
                chosen_node = left
                left = left.next
            else:
                chosen_node = right
                right = right.next

            # Fully detach from old neighbors before relinking.
            chosen_node.prev = None
            chosen_node.next = None

            tail.next = chosen_node
            chosen_node.prev = tail
            tail = chosen_node

        # One sublist is exhausted; attach all remaining nodes of the other.
        remaining = left if left is not None else right
        if remaining is not None:
            tail.next = remaining
            remaining.prev = tail
            while tail.next is not None:
                tail = tail.next

        merged_head = sentinel.next
        if merged_head is not None:
            merged_head.prev = None  # Sever the sentinel link.

        return merged_head, tail

    def _collect_values(self) -> list[int | float]:
        """
        Returns:
            All node values as a Python list, from head to tail.
        """
        result: list[int | float] = []
        current_node = self._head
        while current_node is not None:
            result.append(current_node.value)
            next_node = current_node.next
            current_node.prev = None  # break the reference cycle
            current_node.next = None  # break the reference cycle
            current_node = next_node
        self._head = None
        return result