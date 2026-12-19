/**
 * @file doubly_linked_list.hpp
 * @brief Templated doubly linked list with in-place merge sort.
 *
 * Provides a generic DoublyLinkedList<T, Compare> container with:
 *   - O(1) push_back / push_front / pop_back / pop_front
 *   - O(n log n) merge sort that rewires pointers (no value copies/moves)
 *   - Strong exception safety for single-element insertions
 *   - Bidirectional STL-compatible iterators
 *
 * Design notes:
 *   - std::unique_ptr is used for forward links (owning) and raw pointers
 *     for back links (non-owning). This guarantees no cycles and leak-free
 *     destruction without reference counting overhead.
 *   - Merge sort works directly on unique_ptr chains by moving ownership
 *     between links. No nodes are allocated, copied, or moved during the
 *     sort — only pointer relinking occurs.
 *   - clear() and the destructor iteratively unlink nodes to keep stack
 *     depth O(1) regardless of list length.
 */

#ifndef DLL_MERGESORT_DOUBLY_LINKED_LIST_HPP
#define DLL_MERGESORT_DOUBLY_LINKED_LIST_HPP

#include <cstddef>
#include <functional>
#include <initializer_list>
#include <iterator>
#include <memory>
#include <ostream>
#include <type_traits>
#include <utility>

namespace dll_mergesort {

/**
 * @brief A doubly linked list that supports in-place stable merge sort.
 *
 * @tparam T        Element type. Must be move- or copy-constructible.
 * @tparam Compare  Strict weak ordering comparator (default: std::less<T>).
 */
template <typename T, typename Compare = std::less<T>>
class DoublyLinkedList {
private:
    struct Node {
        T value;
        std::unique_ptr<Node> next;  // owns successor
        Node* prev = nullptr;        // non-owning back pointer

        template <typename... Args>
        explicit Node(Args&&... args)
            : value(std::forward<Args>(args)...) {}
    };

    using NodePtr = std::unique_ptr<Node>;

    NodePtr head_;              // owns the first node
    Node* tail_ = nullptr;      // non-owning tail pointer
    std::size_t size_ = 0;
    Compare comp_{};

public:
    // --- Iterator -----------------------------------------------------------

    template <bool IsConst>
    class Iterator {
    public:
        using iterator_category = std::bidirectional_iterator_tag;
        using value_type        = T;
        using difference_type   = std::ptrdiff_t;
        using pointer           = std::conditional_t<IsConst, const T*, T*>;
        using reference         = std::conditional_t<IsConst, const T&, T&>;

    private:
        using NodeRawPtr = std::conditional_t<IsConst, const Node*, Node*>;
        NodeRawPtr node_ = nullptr;
        NodeRawPtr last_ = nullptr;  // cached tail, to decrement end()

        friend class DoublyLinkedList;

        Iterator(NodeRawPtr node, NodeRawPtr last) noexcept
            : node_(node), last_(last) {}

    public:
        Iterator() noexcept = default;

        // Implicit conversion from iterator to const_iterator
        template <bool B, typename = std::enable_if_t<IsConst && !B>>
        Iterator(const Iterator<B>& other) noexcept
            : node_(other.node_), last_(other.last_) {}

        reference operator*() const noexcept { return node_->value; }
        pointer operator->() const noexcept { return &node_->value; }

        Iterator& operator++() noexcept {
            node_ = node_->next.get();
            return *this;
        }
        Iterator operator++(int) noexcept {
            Iterator tmp = *this;
            ++(*this);
            return tmp;
        }

        Iterator& operator--() noexcept {
            node_ = (node_ == nullptr) ? last_ : node_->prev;
            return *this;
        }
        Iterator operator--(int) noexcept {
            Iterator tmp = *this;
            --(*this);
            return tmp;
        }

        friend bool operator==(const Iterator& a, const Iterator& b) noexcept {
            return a.node_ == b.node_;
        }
        friend bool operator!=(const Iterator& a, const Iterator& b) noexcept {
            return a.node_ != b.node_;
        }
    };

    using value_type      = T;
    using size_type       = std::size_t;
    using reference       = T&;
    using const_reference = const T&;
    using iterator        = Iterator<false>;
    using const_iterator  = Iterator<true>;

    // --- Construction / destruction / copy / move ---------------------------

    DoublyLinkedList() = default;

    explicit DoublyLinkedList(Compare comp) : comp_(std::move(comp)) {}

    DoublyLinkedList(std::initializer_list<T> init, Compare comp = Compare{})
        : comp_(std::move(comp)) {
        for (const auto& v : init) push_back(v);
    }

    template <typename InputIt>
    DoublyLinkedList(InputIt first, InputIt last, Compare comp = Compare{})
        : comp_(std::move(comp)) {
        for (; first != last; ++first) push_back(*first);
    }

    DoublyLinkedList(const DoublyLinkedList& other) : comp_(other.comp_) {
        for (const auto& v : other) push_back(v);
    }

    DoublyLinkedList(DoublyLinkedList&& other) noexcept
        : head_(std::move(other.head_)),
          tail_(other.tail_),
          size_(other.size_),
          comp_(std::move(other.comp_)) {
        other.tail_ = nullptr;
        other.size_ = 0;
    }

    DoublyLinkedList& operator=(const DoublyLinkedList& other) {
        if (this != &other) {
            DoublyLinkedList tmp(other);
            swap(tmp);
        }
        return *this;
    }

    DoublyLinkedList& operator=(DoublyLinkedList&& other) noexcept {
        if (this != &other) {
            clear();
            head_ = std::move(other.head_);
            tail_ = other.tail_;
            size_ = other.size_;
            comp_ = std::move(other.comp_);
            other.tail_ = nullptr;
            other.size_ = 0;
        }
        return *this;
    }

    /**
     * Destructor: iteratively release nodes via clear() so deep lists do
     * not trigger recursive unique_ptr destruction and risk stack overflow.
     */
    ~DoublyLinkedList() { clear(); }

    // --- Capacity -----------------------------------------------------------

    [[nodiscard]] bool empty() const noexcept { return size_ == 0; }
    [[nodiscard]] size_type size() const noexcept { return size_; }

    // --- Element access -----------------------------------------------------

    reference front() { return head_->value; }
    const_reference front() const { return head_->value; }
    reference back() { return tail_->value; }
    const_reference back() const { return tail_->value; }

    // --- Iterators ----------------------------------------------------------

    iterator begin() noexcept { return iterator(head_.get(), tail_); }
    iterator end() noexcept { return iterator(nullptr, tail_); }
    const_iterator begin() const noexcept {
        return const_iterator(head_.get(), tail_);
    }
    const_iterator end() const noexcept {
        return const_iterator(nullptr, tail_);
    }
    const_iterator cbegin() const noexcept { return begin(); }
    const_iterator cend() const noexcept { return end(); }

    // --- Modifiers ----------------------------------------------------------

    void clear() noexcept {
        // Iteratively detach nodes to avoid recursive unique_ptr destruction
        // that could blow the stack on very long lists.
        while (head_) {
            NodePtr next = std::move(head_->next);
            head_.reset();
            head_ = std::move(next);
        }
        tail_ = nullptr;
        size_ = 0;
    }

    void push_back(const T& value) { emplace_back(value); }
    void push_back(T&& value) { emplace_back(std::move(value)); }

    void push_front(const T& value) { emplace_front(value); }
    void push_front(T&& value) { emplace_front(std::move(value)); }

    template <typename... Args>
    reference emplace_back(Args&&... args) {
        NodePtr node = std::make_unique<Node>(std::forward<Args>(args)...);
        Node* raw = node.get();
        if (!head_) {
            head_ = std::move(node);
        } else {
            node->prev = tail_;
            tail_->next = std::move(node);
        }
        tail_ = raw;
        ++size_;
        return raw->value;
    }

    template <typename... Args>
    reference emplace_front(Args&&... args) {
        NodePtr node = std::make_unique<Node>(std::forward<Args>(args)...);
        Node* raw = node.get();
        if (!head_) {
            head_ = std::move(node);
            tail_ = raw;
        } else {
            head_->prev = raw;
            node->next = std::move(head_);
            head_ = std::move(node);
        }
        ++size_;
        return raw->value;
    }

    void pop_front() noexcept {
        if (!head_) return;
        head_ = std::move(head_->next);
        if (head_) {
            head_->prev = nullptr;
        } else {
            tail_ = nullptr;
        }
        --size_;
    }

    void pop_back() noexcept {
        if (!tail_) return;
        if (tail_->prev == nullptr) {
            head_.reset();
            tail_ = nullptr;
        } else {
            Node* new_tail = tail_->prev;
            new_tail->next.reset();  // releases old tail
            tail_ = new_tail;
        }
        --size_;
    }

    void swap(DoublyLinkedList& other) noexcept {
        using std::swap;
        swap(head_, other.head_);
        swap(tail_, other.tail_);
        swap(size_, other.size_);
        swap(comp_, other.comp_);
    }

    // --- Sort ---------------------------------------------------------------

    /**
     * @brief Stable in-place merge sort. O(n log n) time, O(log n) stack.
     *
     * Works entirely by rewiring pointers — no nodes are allocated, copied,
     * or moved. After sorting, all prev pointers are refreshed in a single
     * linear pass and tail_ is recomputed.
     */
    void sort() {
        if (size_ < 2) return;
        head_ = merge_sort_(std::move(head_));
        fix_back_links_();
    }

    // --- Convenience: stream print ------------------------------------------

    friend std::ostream& operator<<(std::ostream& os,
                                    const DoublyLinkedList& list) {
        os << '[';
        bool first = true;
        for (const auto& v : list) {
            if (!first) os << ", ";
            os << v;
            first = false;
        }
        os << ']';
        return os;
    }

private:
    // Repair prev links and recompute tail_ in one linear pass. Called once
    // after merge sort finishes, since the merge process rewrites next links
    // but leaves prev links stale.
    void fix_back_links_() noexcept {
        Node* prev = nullptr;
        Node* curr = head_.get();
        while (curr) {
            curr->prev = prev;
            prev = curr;
            curr = curr->next.get();
        }
        tail_ = prev;
    }

    // Split a chain in half using the classic slow/fast pointer technique.
    // Returns ownership of the second half; the first half is terminated in
    // place by moving slow->next out.
    static NodePtr split_(NodePtr& head) noexcept {
        Node* slow = head.get();
        Node* fast = slow->next.get();
        while (fast != nullptr && fast->next != nullptr) {
            slow = slow->next.get();
            fast = fast->next->next.get();
        }
        return std::move(slow->next);  // detach second half
    }

    // Merge two sorted owning chains into a single sorted owning chain.
    // Stable: when values compare equal, elements from `a` precede those
    // from `b`.
    NodePtr merge_(NodePtr a, NodePtr b) {
        NodePtr head;            // eventual head of merged list
        Node* tail = nullptr;    // non-owning cursor to end of `head` chain

        // Detach the current front of `src`, return ownership of it, and
        // advance `src` to its former successor.
        auto pop_front_of = [](NodePtr& src) -> NodePtr {
            NodePtr taken = std::move(src);
            src = std::move(taken->next);
            return taken;  // taken->next is now empty
        };

        auto append = [&](NodePtr node) {
            if (!head) {
                head = std::move(node);
                tail = head.get();
            } else {
                tail->next = std::move(node);
                tail = tail->next.get();
            }
        };

        while (a && b) {
            // Stable: take from `a` when !(b < a), i.e., a <= b.
            if (!comp_(b->value, a->value)) {
                append(pop_front_of(a));
            } else {
                append(pop_front_of(b));
            }
        }

        // Attach the remaining tail in one move (no need to walk it).
        NodePtr rest = a ? std::move(a) : std::move(b);
        if (rest) {
            if (!head) {
                head = std::move(rest);
            } else {
                tail->next = std::move(rest);
            }
        }
        return head;
    }

    // Recursive merge sort on an owning chain. Returns new head ownership.
    // Stack depth is O(log n) thanks to balanced splitting.
    NodePtr merge_sort_(NodePtr head) {
        if (!head || !head->next) return head;
        NodePtr second = split_(head);
        NodePtr left = merge_sort_(std::move(head));
        NodePtr right = merge_sort_(std::move(second));
        return merge_(std::move(left), std::move(right));
    }
};

template <typename T, typename C>
void swap(DoublyLinkedList<T, C>& a, DoublyLinkedList<T, C>& b) noexcept {
    a.swap(b);
}

}  // namespace dll_mergesort

#endif  // DLL_MERGESORT_DOUBLY_LINKED_LIST_HPP
