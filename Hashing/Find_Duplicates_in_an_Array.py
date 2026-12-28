```python
"""
Problem: Find Duplicates in an Array

Given an array arr[] of size n, containing elements
from 1 to n. Each element appears at most twice.
Return all elements that appear exactly twice.

Example 1:
Input: arr = [2, 3, 1, 2, 3]
Output: [2, 3]

Example 2:
Input: arr = [3, 1, 2]
Output: []

Solution:
"""

class Solution:
    def findDuplicates(self, arr: list[int]) -> list[int]:
        seen = set()
        duplicates = []

        for i in arr:
            if i in seen:
                duplicates.append(i)
            else:
                seen.add(i)

        return duplicates


"""
Time Complexity: O(n) average
Space Complexity: O(n)
"""
```
