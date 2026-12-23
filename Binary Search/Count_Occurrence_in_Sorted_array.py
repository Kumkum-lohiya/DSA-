
"""
Problem: Number of Occurrence

Given a sorted array arr and a target value,
find the total number of times the target occurs.

Example:
Input:
arr = [1, 1, 2, 2, 2, 2, 3]
target = 2

Output: 4

Approach:
1. Find the first occurrence using Binary Search.
2. Find the last occurrence using Binary Search.
3. If the target is absent, return 0.
4. Otherwise, calculate:
   count = last - first + 1

Time Complexity: O(log n)
Space Complexity: O(1)
"""

class Solution:
    def FirstOccurrence(self, arr, target):
        n = len(arr)
        start = 0
        end = n - 1
        ans = -1

        while start <= end:
            mid = (start + end) // 2

            if arr[mid] == target:
                end = mid - 1
                ans = mid
            elif arr[mid] < target:
                start = mid + 1
            else:
                end = mid - 1

        return ans

    def LastOccurrence(self, arr, target):
        n = len(arr)
        start = 0
        end = n - 1
        ans = -1

        while start <= end:
            mid = (start + end) // 2

            if arr[mid] == target:
                start = mid + 1
                ans = mid
            elif arr[mid] < target:
                start = mid + 1
            else:
                end = mid - 1

        return ans

    def countFreq(self, arr, target):
        first = self.FirstOccurrence(arr, target)
        last = self.LastOccurrence(arr, target)

        if first == -1:
            return 0

        return last - first + 1
