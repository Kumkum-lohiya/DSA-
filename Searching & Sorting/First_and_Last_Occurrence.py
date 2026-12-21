
"""
Question: First and Last Occurrence of an Element

Problem Statement:
Given a sorted array containing duplicate elements
and an integer x, find the first and last occurrences
of x in the array.

If x is not present, return [-1, -1].

Example:
Input:
arr = [1, 2, 2, 2, 3, 4]
x = 2

Output:
[1, 3]

Explanation:
The element 2 occurs at indices 1, 2 and 3.
First occurrence = 1
Last occurrence = 3

Approach:
1. Use Binary Search to find the first occurrence.
2. When the element is found, store its index
   and continue searching in the left half.
3. Use another Binary Search to find the last occurrence.
4. When the element is found, store its index
   and continue searching in the right half.

Time Complexity: O(log n)
Space Complexity: O(1)
"""

class Solution:
    def FirstOccurence(self, arr, x):
        n = len(arr)
        start = 0
        end = n - 1
        ans = -1

        while start <= end:
            mid = (start + end) // 2

            if arr[mid] == x:
                end = mid - 1
                ans = mid
            elif arr[mid] < x:
                start = mid + 1
            else:
                end = mid - 1

        return ans

    def LastOccurence(self, arr, x):
        n = len(arr)
        start = 0
        end = n - 1
        ans = -1

        while start <= end:
            mid = (start + end) // 2

            if arr[mid] == x:
                start = mid + 1
                ans = mid
            elif arr[mid] < x:
                start = mid + 1
            else:
                end = mid - 1

        return ans

    def find(self, arr: list[int], x: int) -> list[int]:
        first = self.FirstOccurence(arr, x)
        last = self.LastOccurence(arr, x)

        return [first, last]
