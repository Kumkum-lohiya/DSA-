
"""
Question: Search in a Rotated Sorted Array

Problem Statement:
Given a sorted array that has been rotated at an
unknown pivot, find the index of a given key.
If the key is not present, return -1.

Example 1:
Input:
arr = [4, 5, 6, 7, 0, 1, 2]
key = 0

Output:
4

Example 2:
Input:
arr = [4, 5, 6, 7, 0, 1, 2]
key = 3

Output:
-1

Approach:
1. Apply Binary Search.
2. Find the middle element.
3. If the middle element equals the key, return its index.
4. Check which half of the array is sorted.
5. Determine whether the key belongs to the sorted half.
6. Update start or end accordingly.
7. Repeat until the key is found or the search space is empty.

Time Complexity: O(log n)
Space Complexity: O(1)
"""

class Solution:
    def search(self, arr, key):
        start = 0
        end = len(arr) - 1

        while start <= end:
            mid = (start + end) // 2

            if arr[mid] == key:
                return mid

            if arr[start] <= arr[mid]:
                if arr[start] <= key < arr[mid]:
                    end = mid - 1
                else:
                    start = mid + 1

            else:
                if arr[mid] < key <= arr[end]:
                    start = mid + 1
                else:
                    end = mid - 1

        return -1
