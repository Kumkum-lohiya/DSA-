
"""
Problem: Median of 2 Sorted Arrays of Different Sizes

Approach:
Merge two sorted arrays using Two Pointers,
then calculate the median.

Example:
a = [1, 3]
b = [2]
Output: 2

Time Complexity: O(n + m)
Space Complexity: O(n + m)
"""

class Solution:
    def medianOf2(self, a, b):
        arr = []

        i = 0
        j = 0

        while i < len(a) and j < len(b):
            if a[i] <= b[j]:
                arr.append(a[i])
                i += 1
            else:
                arr.append(b[j])
                j += 1

        while i < len(a):
            arr.append(a[i])
            i += 1

        while j < len(b):
            arr.append(b[j])
            j += 1

        n = len(arr)

        if n % 2 == 0:
            median = (arr[n // 2 - 1] + arr[n // 2]) / 2
        else:
            median = arr[n // 2]

        return median
