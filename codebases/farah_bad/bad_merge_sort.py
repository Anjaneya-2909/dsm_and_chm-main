from linked_list import DoublyLinkedList


class BadMergeSort:
    def sort(self, linked_list):
        # This method still sorts the linked list correctly.
        # But the code quality is intentionally bad.
        # It converts the linked list into a normal Python list,
        # sorts it using messy merge sort functions,
        # then converts it back into a doubly linked list.

        x = linked_list.to_list()

        # Calling badly named merge sort function
        y = self.m(x)

        # Rebuilding the linked list after sorting
        new_linked_list = DoublyLinkedList.from_list(y)

        return new_linked_list

    def m(self, a):
        # Bad name: "m" does not clearly explain that this is merge sort.

        if len(a) <= 1:
            return a

        # Splitting the list into two parts
        middle = len(a) // 2

        l = a[:middle]   # Bad variable name: l means left
        r = a[middle:]   # Bad variable name: r means right

        # Recursively sorting both halves
        l = self.m(l)
        r = self.m(r)

        # Merging the sorted halves
        return self.z(l, r)

    def z(self, l, r):
        # Bad name: "z" does not explain that this function merges two sorted lists.

        result = []
        i = 0
        j = 0

        # Compare values from both lists and add the smaller one first
        while i < len(l) and j < len(r):
            if l[i] < r[j]:
                result.append(l[i])
                i = i + 1
            else:
                result.append(r[j])
                j = j + 1

        # Add remaining values from left list
        while i < len(l):
            result.append(l[i])
            i = i + 1

        # Add remaining values from right list
        while j < len(r):
            result.append(r[j])
            j = j + 1

        return result