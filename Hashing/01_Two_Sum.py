
"""
Problem: Two Sum

Given an array arr and an integer target, check whether
there exist two distinct elements whose sum is equal
to the target.

Example 1:
Input: arr = [2, 7, 11, 15], target = 9
Output: True

Example 2:
Input: arr = [1, 2, 3, 4], target = 10
Output: False

Solution:
"""

class Solution:
    def twoSum(self, arr: list[int], target: int) -> bool:
        seen = set()

        for i in arr:
            remaining = target - i

            if remaining in seen:
                return True
            else:
                seen.add(i)

        return False


"""
Time Complexity: O(n) average
Space Complexity: O(n)
"""
