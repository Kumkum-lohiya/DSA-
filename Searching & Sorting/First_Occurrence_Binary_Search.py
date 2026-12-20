
"""
Question: First Occurrence of an Element

Problem Statement:
Given a sorted array containing duplicate elements
and an integer k, find the first occurrence of k.
If k is not present, return -1.

Example:
Input:
arr = [1, 2, 2, 2, 3, 4]
k = 2

Output:
1

Explanation:
The element 2 occurs at indices 1, 2 and 3.
Its first occurrence is at index 1.

Approach:
1. Initialize start and end pointers.
2. Apply Binary Search.
3. If the middle element equals k:
   - Store its index in ans.
   - Continue searching in the left half.
4. Return ans after completing the search.

Time Complexity: O(log n)
Space Complexity: O(1)
"""

class Solution:
    def firstSearch(self, arr: list[int], k: int) -> int:
        start = 0
        end = len(arr) - 1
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
