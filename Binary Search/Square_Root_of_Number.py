
"""
Problem: Square Root of a Number

Approach:
Iterative Binary Search

Find the floor value of the square root of n.

Example:
n = 27
Output: 5

Time Complexity: O(log n)
Space Complexity: O(1)
"""

class Solution:
    def floorSqrt(self, n):
        start = 1
        end = n
        ans = 0

        while start <= end:
            mid = (start + end) // 2

            if mid * mid == n:
                return mid

            elif mid * mid < n:
                ans = mid
                start = mid + 1

            else:
                end = mid - 1

        return ans
