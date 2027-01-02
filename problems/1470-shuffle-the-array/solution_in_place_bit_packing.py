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
# APPROACH: In-Place Bit Packing (O(1) extra space)
#
# Core idea:
#   Every value is at most 1000, and 1000 fits in 10 bits.
#   So one int can hold two values: x in the low 10 bits,
#   y in the bits above. Pack each pair into the first half,
#   then unpack from the back into the right slots.
#
# Algorithm:
#   1. Pack: for i in 0..n-1,  nums[i] |= nums[i + n] << 10
#   2. Unpack from the back: for i in n-1..0,
#        x = nums[i] & 1023     (low 10 bits)
#        y = nums[i] >> 10      (high bits)
#        nums[2i] = x, nums[2i + 1] = y
#      Going backwards means no slot is overwritten before it is read.
#   3. Return nums
#
class Solution:
    def shuffle(self, nums: List[int], n: int) -> List[int]:
        # 1. Pack: move each y into the high bits of its x
        for i in range(n):
            nums[i] |= nums[i + n] << 10

        # 2. Unpack from the back into slots 2i and 2i + 1
        for i in range(n - 1, -1, -1):
            x = nums[i] & 1023     # 1023 = ten 1-bits, keeps only x
            y = nums[i] >> 10      # shifts y back down
            nums[2 * i] = x
            nums[2 * i + 1] = y

        return nums


# ── Quick smoke tests ──────────────────────────────
s = Solution()
print(s.shuffle([2, 5, 1, 3, 4, 7], 3))        # Expected: [2, 3, 5, 4, 1, 7]
print(s.shuffle([1, 2, 3, 4, 4, 3, 2, 1], 4))  # Expected: [1, 4, 2, 3, 3, 2, 4, 1]
print(s.shuffle([1, 1, 2, 2], 2))              # Expected: [1, 2, 1, 2]
print(s.shuffle([1, 2], 1))                    # Expected: [1, 2]   # added
print(s.shuffle([1000, 1000, 1, 1], 2))        # Expected: [1000, 1, 1000, 1]   # added

# ──────────────────────────────────────────────────
# Time Complexity : O(n), two passes over n pairs
#
# Space Complexity: O(1) extra, nums is changed in place
# ──────────────────────────────────────────────────