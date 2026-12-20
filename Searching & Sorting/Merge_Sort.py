
"""
Question: Merge Sort

Problem Statement:
Given an array of integers, sort the array in ascending
order using the Merge Sort algorithm.

Example:
Input:
arr = [4, 2, 5, 1, 3]

Output:
[1, 2, 3, 4, 5]

Approach:
1. Divide the array into two halves.
2. Recursively sort both halves.
3. Merge the two sorted halves.
4. Repeat until the complete array is sorted.

Time Complexity: O(n log n)
Auxiliary Space Complexity: O(n)
"""

class Solution:
    def mergeSort(self, arr, l, r):
        if l >= r:
            return

        mid = (l + r) // 2

        self.mergeSort(arr, l, mid)
        self.mergeSort(arr, mid + 1, r)

        self.merge(arr, l, mid, r)

    def merge(self, arr, l, mid, r):
        left = arr[l:mid + 1]
        right = arr[mid + 1:r + 1]

        i = j = 0
        k = l

        while i < len(left) and j < len(right):
            if left[i] <= right[j]:
                arr[k] = left[i]
                i += 1
            else:
                arr[k] = right[j]
                j += 1
            k += 1

        while i < len(left):
            arr[k] = left[i]
            i += 1
            k += 1

        while j < len(right):
            arr[k] = right[j]
            j += 1
            k += 1
