"""
Given the array nums consisting of 2n elements in the form [x1,x2,...,xn,y1,y2,...,yn].
Return the array in the form [x1,y1,x2,y2,...,xn,yn].

Example 1:
Input: nums = [2,5,1,3,4,7], n = 3
Output: [2,3,5,4,1,7]
Explanation: Since x1=2, x2=5, x3=1, y1=3, y2=4, y3=7 then the answer is [2,3,5,4,1,7].

Example 2:
Input: nums = [1,2,3,4,4,3,2,1], n = 4
Output: [1,4,2,3,3,2,4,1]

Example 3:
Input: nums = [1,1,2,2], n = 2
Output: [1,2,1,2]

Constraints:
- 1 <= n <= 500
- nums.length == 2n
- 1 <= nums[i] <= 10^3
"""
from typing import List


# ──────────────────────────────────────────────────
# APPROACH: Brute Force (Split, then Interleave)
#
# Core idea:
#   Cut nums into its two halves, the x's and the y's,
#   then take one from each half in turn.
#
# Algorithm:
#   1. xs = nums[:n], ys = nums[n:]   (two new lists)
#   2. For i from 0 to n - 1, append xs[i], then ys[i]
#   3. Return the result
#
class Solution:
    def shuffle(self, nums: List[int], n: int) -> List[int]:
        xs = nums[:n]          # copy of the first half: x1..xn
        ys = nums[n:]          # copy of the second half: y1..yn
        res = []

        for i in range(n):
            res.append(xs[i])  # x(i+1) goes first
            res.append(ys[i])  # then its partner y(i+1)

        return res


# ── Quick smoke tests ──────────────────────────────
s = Solution()
print(s.shuffle([2, 5, 1, 3, 4, 7], 3))        # Expected: [2, 3, 5, 4, 1, 7]
print(s.shuffle([1, 2, 3, 4, 4, 3, 2, 1], 4))  # Expected: [1, 4, 2, 3, 3, 2, 4, 1]
print(s.shuffle([1, 1, 2, 2], 2))              # Expected: [1, 2, 1, 2]
print(s.shuffle([1, 2], 1))                    # Expected: [1, 2]   # added
print(s.shuffle([1000, 1000, 1, 1], 2))        # Expected: [1000, 1, 1000, 1]   # added

# ──────────────────────────────────────────────────
# Time Complexity : O(n), one pass over n pairs
#
# Space Complexity: O(n), two half-copies plus the result
# ─────────────────────────────────────────────