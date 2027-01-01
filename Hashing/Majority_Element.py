```python
"""
Problem: Majority Element

Given an array arr of size n, find the element
that appears more than n/2 times.

If no such element exists, return -1.

Example 1:
Input: arr = [3, 1, 3, 3, 2]
Output: 3

Example 2:
Input: arr = [2, 2, 1, 1, 2, 2, 2]
Output: 2

Solution:
"""

class Solution:
    def majorityElement(self, arr: list[int]) -> int:
        num = {}
        n = len(arr)

        for i in arr:
            if i not in num:
                num[i] = 1
            else:
                num[i] += 1

            if num[i] > n // 2:
                return i

        return -1


"""
Time Complexity: O(n)
Space Complexity: O(n)
"""
```
