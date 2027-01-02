```python
"""
Problem: Three Sum

Given an integer array arr, find all unique triplets
such that the sum of the three elements is equal to 0.

All three elements must have different indices.
Duplicate triplets are not allowed.

Example 1:
Input: arr = [-1, 0, 1, 2, -1, -4]
Output: [[-1, -1, 2], [-1, 0, 1]]

Example 2:
Input: arr = [0, 0, 0]
Output: [[0, 0, 0]]

Solution:
"""

class Solution:
    def triplets(self, arr):
        arr.sort()
        res = []
        n = len(arr)

        for i in range(n):

            if i > 0 and arr[i] == arr[i - 1]:
                continue

            left = i + 1
            right = n - 1

            while left < right:
                total = arr[i] + arr[left] + arr[right]

                if total == 0:
                    res.append([arr[i], arr[left], arr[right]])

                    left += 1
                    right -= 1

                    while left < right and arr[left] == arr[left - 1]:
                        left += 1

                    while left < right and arr[right] == arr[right + 1]:
                        right -= 1

                elif total < 0:
                    left += 1

                else:
                    right -= 1

        return res


"""
Time Complexity: O(n^2)
Space Complexity: O(1) auxiliary space, excluding sorting space.
"""
```
