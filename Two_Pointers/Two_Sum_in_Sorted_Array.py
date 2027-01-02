```python
"""
Problem: Two Sum in Sorted Array

Given a 1-based indexed integer array arr[] sorted in
non-decreasing order and an integer target, find two
elements whose sum equals the target.

Return their indices in increasing order.
If no pair exists, return [-1, -1].

Example 1:
Input: arr = [2, 7, 11, 15], target = 9
Output: [1, 2]

Example 2:
Input: arr = [1, 3, 4, 6, 8, 11], target = 10
Output: [3, 4]

Solution:
"""

class Solution:
    def twoSum(self, arr, target):
        left = 0
        right = len(arr) - 1

        while left < right:
            total = arr[left] + arr[right]

            if total == target:
                return [left + 1, right + 1]

            elif total > target:
                right -= 1

            else:
                left += 1

        return [-1, -1]


"""
Time Complexity: O(n)
Space Complexity: O(1)
"""
```
