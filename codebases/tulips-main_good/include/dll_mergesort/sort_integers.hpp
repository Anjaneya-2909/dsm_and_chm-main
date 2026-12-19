/**
 * @file sort_integers.hpp
 * @brief Convenience API for the user-facing task.
 *
 * Takes a list of integers as input, transforms it into a doubly linked
 * list internally, performs merge sort, and returns the sorted sequence.
 */

#ifndef DLL_MERGESORT_SORT_INTEGERS_HPP
#define DLL_MERGESORT_SORT_INTEGERS_HPP

#include <vector>

#include "dll_mergesort/doubly_linked_list.hpp"

namespace dll_mergesort {

/**
 * @brief Sort a list of integers using a doubly linked list merge sort.
 *
 * @param input  Values to sort.
 * @return       A new vector containing the sorted values (ascending).
 *
 * Complexity: O(n log n) time, O(n) extra space for the linked list.
 */
[[nodiscard]] std::vector<int> sort_integers(const std::vector<int>& input);

/**
 * @brief Build a doubly linked list from a vector of integers.
 * Exposed for users who want to own the list rather than get a vector back.
 */
[[nodiscard]] DoublyLinkedList<int> make_list(const std::vector<int>& input);

/**
 * @brief Flatten a doubly linked list of integers into a vector.
 */
[[nodiscard]] std::vector<int> to_vector(const DoublyLinkedList<int>& list);

}  // namespace dll_mergesort

#endif  // DLL_MERGESORT_SORT_INTEGERS_HPP
