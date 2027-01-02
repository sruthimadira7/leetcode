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
# APPROACH: Index Pairing (Pair i with i + n)
#
# Core idea:
#   x at index i and its partner y at index i + n always
#   go side by side, into slots 2i and 2i + 1 of the result.
#   The slot numbers come straight from i, so no extra counter.
#
# Algorithm:
#   1. res = [0] * 2n
#   2. For i from 0 to n - 1:
#        res[2i]     = nums[i]       (the x)
#        res[2i + 1] = nums[i + n]   (its partner y)
#   3. Return res
#
class Solution:
    def shuffle(self, nums: List[int], n: int) -> List[int]:
        res = [0] * (2 * n)            # room for all 2n values

        for i in range(n):
            res[2 * i] = nums[i]       # x(i+1) goes in the even slot
            res[2 * i + 1] = nums[i + n]   # its partner y(i+1) goes right after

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
# Space Complexity: O(n), the result list
# ──────────────────────────────────────────────────