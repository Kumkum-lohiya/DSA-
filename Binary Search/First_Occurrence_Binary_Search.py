
"""
Problem: First Occurrence of an Element using Binary Search

Given a sorted array and a target k, find the first
occurrence (smallest index) of k.
Return -1 if the element is not present.

Example:
Input:
arr = [1, 2, 2, 2, 3, 4]
k = 2

Output: 1

Approach:
1. Apply iterative binary search using a while loop.
2. If the middle element equals k, store its index.
3. Continue searching in the left half.
4. Return the first occurrence found.

Time Complexity: O(log n)
Space Complexity: O(1)
"""

class Solution:
    def firstSearch(self, arr: list[int], k: int) -> int:
        n = len(arr)
        start = 0
        end = n - 1
        ans = -1

        while start <= end:
            mid = (start + end) // 2

            if arr[mid] == k:
                ans = mid
                end = mid - 1
            elif arr[mid] < k:
                start = mid + 1
            else:
                end = mid - 1

        return ans
