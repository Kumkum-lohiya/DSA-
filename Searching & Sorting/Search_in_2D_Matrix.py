
"""
Problem: Search in a 2D Matrix

Given an m x n matrix where:
1. Each row is sorted in ascending order.
2. The first element of each row is greater than
   the last element of the previous row.

Find whether the target element x exists in the matrix.

Example:
Input:
mat = [
    [1, 3, 5, 7],
    [10, 11, 16, 20],
    [23, 30, 34, 60]
]
x = 3

Output: True

Approach:
1. Treat the 2D matrix as a virtual 1D sorted array.
2. Apply Binary Search.
3. Convert the 1D mid index into row and column.
4. Compare the element with the target and update boundaries.

Time Complexity: O(log(m * n))
Space Complexity: O(1)
"""

class Solution:
    def searchMatrix(self, mat, x):
        n = len(mat)
        m = len(mat[0])

        lo, hi = 0, n * m - 1

        while lo <= hi:
            mid = (lo + hi) // 2

            row = mid // m
            col = mid % m

            if mat[row][col] == x:
                return True

            elif mat[row][col] < x:
                lo = mid + 1

            else:
                hi = mid - 1

        return False
