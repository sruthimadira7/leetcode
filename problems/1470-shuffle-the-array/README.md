# 1470. Shuffle the Array

**Difficulty:** Easy  
**Pattern:** Arrays, Hashing & Strings  
**Technique:** Array building  
**LeetCode:** https://leetcode.com/problems/shuffle-the-array

## Approaches

- `solution_brute_force.py` : Brute Force (Split, then Interleave)
- `solution_index_pairing.py` : Index Pairing (Pair i with i + n)
- `solution_in_place_bit_packing.py` : In-Place Bit Packing (O(1) extra space)

---

## How to explain it in an interview

### 1. Restate and clarify

"I'm given a list of 2n numbers, the first half x1..xn and the second half y1..yn. I return a new list that alternates them: x1, y1, x2, y2, and so on."

- Can I return a new list, or must I change nums in place? (A new list is fine.)
- Is nums always exactly 2n long? (Yes.)

### 2. Work through examples

- `[2,5,1,3,4,7], n = 3` → `[2,3,5,4,1,7]`
- `[1,2], n = 1` → `[1,2]`, the smallest case, one pair.

### 3. Name the pattern and pick the data structure

This is array building with index arithmetic. The x at index i always pairs with the y at index i + n, so I only need a result list of size 2n.

### 4. State the plan before coding

"I loop i from 0 to n - 1. The x goes into slot 2i and its partner y into slot 2i + 1. Then I return the result."

### 5. Code it, narrating as you go

"I create res with 2n zeros. For each i, I set res[2 * i] to nums[i] and res[2 * i + 1] to nums[i + n]. After the loop I return res."

### 6. Verify with a dry run

With `[2,5,1,3,4,7]` and n = 3:

- i = 0: res[0] = 2, res[1] = 3
- i = 1: res[2] = 5, res[3] = 4
- i = 2: res[4] = 1, res[5] = 7

So res = `[2,3,5,4,1,7]`, which matches.

### 7. State the complexity, with the reason

O(n) time, because each of the n pairs is placed once. O(n) space for the result list.

### 8. Offer the alternative and compare it

- **Brute force:** copy the two halves, then append one from each. Same O(n), but it makes two extra copies.
- **Bit packing:** every value fits in 10 bits, so each y can be packed into the high bits of its x and unpacked from the back. That gives O(1) extra space, but it only works because the values are small.

### 9. Be ready for follow-ups

- **Can you do it without extra space?** Yes, with bit packing.
- **Why unpack from the back?** So no slot is overwritten before it is read.
- **What if values were larger than 1023?** Bit packing with 10 bits breaks. Use a wider shift, or go back to index pairing.

### 10. Close

"Index pairing is the clean one-pass answer, O(n) time and O(n) space, and bit packing is the option when extra memory isn't allowed."