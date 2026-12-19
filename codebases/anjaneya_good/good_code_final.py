"""
Double Linked List with Merge Sort - Algorithm Evaluation Project
Input: Numbers -> Double Linked List -> Merge Sort -> Convert to Linked List -> Return
"""

class Node:
    def __init__(self, data):
        self.data = data
        self.next = None
        self.prev = None


class SortedLinkedList:
    """Merge sort on doubly linked list, then convert to linked list."""
    
    def create_doubly_linked_list(self, numbers):
        """
        INPUT: List of numbers
        Creates a doubly linked list from input numbers.
        Returns: head of doubly linked list
        """
        if not numbers:
            return None
        
        head = Node(numbers[0])
        current = head
        
        for num in numbers[1:]:
            new_node = Node(num)
            current.next = new_node
            new_node.prev = current
            current = new_node
        
        return head
    
    def find_middle(self, head):
        """Find middle node using two-pointer technique."""
        if not head or not head.next:
            return head
        
        slow = fast = head
        prev = None
        
        while fast and fast.next:
            prev = slow
            slow = slow.next
            fast = fast.next.next
        
        # Disconnect and return both halves
        if prev:
            prev.next = None
            slow.prev = None
        
        return slow
    
    def merge_sorted_lists(self, left, right):
        """
        DOUBLE LINKED SORT: Merge two sorted doubly linked lists
        Returns: head of merged sorted list
        """
        if not left:
            return right
        if not right:
            return left
        
        merged = None
        current = None
        
        while left and right:
            if left.data <= right.data:
                node = left
                left = left.next
            else:
                node = right
                right = right.next
            
            node.next = None
            node.prev = None
            
            if not merged:
                merged = current = node
            else:
                current.next = node
                node.prev = current
                current = node
        
        remaining = left if left else right
        if remaining:
            if current:
                current.next = remaining
                remaining.prev = current
            else:
                merged = remaining
        
        return merged
    
    def merge_sort_doubly_linked(self, head):
        """
        MERGE SORT: Apply merge sort on doubly linked list
        Returns: head of sorted doubly linked list
        """
        if not head or not head.next:
            return head
        
        mid = self.find_middle(head)
        left_sorted = self.merge_sort_doubly_linked(head)
        right_sorted = self.merge_sort_doubly_linked(mid)
        
        return self.merge_sorted_lists(left_sorted, right_sorted)
    
    def convert_to_linked_list(self, head):
        """
        RETURN: Turn back to linked list (remove prev pointers)
        Converts doubly linked list to singly linked list.
        """
        current = head
        while current:
            current.prev = None
            current = current.next
        return head
    
    def linked_list_to_array(self, head):
        """RETURN: Convert linked list to array for output."""
        result = []
        current = head
        while current:
            result.append(current.data)
            current = current.next
        return result
    
    def sort_numbers(self, numbers):
        """
        Main function: INPUT -> Double Linked List -> Merge Sort -> 
        Linked List -> RETURN
        """
        # Step 1: Create doubly linked list from input
        dll_head = self.create_doubly_linked_list(numbers)
        
        # Step 2: Apply merge sort on doubly linked list
        sorted_dll = self.merge_sort_doubly_linked(dll_head)
        
        # Step 3: Convert back to linked list (singly linked)
        final_list = self.convert_to_linked_list(sorted_dll)
        
        # Step 4: Return as array
        return self.linked_list_to_array(final_list)


# Test and demonstration
if __name__ == "__main__":
    sorter = SortedLinkedList()
    
    # Test Case 1
    print("=" * 60)
    print("Algorithm Evaluation: Double Linked List Merge Sort")
    print("=" * 60)
    
    numbers = [64, 34, 25, 12, 22, 11, 90, 88]
    print(f"\nInput Numbers: {numbers}")
    
    result = sorter.sort_numbers(numbers)
    print(f"Output (Sorted): {result}")
    
    # Test Case 2
    print("\n" + "=" * 60)
    numbers2 = [50, 30, 70, 20, 80, 10]
    print(f"Input Numbers: {numbers2}")
    
    result2 = sorter.sort_numbers(numbers2)
    print(f"Output (Sorted): {result2}")
