"""
You are given an m x n integer grid accounts where accounts[i][j] is the amount of money the ith customer has in the jth bank. Return the wealth that the richest customer has.
A customer's wealth is the amount of money they have in all their bank accounts. The richest customer is the customer that has the maximum wealth.

Example 1:
Input: accounts = [[1,2,3],[3,2,1]]
Output: 6
Explanation:
1st customer has wealth = 1 + 2 + 3 = 6
2nd customer has wealth = 3 + 2 + 1 = 6
Both customers are considered the richest with a wealth of 6 each, so return 6.

Example 2:
Input: accounts = [[1,5],[7,3],[3,5]]
Output: 10
Explanation:
1st customer has wealth = 6
2nd customer has wealth = 10
3rd customer has wealth = 8
The 2nd customer is the richest with a wealth of 10.

Example 3:
Input: accounts = [[2,8,7],[7,1,3],[1,9,5]]
Output: 17

Constraints:
- m == accounts.length
- n == accounts[i].length
- 1 <= m, n <= 50
- 1 <= accounts[i][j] <= 100
"""
from typing import List


# ──────────────────────────────────────────────────
# APPROACH: Nested Loops (Row Sum + Running Max)
#
# Core idea:
#   I only need the biggest total, so I compare each row's sum
#   with best as soon as I have it, and forget the rest.
#
# Algorithm:
#   1. best = 0
#   2. For each customer in accounts:
#        wealth = sum of the row, then best = max(best, wealth)
#   3. Return best
#
class Solution:
    def maximumWealth(self, accounts: List[List[int]]) -> int:
        best = 0  # safe start, because every amount is positive

        for customer in accounts:
            wealth = 0
            for money in customer:   # this customer's wealth is the row sum
                wealth += money

            best = max(best, wealth)  # keep only the richest so far

        return best


# ── Quick smoke tests ──────────────────────────────
s = Solution()
print(s.maximumWealth([[1, 2, 3], [3, 2, 1]]))             # Expected: 6
print(s.maximumWealth([[1, 5], [7, 3], [3, 5]]))           # Expected: 10
print(s.maximumWealth([[2, 8, 7], [7, 1, 3], [1, 9, 5]]))  # Expected: 17
print(s.maximumWealth([[7, 3]]))                           # Expected: 10   # added
print(s.maximumWealth([[4], [9], [2]]))                    # Expected: 9    # added

# ──────────────────────────────────────────────────
# Time Complexity : O(m · n), every cell is added once
#
# Space Complexity: O(1) extra, two integers
# ──────────────────────────────────────────────────