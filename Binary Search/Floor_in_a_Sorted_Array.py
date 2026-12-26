
"""
Problem: Floor in a Sorted Array

Approach:
1. Apply Binary Search on the sorted array.
2. If arr[mid] <= x, store mid as the possible floor index.
3. Search the right half for a larger valid floor.
4. If arr[mid] > x, search the left half.
5. Return -1 if no floor exists.

Example:
Input: arr = [1, 2, 4, 6, 10, 12], x = 5
Output: 2

Explanation:
Floor value = 4
Floor index = 2

Time Complexity: O(log n)
Space Complexity: O(1)
"""

class Solution:
    def findFloor(self, arr: list[int], x: int) -> int:
        start = 0
        end = len(arr) - 1
        res = -1

        while start <= end:
            mid = (start + end) // 2

            if arr[mid] <= x:
                res = mid
                start = mid + 1
            else:
                end = mid - 1

        return res
