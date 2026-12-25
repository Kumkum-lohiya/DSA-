
"""
Problem: Find Peak Element

Approach:
Iterative Binary Search

A peak element is greater than its adjacent elements.
Return the index of any peak element.

Example:
arr = [1, 2, 3, 1]
Output: 2

Time Complexity: O(log n)
Space Complexity: O(1)
"""

class Solution:
    def peakElement(self, arr: list[int]) -> int:

        n = len(arr)
        start = 0
        end = n - 1

        while start < end:
            mid = (start + end) // 2

            if arr[mid] < arr[mid + 1]:
                start = mid + 1
            else:
                end = mid

        return start
