
"""
Problem: Ceil in a Sorted Array

Approach:
1. Apply Binary Search on the sorted array.
2. If arr[mid] >= x, store mid as the possible ceil index.
3. Search the left half for a smaller valid ceil.
4. If arr[mid] < x, search the right half.
5. Return -1 if no ceil exists.

Example:
Input: arr = [1, 2, 4, 6, 10, 12], x = 5
Output: 3

Explanation:
Ceil value = 6
Ceil index = 3

Time Complexity: O(log n)
Space Complexity: O(1)
"""

class Solution:
    def findCeil(self, arr, x):
        start = 0
        end = len(arr) - 1
        res = -1

        while start <= end:
            mid = (start + end) // 2

            if arr[mid] >= x:
                res = mid
                end = mid - 1
            else:
                start = mid + 1

        return res
