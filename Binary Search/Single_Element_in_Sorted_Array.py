
"""
Problem: Find the Single Element in a Sorted Array

Approach:
Iterative Binary Search

Every element appears exactly twice except one element.
Find the element that appears only once.

Example:
arr = [1, 1, 2, 3, 3, 4, 4]
Output: 2

Time Complexity: O(log n)
Space Complexity: O(1)
"""

class Solution:
    def single(self, arr):
        start = 0
        end = len(arr) - 1

        while start < end:
            mid = (start + end) // 2

            if mid % 2 == 0:
                if arr[mid] == arr[mid + 1]:
                    start = mid + 2
                else:
                    end = mid
            else:
                if arr[mid] == arr[mid - 1]:
                    start = mid + 1
                else:
                    end = mid - 1

        return arr[start]
