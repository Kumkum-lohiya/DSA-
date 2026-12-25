
"""
Problem: Koko Eating Bananas

Approach:
Binary Search on Answer

Find the minimum eating speed required to eat
all banana piles within k hours.

Example:
arr = [3, 6, 7, 11]
k = 8

Output: 4

Time Complexity: O(n * log(max(arr)))
Space Complexity: O(1)
"""

class Solution:
    def kokoEat(self, arr, k):
        start = 1
        end = max(arr)
        ans = end

        while start <= end:
            mid = (start + end) // 2

            hours = 0

            for pile in arr:
                hours += (pile + mid - 1) // mid

            if hours <= k:
                ans = mid
                end = mid - 1
            else:
                start = mid + 1

        return ans
