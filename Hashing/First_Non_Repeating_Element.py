```python
"""
Problem: First Non-Repeating Element

Given an array arr of integers, find the first element
that appears exactly once in the array.

If no non-repeating element exists, return 0.

Example 1:
Input: arr = [-1, 2, -1, 3, 2]
Output: 3

Example 2:
Input: arr = [1, 1, 1]
Output: 0

Solution:
"""

class Solution:
    def firstNonRepeating(self, arr):
        freq = {}

        # Count frequency of each element
        for i in arr:
            if i in freq:
                freq[i] += 1
            else:
                freq[i] = 1

        # Find the first non-repeating element
        for i in arr:
            if freq[i] == 1:
                return i

        return 0


"""
Time Complexity: O(n)
Auxiliary Space: O(n)
"""
```
