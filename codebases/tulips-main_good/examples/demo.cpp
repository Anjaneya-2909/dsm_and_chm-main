/**
 * @file demo.cpp
 * @brief Command-line demo of the doubly linked list merge sort.
 *
 * Usage:
 *   ./dll_mergesort_demo                 # uses a built-in sample
 *   ./dll_mergesort_demo 5 3 -1 42 0 7   # sorts the given integers
 */

#include <cstdlib>
#include <iostream>
#include <string>
#include <vector>

#include "dll_mergesort/sort_integers.hpp"

namespace {

std::vector<int> parse_args(int argc, char** argv) {
    std::vector<int> values;
    values.reserve(static_cast<std::size_t>(argc - 1));
    for (int i = 1; i < argc; ++i) {
        values.push_back(std::atoi(argv[i]));
    }
    return values;
}

void print(const std::vector<int>& v) {
    std::cout << '[';
    for (std::size_t i = 0; i < v.size(); ++i) {
        if (i != 0) std::cout << ", ";
        std::cout << v[i];
    }
    std::cout << "]\n";
}

}  // namespace

int main(int argc, char** argv) {
    std::vector<int> input =
        (argc > 1) ? parse_args(argc, argv)
                   : std::vector<int>{38, 27, 43, 3, 9, 82, 10, -5, 0, 27};

    std::cout << "Input:  ";
    print(input);

    // Build, sort, and print the linked list directly (showcases operator<<).
    auto list = dll_mergesort::make_list(input);
    list.sort();
    std::cout << "Sorted linked list: " << list << '\n';

    // Also show the vector-in / vector-out API.
    std::vector<int> sorted = dll_mergesort::sort_integers(input);
    std::cout << "Sorted: ";
    print(sorted);

    return 0;
}
