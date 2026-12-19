
"""
Question: Find the Missing Number

Problem Statement:
You are given an array containing n-1 distinct integers
in the range from 1 to n. Find the missing number.

Example:
Input:
arr = [1, 2, 4, 5]

Output:
3

Explanation:
The numbers from 1 to 5 are [1, 2, 3, 4, 5].
The number 3 is missing from the array.

Approach:
1. Calculate the sum of all elements in the array.
2. Calculate the expected sum of numbers from 1 to n.
3. Subtract the array sum from the expected sum.

Time Complexity: O(n)
Space Complexity: O(1)
"""
class Solution:
    def missingNum(self, arr: list[int]) -> int:
        total = 0
        for i in arr:
            total = i + total
         
        n= len(arr)   
        total_sum = ((n+1)*(n+2))//2
        
        missing_num = int(total_sum - total)
        
        return missing_num
        
