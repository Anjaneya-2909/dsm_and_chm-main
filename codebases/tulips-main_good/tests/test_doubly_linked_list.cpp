/**
 * @file test_doubly_linked_list.cpp
 * @brief Test suite for DoublyLinkedList and sort_integers.
 *
 * Uses a minimal zero-dependency test harness so the project builds and
 * tests without external frameworks. Returns non-zero on failure so CTest
 * can report results.
 */

#include <algorithm>
#include <cstdint>
#include <functional>
#include <iostream>
#include <random>
#include <sstream>
#include <string>
#include <vector>

#include "dll_mergesort/doubly_linked_list.hpp"
#include "dll_mergesort/sort_integers.hpp"

namespace {

int g_failures = 0;
int g_checks = 0;

#define CHECK(cond)                                                            \
    do {                                                                       \
        ++g_checks;                                                            \
        if (!(cond)) {                                                         \
            ++g_failures;                                                      \
            std::cerr << "FAIL " << __FILE__ << ':' << __LINE__ << ": "        \
                      << #cond << '\n';                                        \
        }                                                                      \
    } while (0)

#define CHECK_EQ(a, b)                                                         \
    do {                                                                       \
        ++g_checks;                                                            \
        auto _av = (a);                                                        \
        auto _bv = (b);                                                        \
        if (!(_av == _bv)) {                                                   \
            ++g_failures;                                                      \
            std::cerr << "FAIL " << __FILE__ << ':' << __LINE__                \
                      << ": " << #a << " == " << #b << '\n';                   \
        }                                                                      \
    } while (0)

using dll_mergesort::DoublyLinkedList;
using dll_mergesort::sort_integers;

void test_empty_list() {
    DoublyLinkedList<int> list;
    CHECK(list.empty());
    CHECK_EQ(list.size(), 0u);
    list.sort();  // must be a no-op, not crash
    CHECK(list.empty());
}

void test_single_element() {
    DoublyLinkedList<int> list{42};
    CHECK_EQ(list.size(), 1u);
    CHECK_EQ(list.front(), 42);
    CHECK_EQ(list.back(), 42);
    list.sort();
    CHECK_EQ(list.front(), 42);
}

void test_push_back_and_front() {
    DoublyLinkedList<int> list;
    list.push_back(2);
    list.push_back(3);
    list.push_front(1);
    CHECK_EQ(list.size(), 3u);
    CHECK_EQ(list.front(), 1);
    CHECK_EQ(list.back(), 3);

    std::vector<int> collected(list.begin(), list.end());
    CHECK_EQ(collected, (std::vector<int>{1, 2, 3}));
}

void test_pop_operations() {
    DoublyLinkedList<int> list{10, 20, 30};
    list.pop_front();
    CHECK_EQ(list.front(), 20);
    CHECK_EQ(list.size(), 2u);
    list.pop_back();
    CHECK_EQ(list.back(), 20);
    CHECK_EQ(list.size(), 1u);
    list.pop_back();
    CHECK(list.empty());
    // Popping empty must be safe.
    list.pop_back();
    list.pop_front();
    CHECK(list.empty());
}

void test_bidirectional_iteration() {
    DoublyLinkedList<int> list{1, 2, 3, 4};
    auto it = list.end();
    --it;
    CHECK_EQ(*it, 4);
    --it;
    CHECK_EQ(*it, 3);
    ++it;
    CHECK_EQ(*it, 4);
}

void test_sort_already_sorted() {
    DoublyLinkedList<int> list{1, 2, 3, 4, 5};
    list.sort();
    std::vector<int> out(list.begin(), list.end());
    CHECK_EQ(out, (std::vector<int>{1, 2, 3, 4, 5}));
}

void test_sort_reverse() {
    DoublyLinkedList<int> list{5, 4, 3, 2, 1};
    list.sort();
    std::vector<int> out(list.begin(), list.end());
    CHECK_EQ(out, (std::vector<int>{1, 2, 3, 4, 5}));
}

void test_sort_with_duplicates() {
    DoublyLinkedList<int> list{3, 1, 4, 1, 5, 9, 2, 6, 5, 3, 5};
    list.sort();
    std::vector<int> out(list.begin(), list.end());
    CHECK_EQ(out, (std::vector<int>{1, 1, 2, 3, 3, 4, 5, 5, 5, 6, 9}));
}

void test_sort_preserves_size() {
    DoublyLinkedList<int> list{3, 1, 4, 1, 5, 9, 2, 6};
    const auto n = list.size();
    list.sort();
    CHECK_EQ(list.size(), n);
}

void test_sort_back_links_after_sort() {
    // Critical: after sorting, iterating backward from tail must produce
    // the reverse of forward iteration.
    DoublyLinkedList<int> list{7, 3, 9, 1, 8, 4, 2};
    list.sort();

    std::vector<int> fwd(list.begin(), list.end());

    std::vector<int> bwd;
    auto it = list.end();
    for (std::size_t i = 0; i < list.size(); ++i) {
        --it;
        bwd.push_back(*it);
    }
    std::reverse(bwd.begin(), bwd.end());
    CHECK_EQ(fwd, bwd);
}

void test_sort_random_large() {
    std::mt19937 rng(12345);
    std::uniform_int_distribution<int> dist(-1000, 1000);
    constexpr std::size_t kN = 10'000;

    std::vector<int> data(kN);
    for (auto& v : data) v = dist(rng);

    auto sorted = sort_integers(data);

    std::vector<int> expected = data;
    std::sort(expected.begin(), expected.end());
    CHECK_EQ(sorted, expected);
}

void test_sort_stability_via_pairs() {
    // Sort pairs by first key only; equal-key pairs must keep original order.
    using P = std::pair<int, int>;
    auto by_first = [](const P& a, const P& b) { return a.first < b.first; };
    DoublyLinkedList<P, decltype(by_first)> list(by_first);
    list.push_back({1, 0});
    list.push_back({2, 1});
    list.push_back({1, 2});
    list.push_back({2, 3});
    list.push_back({1, 4});
    list.sort();

    std::vector<P> out(list.begin(), list.end());
    // Expected stable order: (1,0),(1,2),(1,4),(2,1),(2,3)
    std::vector<P> expected = {{1, 0}, {1, 2}, {1, 4}, {2, 1}, {2, 3}};
    CHECK(out == expected);
}

void test_custom_comparator_descending() {
    DoublyLinkedList<int, std::greater<int>> list(std::greater<int>{});
    for (int v : {1, 4, 2, 8, 5, 7}) list.push_back(v);
    list.sort();
    std::vector<int> out(list.begin(), list.end());
    CHECK_EQ(out, (std::vector<int>{8, 7, 5, 4, 2, 1}));
}

void test_copy_and_move() {
    DoublyLinkedList<int> a{3, 1, 2};
    DoublyLinkedList<int> b = a;  // copy
    CHECK_EQ(b.size(), a.size());
    b.sort();
    CHECK_EQ(a.front(), 3);  // a untouched
    CHECK_EQ(b.front(), 1);

    DoublyLinkedList<int> c = std::move(b);
    CHECK_EQ(c.size(), 3u);
    CHECK(b.empty());
}

void test_sort_integers_facade() {
    std::vector<int> input{5, 3, -1, 42, 0, 7, 7, 3};
    auto out = sort_integers(input);
    std::vector<int> expected = input;
    std::sort(expected.begin(), expected.end());
    CHECK_EQ(out, expected);
}

void test_stream_operator() {
    DoublyLinkedList<int> list{1, 2, 3};
    std::ostringstream oss;
    oss << list;
    CHECK_EQ(oss.str(), std::string{"[1, 2, 3]"});
}

void test_clear_and_reuse() {
    DoublyLinkedList<int> list{5, 4, 3};
    list.clear();
    CHECK(list.empty());
    list.push_back(10);
    list.push_back(1);
    list.sort();
    CHECK_EQ(list.front(), 1);
    CHECK_EQ(list.back(), 10);
}

}  // namespace

int main() {
    test_empty_list();
    test_single_element();
    test_push_back_and_front();
    test_pop_operations();
    test_bidirectional_iteration();
    test_sort_already_sorted();
    test_sort_reverse();
    test_sort_with_duplicates();
    test_sort_preserves_size();
    test_sort_back_links_after_sort();
    test_sort_random_large();
    test_sort_stability_via_pairs();
    test_custom_comparator_descending();
    test_copy_and_move();
    test_sort_integers_facade();
    test_stream_operator();
    test_clear_and_reuse();

    std::cout << (g_checks - g_failures) << '/' << g_checks
              << " checks passed\n";
    return g_failures == 0 ? 0 : 1;
}
