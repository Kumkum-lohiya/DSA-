```python
"""
Problem: Subarray Sum Equals K

Given an array of integers arr and an integer k,
find the total number of continuous subarrays
whose sum is exactly equal to k.

Example 1:
Input:
arr = [1, 1, 1]
k = 2

Output: 2

Example 2:
Input:
arr = [1, 2, 3]
k = 3

Output: 2

Solution:
"""

class Solution:
    def cntSubarrays(self, arr, k):
        current_sum = 0
        count = 0
        prefix = {0: 1}

        for i in arr:
            current_sum += i

            req = current_sum - k

            if req in prefix:
                count += prefix[req]

            if current_sum in prefix:
                prefix[current_sum] += 1
            else:
                prefix[current_sum] = 1

        return count


"""
Time Complexity: O(n) average
Space Complexity: O(n)
"""
```
