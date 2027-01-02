"""
Given a binary array nums, return the maximum number of consecutive 1's in the array.

Example 1:
Input: nums = [1,1,0,1,1,1]
Output: 3
Explanation: The first two digits or the last three digits are consecutive 1s. The maximum number of consecutive 1s is 3.

Example 2:
Input: nums = [1,0,1,1,0,1]
Output: 2

Constraints:
- 1 <= nums.length <= 10⁵
- nums[i] is either 0 or 1.
"""
from typing import List


# ──────────────────────────────────────────────────
# APPROACH: Running Count (A Count That Resets on a 0)
#
# Core idea:
#   A run only ever grows by one or ends. So one counter is enough:
#   add 1 on a 1, reset to 0 on a 0, and compare it with best
#   after every step.
#
# Algorithm:
#   1. count = 0, best = 0
#   2. For each num in nums:
#        if num == 1: count += 1 and best = max(best, count)
#        otherwise:   count = 0
#   3. Return best
#
class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        count = 0  # length of the run that ends here
        best = 0   # longest run seen so far

        for num in nums:
            if num == 1:
                count += 1                # the run grows by one
                best = max(best, count)   # update every step, so a run at the end counts
            else:
                count = 0                 # a 0 ends the run

        return best


# ── Quick smoke tests ──────────────────────────────
s = Solution()
print(s.findMaxConsecutiveOnes([1, 1, 0, 1, 1, 1]))  # Expected: 3
print(s.findMaxConsecutiveOnes([1, 0, 1, 1, 0, 1]))  # Expected: 2
print(s.findMaxConsecutiveOnes([0, 0, 0]))           # Expected: 0   # added
print(s.findMaxConsecutiveOnes([1, 1, 1, 1]))        # Expected: 4   # added
print(s.findMaxConsecutiveOnes([1, 0, 1, 1, 1]))     # Expected: 3   # added
print(s.findMaxConsecutiveOnes([1]))                 # Expected: 1   # added
print(s.findMaxConsecutiveOnes([0]))                 # Expected: 0   # added

# ──────────────────────────────────────────────────
# Time Complexity : O(n), one pass, constant work per element
#
# Space Complexity: O(1) extra, two integers
# ──────────────────────────────────────────────────