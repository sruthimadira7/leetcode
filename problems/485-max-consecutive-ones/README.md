# 485. Max Consecutive Ones

**Difficulty:** Easy  
**Pattern:** Arrays, Hashing & Strings  
**Technique:** Running count  
**LeetCode:** https://leetcode.com/problems/max-consecutive-ones

## Approaches

- `solution_brute_force.py` : Brute Force (Restart a Count From Every Start)
- `solution_running_count.py` : Running Count (A Count That Resets on a 0)

---

## How to explain it in an interview

### 1. Restate and clarify

"I'm given a list, nums, where every element is 0 or 1. I need to find the longest stretch of 1s that sit next to each other, with no 0 between them, and return how long that stretch is."

- I'm assuming every element is exactly 0 or 1, nothing else. Is that right? (Yes.)
- I'm assuming I return 0 when there are no 1s at all. Is that right? (Yes.)
- I'm assuming I return only the length, not where the run starts. Is that right? (Yes.)

### 2. Work through examples

- `[1,1,0,1,1,1]` → `3`
- `[1,0,1,1,0,1]` → `2`
- `[0,0,0]` → `0`, no 1s at all.
- `[1,0,1,1,1]` → `3`, the longest run is at the end.

### 3. Name the pattern and pick the data structure

This is a single pass with a running value. "Consecutive" means the 1s must touch, so a 0 resets the count. I only need two integers, `count` and `best`, and no extra data structure.

### 4. State the plan before coding

"I keep count, the run that ends here, and best, the longest run so far. On a 1, count grows by one and I update best. On a 0, count goes back to 0. At the end I return best."

### 5. Code it, narrating as you go

"I set count and best to 0. For each num in nums: if it's 1, I add 1 to count and set best to the max of best and count. Otherwise I set count to 0. After the loop I return best."

### 6. Verify with a dry run

With `[1,1,0,1,1,1]`:

- i = 0: count = 1, best = 1
- i = 1: count = 2, best = 2
- i = 2: a 0, so count = 0, best stays 2
- i = 3: count = 1, best = 2
- i = 4: count = 2, best = 2
- i = 5: count = 3, best = 3

So the answer is `3`, which matches. The last run still counts because best is updated on every 1.

### 7. State the complexity, with the reason

O(n) time, because each element is read once with constant work. O(1) extra space, because I keep only two integers.

### 8. Offer the alternative and compare it

- **Brute force:** from every start index, count the 1s to the right until a 0, and keep the longest. It's O(n²), because inside one run every start recounts the same 1s.
- **Join and split:** `max(len(run) for run in "".join(map(str, nums)).split("0"))` is short, but it builds a string and a list of pieces, so it needs O(n) extra memory.

### 9. Be ready for follow-ups

- **What if the data comes as a stream?** The running count still works, because it reads each element once and keeps two numbers.
- **What's the common bug?** Updating best only when a 0 arrives, which misses a run that ends at the last element.
- **What if I may flip one 0?** That's 487, Max Consecutive Ones II, solved with a sliding window.

### 10. Close

"One counter that resets on a 0, plus a best that updates every step, covers every run in one pass: O(n) time and O(1) space."