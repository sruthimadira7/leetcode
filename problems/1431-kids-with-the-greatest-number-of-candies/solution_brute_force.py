"""
There are n kids with candies. You are given an integer array candies, where each candies[i] represents the number of candies the ith kid has, and an integer extraCandies, denoting the number of extra candies that you have.
Return a boolean array result of length n, where result[i] is true if, after giving the ith kid all the extraCandies, they will have the greatest number of candies among all the kids, or false otherwise.
Note that multiple kids can have the greatest number of candies.

Example 1:
Input: candies = [2,3,5,1,3], extraCandies = 3
Output: [true,true,true,false,true]
Explanation: If you give all extraCandies to:
- Kid 1, they will have 2 + 3 = 5 candies, which is the greatest among the kids.
- Kid 2, they will have 3 + 3 = 6 candies, which is the greatest among the kids.
- Kid 3, they will have 5 + 3 = 8 candies, which is the greatest among the kids.
- Kid 4, they will have 1 + 3 = 4 candies, which is not the greatest among the kids.
- Kid 5, they will have 3 + 3 = 6 candies, which is the greatest among the kids.

Example 2:
Input: candies = [4,2,1,1,2], extraCandies = 1
Output: [true,false,false,false,false]
Explanation: There is only 1 extra candy.
Kid 1 will always have the greatest number of candies, even if a different kid is given the extra candy.

Example 3:
Input: candies = [12,1,12], extraCandies = 10
Output: [true,false,true]

Constraints:
- n == candies.length
- 2 <= n <= 100
- 1 <= candies[i] <= 100
- 1 <= extraCandies <= 50
"""
from typing import List


# ──────────────────────────────────────────────────
# APPROACH: Brute Force (Compare Against Every Kid)
#
# Core idea:
#   For each kid, add the extras to their count and walk the
#   whole list to see if anyone still has more.
#
# Algorithm:
#   1. result = []
#   2. For each i: total = candies[i] + extraCandies, is_greatest = True
#   3. For each j: if candies[j] > total, set is_greatest = False and stop
#   4. Append is_greatest to result, then return result
#
class Solution:
    def kidsWithCandies(self, candies: List[int], extraCandies: int) -> List[bool]:
        result = []

        for i in range(len(candies)):
            total = candies[i] + extraCandies   # kid i gets all the extras
            is_greatest = True

            # does any kid still have more than kid i?
            for j in range(len(candies)):
                if candies[j] > total:
                    is_greatest = False
                    break

            result.append(is_greatest)

        return result


# ── Quick smoke tests ──────────────────────────────
s = Solution()
print(s.kidsWithCandies([2, 3, 5, 1, 3], 3))  # Expected: [True, True, True, False, True]
print(s.kidsWithCandies([4, 2, 1, 1, 2], 1))  # Expected: [True, False, False, False, False]
print(s.kidsWithCandies([12, 1, 12], 10))     # Expected: [True, False, True]
print(s.kidsWithCandies([3, 1], 2))           # Expected: [True, True]    # added
print(s.kidsWithCandies([1, 100], 50))        # Expected: [False, True]   # added

# ──────────────────────────────────────────────────
# Time Complexity : O(n²), each kid can scan all n counts
#
# Space Complexity: O(n) for result, O(1) extra
# ──────────────────────────────────────────────────