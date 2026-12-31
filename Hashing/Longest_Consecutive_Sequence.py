```python
"""
Problem: Longest Consecutive Sequence

Given an array of positive integers, find the length
of the longest subsequence that contains consecutive integers.

Example 1:
Input: arr = [2, 6, 1, 9, 4, 5, 3]
Output: 6

Example 2:
Input: arr = [1, 9, 3, 10, 4, 20, 2]
Output: 4

Solution:
"""

class Solution:
    def longestConsecutive(self, arr: list[int]) -> int:
        num_set = set(arr)
        longest = 0

        for i in num_set:
            if i - 1 not in num_set:
                current = i
                count = 1

                while current + 1 in num_set:
                    count += 1
                    current += 1

                longest = max(longest, count)

        return longest


"""
Time Complexity: O(n) average
Space Complexity: O(n)
"""
```
