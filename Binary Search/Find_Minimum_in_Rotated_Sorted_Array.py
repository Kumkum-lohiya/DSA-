
"""
Problem: Find Minimum in Rotated Sorted Array

Approach:
1. Apply Binary Search.
2. If the current search space is already sorted,
   arr[start] is the minimum.
3. If arr[mid] > arr[end], minimum lies on the right.
4. Otherwise, minimum lies at mid or on the left.

Example:
Input: arr = [4, 5, 6, 1, 2, 3]
Output: 1

Time Complexity: O(log n)
Space Complexity: O(1)
"""

class Solution:
    def findMin(self, arr):
        start = 0
        end = len(arr) - 1

        while start <= end:
            if arr[start] <= arr[end]:
                return arr[start]

            mid = (start + end) // 2

            if arr[mid] > arr[end]:
                start = mid + 1
            else:
                end = mid

        return -1

"""
Problem: Find Minimum in Rotated Sorted Array

Approach:
1. Apply Binary Search.
2. If the current search space is already sorted,
   arr[start] is the minimum.
3. If arr[mid] > arr[end], minimum lies on the right.
4. Otherwise, minimum lies at mid or on the left.

Example:
Input: arr = [4, 5, 6, 1, 2, 3]
Output: 1

Time Complexity: O(log n)
Space Complexity: O(1)
"""

class Solution:
    def findMin(self, arr):
        start = 0
        end = len(arr) - 1

        while start <= end:
            if arr[start] <= arr[end]:
                return arr[start]

            mid = (start + end) // 2

            if arr[mid] > arr[end]:
                start = mid + 1
            else:
                end = mid

        return -1
