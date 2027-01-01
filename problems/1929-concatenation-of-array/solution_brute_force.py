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
# APPROACH: Brute Force (Append Twice)
#
# Core idea:
#   The answer is nums followed by nums again.
#   So we walk through nums twice and append every
#   number each time, which builds copy one, then copy two.
#
# Algorithm:
#   1. Store n, the length of nums.
#   2. Start with an empty list, ans.
#   3. Repeat 2 times, once for each copy:
#        for each index j from 0 to n - 1,
#        append nums[j] to the end of ans.
#   4. Return ans.
#
class Solution:
    def getConcatenation(self, nums: list[int]) -> list[int]:

        # store the length of the given list
        n = len(nums)

        # start with an empty list to build the answer
        ans = []

        # run the outer loop twice, once for each copy of nums
        for _ in range(2):

            # walk through every number in nums, in order
            for j in range(n):

                # add the number to the end of ans
                ans.append(nums[j])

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
#   - Outer loop runs 2 times, inner loop n times   → 2n steps
#   - Each append is O(1) on average
#   - Overall: O(2n), which is O(n)
#
# Space Complexity: O(n)
#   - ans holds 2n numbers                          → O(n) output
#   - Extra space is only n and the loop counters   → O(1)
# ─────────────────────────────────────────────────────────