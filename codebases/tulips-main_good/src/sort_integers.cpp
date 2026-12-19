#include "dll_mergesort/sort_integers.hpp"

namespace dll_mergesort {

DoublyLinkedList<int> make_list(const std::vector<int>& input) {
    DoublyLinkedList<int> list;
    for (int v : input) list.push_back(v);
    return list;
}

std::vector<int> to_vector(const DoublyLinkedList<int>& list) {
    std::vector<int> out;
    out.reserve(list.size());
    for (int v : list) out.push_back(v);
    return out;
}

std::vector<int> sort_integers(const std::vector<int>& input) {
    DoublyLinkedList<int> list = make_list(input);
    list.sort();
    return to_vector(list);
}

}  // namespace dll_mergesort
