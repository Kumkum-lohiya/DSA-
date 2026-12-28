```python
"""
Problem: Count Frequencies of Array Elements

Given an array arr[] containing elements in the range
1 to n, count the frequency of each element.

Return a frequency array where the index represents
the element value minus one.

Example 1:
Input: arr = [2, 3, 2, 3, 5]
Output: [0, 2, 2, 0, 1]

Example 2:
Input: arr = [1, 2, 3, 4, 5]
Output: [1, 1, 1, 1, 1]

Solution:
"""

class Solution:
    def frequencyCount(self, arr):
        n = len(arr)
        freq = [0] * n

        for i in arr:
            freq[i - 1] += 1

        return freq


"""
Time Complexity: O(n)
Auxiliary Space Complexity: O(n)
"""
```
