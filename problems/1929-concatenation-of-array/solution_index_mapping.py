"""
Given an integer array nums of length n, you want to create an array ans of length 2n where ans[i] == nums[i] and ans[i + n] == nums[i] for 0 <= i < n (0-indexed).
Specifically, ans is the concatenation of two nums arrays.
Return the array ans.

Example 1:
Input: nums = [1,2,1]
Output: [1,2,1,1,2,1]
Explanation: The array ans is formed as follows:
- ans = [nums[0],nums[1],nums[2],nums[0],nums[1],nums[2]]
- ans = [1,2,1,1,2,1]

Example 2:
Input: nums = [1,3,2,1]
Output: [1,3,2,1,1,3,2,1]
Explanation: The array ans is formed as follows:
- ans = [nums[0],nums[1],nums[2],nums[3],nums[0],nums[1],nums[2],nums[3]]
- ans = [1,3,2,1,1,3,2,1]

Constraints:
- n == nums.length
- 1 <= n <= 1000
- 1 <= nums[i] <= 1000
"""

# ─────────────────────────────────────────────────────────
# APPROACH: Index Mapping (Fill ans[i] and ans[i + n])
#
# Core idea:
#   Every number has two fixed places in the answer:
#   nums[i] goes to ans[i] and to ans[i + n].
#   So we create ans at its final size, 2n, and fill
#   both places in a single pass, with no resizing.
#
# Algorithm:
#   1. Store n, the length of nums.
#   2. Create ans with 2n zeros.
#   3. For each index i from 0 to n - 1:
#        set ans[i] = nums[i]        (copy one)
#        set ans[i + n] = nums[i]    (copy two)
#   4. Return ans.
#
class Solution:
    def getConcatenation(self, nums: list[int]) -> list[int]:

        # store the length of the given list
        n = len(nums)

        # create the answer at its final size, 2n, filled with zeros
        ans = [0] * 2 * n

        # iterate over every index of the given list
        for i in range(n):

            # place nums[i] at i (copy one) and at i + n (copy two)
            ans[i], ans[i + n] = nums[i], nums[i]

        return ans


if __name__ == "__main__":
    s = Solution()
    print(s.getConcatenation([1, 2, 1]))          # Expected: [1, 2, 1, 1, 2, 1]
    print(s.getConcatenation([1, 3, 2, 1]))       # Expected: [1, 3, 2, 1, 1, 3, 2, 1]
    print(s.getConcatenation([7]))                # Expected: [7, 7]
    print(s.getConcatenation([1000, 1, 1000]))    # Expected: [1000, 1, 1000, 1000, 1, 1000]
    print(s.getConcatenation([5, 5, 5, 5]))       # Expected: [5, 5, 5, 5, 5, 5, 5, 5]

# ─────────────────────────────────────────────────────────
# Time Complexity : O(n)
#   - Single loop over n elements                   → O(n)
#   - Two writes per element, each O(1)
#   - Overall: O(n), same as brute force, but one pass
#     and no list resizing
#
# Space Complexity: O(n)
#   - ans holds 2n numbers                          → O(n) output
#   - Extra space is only n and i                   → O(1)
# ─────────────────────────────────────────────────────────