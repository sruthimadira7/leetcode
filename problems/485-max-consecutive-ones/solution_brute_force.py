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
# APPROACH: Brute Force (Restart a Count From Every Start)
#
# Core idea:
#   Treat every index as a possible start of a run, count how many
#   1s follow it, and keep the longest count.
#
# Algorithm:
#   1. best = 0
#   2. For each start from 0 to n - 1:
#        count = 0, then walk j from start while nums[j] == 1,
#        adding 1 to count
#   3. best = max(best, count)
#   4. Return best
#
class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        n = len(nums)
        best = 0

        # try every index as the start of a run
        for start in range(n):
            count = 0
            j = start

            # count the 1s that follow, stopping at the first 0
            while j < n and nums[j] == 1:
                count += 1
                j += 1

            best = max(best, count)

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
# Time Complexity : O(n²), each start can walk to the end
#
# Space Complexity: O(1) extra
# ──────────────────────────────────────────────────