# dll_mergesort

A small C++17 library that takes a list of integers, stores them in a
**doubly linked list**, performs an **in-place merge sort**, and outputs
the sorted list. The container is a template — `DoublyLinkedList<T, Compare>` —
so any totally-orderable type can be sorted.

## Features

- **Modern C++17** — `std::unique_ptr` owns forward links, raw pointers
  serve as non-owning back links, so the list is automatically leak-free
  and has no reference cycles.
- **Stable merge sort** — `O(n log n)` time, `O(log n)` stack. No nodes
  are allocated, copied, or moved during sorting — only pointer relinking.
- **STL-compatible bidirectional iterators** — works with range-`for`,
  `std::distance`, `std::for_each`, etc.
- **Configurable comparator** — default `std::less<T>`, pass any strict
  weak ordering.
- **Strict warnings** — `-Wall -Wextra -Wpedantic -Wshadow -Wconversion`
  by default; optional `-Werror`, ASan and UBSan.
- **Modern CMake** — target-based, installable, package-config exported
  as `dll_mergesort::dll_mergesort`.

## Project layout

```
dll_mergesort/
├── CMakeLists.txt
├── cmake/
│   └── dll_mergesort-config.cmake.in
├── include/dll_mergesort/
│   ├── doubly_linked_list.hpp   # templated container + merge sort
│   └── sort_integers.hpp        # thin convenience facade
├── src/
│   └── sort_integers.cpp
├── examples/
│   └── demo.cpp
└── tests/
    └── test_doubly_linked_list.cpp
```

## Building

```bash
cmake -S . -B build
cmake --build build --config Release
ctest --test-dir build -C Release --output-on-failure
```

On Visual Studio generators, `CMAKE_BUILD_TYPE` is ignored (multi-config).
Use matching `--config <Cfg>` and `ctest -C <Cfg>` values, for example:

```bash
cmake --build build --config Debug
ctest --test-dir build -C Debug --output-on-failure
```

Run the demo:

```bash
./build/Release/dll_mergesort_demo 5 3 -1 42 0 7 7 3
```

On Windows, use one of these forms instead:

```bat
build\Release\dll_mergesort_demo.exe 5 3 -1 42 0 7 7 3
```

```powershell
.\build\Release\dll_mergesort_demo.exe 5 3 -1 42 0 7 7 3
```

Output:

```
Input:  [5, 3, -1, 42, 0, 7, 7, 3]
Sorted linked list: [-1, 0, 3, 3, 5, 7, 7, 42]
Sorted: [-1, 0, 3, 3, 5, 7, 7, 42]
```

### Useful CMake options

| Option                          | Default | Effect                        |
|---------------------------------|---------|-------------------------------|
| `DLL_MERGESORT_BUILD_TESTS`     | ON      | Build and register tests      |
| `DLL_MERGESORT_BUILD_EXAMPLES`  | ON      | Build demo executable         |
| `DLL_MERGESORT_WARNINGS`        | ON      | Strict warning flags          |
| `DLL_MERGESORT_WERROR`          | OFF     | Warnings as errors            |
| `DLL_MERGESORT_ASAN`            | OFF     | AddressSanitizer (non-MSVC)   |
| `DLL_MERGESORT_UBSAN`           | OFF     | UBSanitizer (non-MSVC)        |

## Short test guide

1. Configure once:

```bash
cmake -S . -B build
```

2. Build the same configuration you want to test:

```bash
cmake --build build --config Debug
```

3. Run tests for that configuration:

```bash
ctest --test-dir build -C Debug --output-on-failure
```

For Release, replace `Debug` with `Release` in both commands.

## Using the library

Minimal integer sort:

```cpp
#include <dll_mergesort/sort_integers.hpp>

auto sorted = dll_mergesort::sort_integers({5, 3, -1, 42, 0});
```

Generic container usage:

```cpp
#include <dll_mergesort/doubly_linked_list.hpp>
#include <string>

dll_mergesort::DoublyLinkedList<std::string> names{"Bob", "Alice", "Carol"};
names.sort();
for (const auto& n : names) std::cout << n << '\n';
```

Descending order via a custom comparator:

```cpp
dll_mergesort::DoublyLinkedList<int, std::greater<int>> list(std::greater<int>{});
for (int v : {1, 4, 2, 8, 5, 7}) list.push_back(v);
list.sort();  // -> [8, 7, 5, 4, 2, 1]
```

### From another CMake project

After `cmake --install build`:

```cmake
find_package(dll_mergesort CONFIG REQUIRED)
target_link_libraries(my_app PRIVATE dll_mergesort::dll_mergesort)
```

## Complexity summary

| Operation              | Time       | Space |
|------------------------|------------|-------|
| `push_back`/`push_front` | O(1)     | O(1)  |
| `pop_back`/`pop_front`   | O(1)     | O(1)  |
| `sort`                   | O(n log n) | O(log n) stack |
| Iteration                | O(n)     | O(1)  |

## Design notes

- Merge sort is chosen over quicksort: guaranteed `O(n log n)` worst
  case, naturally stable, and merges linked nodes by pointer rewiring
  alone — no random access or contiguous memory needed.
- Ownership of nodes flows through `std::unique_ptr` along the forward
  chain. `prev` pointers are non-owning and get refreshed in a single
  pass after sorting, which keeps the sort loop simple and lets the
  destructor rely entirely on unique_ptr.
- `clear()` unlinks nodes iteratively to keep destructor stack usage
  O(1) even for very large lists.
