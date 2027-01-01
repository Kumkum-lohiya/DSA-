```python
"""
Problem: Top K Frequent Elements

Given an array arr and an integer k, find the top k elements
that appear most frequently in the array.

If two elements have the same frequency, the larger element
should come first.

Example 1:
Input: arr = [1, 1, 1, 2, 2, 3], k = 2
Output: [1, 2]

Example 2:
Input: arr = [4, 4, 5, 5, 5, 6], k = 2
Output: [5, 4]

Solution:
"""

class Solution:
    def topKFreq(self, arr, k):
        num = {}

        for i in range(len(arr)):
            if arr[i] not in num:
                num[arr[i]] = 1
            else:
                num[arr[i]] += 1

        sorted_num = sorted(
            num.items(),
            key=lambda x: (x[1], x[0]),
            reverse=True
        )

        result = []

        for i in range(k):
            result.append(sorted_num[i][0])

        return result


"""
Time Complexity: O(n log n)
Space Complexity: O(n)
"""
```
