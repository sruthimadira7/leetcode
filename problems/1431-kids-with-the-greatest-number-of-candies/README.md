# 1431. Kids With the Greatest Number of Candies

**Difficulty:** Easy  
**Pattern:** Arrays, Hashing & Strings  
**Technique:** Running max  
**LeetCode:** https://leetcode.com/problems/kids-with-the-greatest-number-of-candies

## Approaches

- `solution_brute_force.py` : Brute Force (Compare Against Every Kid)
- `solution_max_first.py` : Max First (Find the Greatest Once, Then Check Each Kid)

---

## How to explain it in an interview

### 1. Restate and clarify

"I'm given a list of integers, candies, one count per kid, and an integer, extraCandies. For each kid, I imagine giving them all the extra candies and check whether they would then have at least as many as every other kid. I return one true or false per kid, in the same order."

- I'm assuming each kid's check is separate, so the extras go to one kid at a time. Is that right? (Yes.)
- I'm assuming a tie with the greatest counts as true. Is that right? (Yes.)
- I'm assuming the answers come back in the same order as candies. Is that right? (Yes.)

### 2. Work through examples

- `[2,3,5,1,3]`, extras 3 → `[true,true,true,false,true]`
- `[12,1,12]`, extras 10 → `[true,false,true]`, two kids share the top.
- `[3,1]`, extras 2 → `[true,true]`, a tie after the bonus.
- `[1,100]`, extras 50 → `[false,true]`, a big bonus is still not enough.

### 3. Name the pattern and pick the data structure

This is a single pass with a running value. Every kid is checked against the same value, the greatest count, so I compute it once. The output is a new list of n booleans.

### 4. State the plan before coding

"I find greatest with max(candies). Then for each kid, result[i] is whether candies[i] plus extraCandies is at least greatest. I return result."

### 5. Code it, narrating as you go

"I set greatest to max(candies). I create result as a list of n falses. For each i, I set result[i] to candies[i] + extraCandies >= greatest, with >= because a tie counts. Then I return result."

### 6. Verify with a dry run

With `[2,3,5,1,3]`, extras 3, greatest = 5:

- i = 0: 2 + 3 = 5 >= 5, True
- i = 1: 3 + 3 = 6 >= 5, True
- i = 2: 5 + 3 = 8 >= 5, True
- i = 3: 1 + 3 = 4 >= 5, False
- i = 4: 3 + 3 = 6 >= 5, True

So result = `[true,true,true,false,true]`, which matches.

### 7. State the complexity, with the reason

O(n) time: one pass for max and one for the checks. O(n) space for result, and O(1) extra besides it.

### 8. Offer the alternative and compare it

- **Brute force:** for each kid, walk the whole list to see if anyone still has more than candies[i] + extraCandies. It's O(n²), because every kid rescans the list to learn the same thing.
- **Hidden cost:** calling `max(candies)` inside the loop brings the brute force back, O(n²).

### 9. Be ready for follow-ups

- **Why >= and not >?** A tie with the greatest counts as true. With >, `[12,1,12]` would make both top kids false.
- **Is the top kid always true?** Yes, because the extras only add.
- **What's the common mistake?** Adding the extras to every kid at once, instead of one kid at a time.

### 10. Close

"Every kid is measured against the same greatest count, so I find it once and each answer becomes one comparison: O(n) time and O(1) extra space."