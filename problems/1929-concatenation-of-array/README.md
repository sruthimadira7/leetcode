# 1929. Concatenation of Array

- **Difficulty:** Easy
- **Technique:** Array building
- **LeetCode:** https://leetcode.com/problems/concatenation-of-array

## Approaches

- `solution_brute_force.py` : Brute Force (Append Twice)
- `solution_index_mapping.py` : Index Mapping (Fill ans[i] and ans[i + n])

---

## How to explain it in an interview

### 1. Restate and clarify
"I'm given a list of integers, `nums`, of length n. I return a **new** list of length 2n: `nums` once, then `nums` again, in the same order."
- Can it be empty? No, n is at least 1.
- Should I leave `nums` unchanged and return a new list? Yes.

### 2. Work through examples
- `[1, 2, 1]` → `[1, 2, 1, 1, 2, 1]`
- `[7]` → `[7, 7]`, the smallest case.
- `[4, 9, 4, 7]` → `[4, 9, 4, 7, 4, 9, 4, 7]`, which shows the order is kept.

### 3. Name the pattern and pick the data structure
Array building with **index mapping**. `nums[i]` always lands at `ans[i]` and at `ans[i + n]`, so a plain list of size 2n is all I need.

### 4. State the plan before coding
"I'll create `ans` with 2n zeros. Then for each i from 0 to n − 1, I'll put `nums[i]` at `ans[i]` and at `ans[i + n]`, and return `ans`."

### 5. Code it, narrating as you go
- "`n` is the length of `nums`."
- "`ans` starts as 2n zeros, so it never has to grow."
- "The loop runs i from 0 to n − 1 and writes each number to its two places."

### 6. Verify with a dry run
`nums = [1, 2, 1]`, n = 3:
- i = 0: `ans[0]` and `ans[3]` become 1.
- i = 1: `ans[1]` and `ans[4]` become 2.
- i = 2: `ans[2]` and `ans[5]` become 1.
- Result: `[1, 2, 1, 1, 2, 1]`. Correct.

### 7. State the complexity, with the reason
- **Time: O(n)**, one pass with two writes per number.
- **Space: O(n) for the output**, O(1) extra.

### 8. Offer the alternative and compare it
The brute force appends `nums` twice into an empty list. It's also O(n), but it walks `nums` twice and lets the list grow. In Python, `nums + nums` gives the answer in one line.

### 9. Be ready for follow-ups
- **"What if it's k copies?"** Make `ans` size k × n, and write `nums[i]` to `ans[i + j × n]` for j from 0 to k − 1.
- **"Can it be faster than O(n)?"** No. All 2n numbers must be written.

### 10. Close
"Both approaches are O(n) time. I'd use index mapping, because it fills the answer in one pass without resizing."