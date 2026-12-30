```python
"""
Problem: Intersection of Two Arrays

Given two arrays a and b, find all distinct elements
that are present in both arrays.

Example 1:
Input:
a = [1, 2, 2, 3, 4]
b = [2, 2, 4, 6]

Output: [2, 4]

Example 2:
Input:
a = [1, 2, 3]
b = [4, 5, 6]

Output: []

Solution:
"""

class Solution:
    def intersect(self, a, b):
        b_set = set(b)
        arr = set()

        for i in a:
            if i in b_set:
                arr.add(i)

        num = list(arr)
        return num


"""
Time Complexity: O(n + m) average
Space Complexity: O(m + k)
"""
```
