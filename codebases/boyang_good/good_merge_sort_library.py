"""
good_merge_sort_library.py

A small, readable merge sort library.

This library provides a clear and reusable implementation of merge sort.
It avoids modifying the input list and returns a new sorted list.
"""

from typing import List, TypeVar

T = TypeVar("T")


def merge_sort(elements: List[T]) -> List[T]:
    """
    Sort a list of comparable elements using merge sort.

    Parameters:
        elements: A list of comparable elements.

    Returns:
        A new list containing the sorted elements.
    """
    if len(elements) <= 1:
        return elements.copy()

    middle_index = len(elements) // 2
    left_half = elements[:middle_index]
    right_half = elements[middle_index:]

    sorted_left = merge_sort(left_half)
    sorted_right = merge_sort(right_half)

    return merge(sorted_left, sorted_right)


def merge(left: List[T], right: List[T]) -> List[T]:
    """
    Merge two already sorted lists into one sorted list.

    Parameters:
        left: A sorted list.
        right: Another sorted list.

    Returns:
        A new sorted list containing all elements from left and right.
    """
    merged_result = []
    left_index = 0
    right_index = 0

    while left_index < len(left) and right_index < len(right):
        if left[left_index] <= right[right_index]:
            merged_result.append(left[left_index])
            left_index += 1
        else:
            merged_result.append(right[right_index])
            right_index += 1

    merged_result.extend(left[left_index:])
    merged_result.extend(right[right_index:])

    return merged_result


if __name__ == "__main__":
    numbers = [38, 27, 43, 3, 9, 82, 10]
    print("Original list:", numbers)
    print("Sorted list:", merge_sort(numbers))