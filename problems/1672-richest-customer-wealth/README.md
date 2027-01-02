# 1672. Richest Customer Wealth

**Difficulty:** Easy  
**Pattern:** Arrays, Hashing & Strings  
**Technique:** Running max  
**LeetCode:** https://leetcode.com/problems/richest-customer-wealth

## Approaches

- `solution_brute_force.py` : Brute Force (Store Every Wealth, Then Take the Max)
- `solution_nested_loops.py` : Nested Loops (Row Sum + Running Max)

---

## How to explain it in an interview

### 1. Restate and clarify

"I'm given a grid, accounts, where each row is one customer and each number in the row is the money in one of their bank accounts. I add up each row to get each customer's wealth, and return the biggest of those totals."

- I'm assuming each row is one customer and each column is one bank. Is that right? (Yes.)
- I'm assuming every amount is positive. Is that right? (Yes, 1 to 100.)
- I'm assuming I return the wealth amount, not which customer has it. Is that right? (Yes.)

### 2. Work through examples

- `[[1,2,3],[3,2,1]]` → `6`, a tie, and I return the amount either way.
- `[[1,5],[7,3],[3,5]]` → `10`, the richest is in the middle row.
- `[[7,3]]` → `10`, only one customer.

### 3. Name the pattern and pick the data structure

This is a single pass with a running value. "Richest" means the maximum, and "wealth" means the sum of a row. I need only two integers, `wealth` and `best`.

### 4. State the plan before coding

"For each customer, I add up their row into wealth. Then I set best to the max of best and wealth. At the end I return best."

### 5. Code it, narrating as you go

"I set best to 0, which is safe because every amount is positive. For each customer in accounts, I set wealth to 0 and add every money in the row. After the inner loop, I set best to the max of best and wealth. Finally I return best."

### 6. Verify with a dry run

With `[[1,5],[7,3],[3,5]]`:

- i = 0: wealth = 1 + 5 = 6, best = 6
- i = 1: wealth = 7 + 3 = 10, best = 10
- i = 2: wealth = 3 + 5 = 8, best stays 10

So the answer is `10`, which matches.

### 7. State the complexity, with the reason

O(m · n) time, because every cell is added once. O(1) extra space, because I keep only two integers.

### 8. Offer the alternative and compare it

- **Brute force:** put each total in a list `wealths`, then return `max(wealths)`. Same O(m · n) time, but O(m) extra space, and a second walk over the totals.
- **Hidden cost:** `max(sum(row) for row in accounts)` is O(1) extra, but `max([sum(row) for row in accounts])` with square brackets builds the whole list first: O(m) extra.

### 9. Be ready for follow-ups

- **What if amounts could be negative?** Start best at the first row's sum, not 0.
- **What if I must return which customer is richest?** Also keep the index of the best row, and decide which row wins a tie.
- **What's the common bug?** Resetting wealth outside the outer loop, so one customer's money carries into the next.

### 10. Close

"I only need the biggest row sum, so I compare each sum with best right away instead of storing them all: O(m · n) time and O(1) extra space."