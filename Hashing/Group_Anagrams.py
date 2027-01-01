```python
"""
Problem: Group Anagrams

Given an array of strings, group the anagrams together.

Anagrams are words that contain the same characters
but may have a different order.

Example 1:
Input:
arr = ["act", "god", "cat", "dog", "tac"]

Output:
[["act", "cat", "tac"], ["god", "dog"]]

Example 2:
Input:
arr = ["eat", "tea", "tan", "ate", "nat", "bat"]

Output:
[["eat", "tea", "ate"], ["tan", "nat"], ["bat"]]

Solution:
"""

class Solution:
    def anagrams(self, arr):
        res = []
        mp = {}

        for i in range(len(arr)):
            s = arr[i]

            s = ''.join(sorted(s))

            if s not in mp:
                mp[s] = len(res)
                res.append([])

            res[mp[s]].append(arr[i])

        return res


"""
Time Complexity: O(n * m log m)
Space Complexity: O(n * m)

Where:
n = Number of strings
m = Maximum length of a string
"""
```
