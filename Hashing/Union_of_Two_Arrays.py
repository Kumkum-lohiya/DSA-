```python
"""
Problem: Union of Two Arrays

Given two arrays a[] and b[], find the union of both
arrays. The union contains all distinct elements
present in either array.

Example 1:
Input:
a = [1, 2, 3, 4, 5]
b = [1, 2, 3]
Output: [1, 2, 3, 4, 5]

Example 2:
Input:
a = [85, 25, 1, 32, 54, 6]
b = [85, 2]
Output: [1, 2, 6, 25, 32, 54, 85]

Solution:
"""

class Solution:
    def findUnion(self, a, b):
        arr = set()

        for i in a:
            arr.add(i)

        for i in b:
            arr.add(i)

        return list(arr)


"""
Time Complexity: O(n + m) average
Auxiliary Space Complexity: O(n + m)
"""
```
