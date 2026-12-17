# LeetCode

LeetCode solutions in Python, grouped by pattern, with notes on each approach.

Every problem has its own folder under `problems/`, named by its LeetCode number and name (for example `problems/1-two-sum`). Each folder holds one file per approach, such as `solution_brute_force.py` and `solution_hashmap.py`, with the problem, the idea, the steps and the time and space complexity written at the top.

This README is the other way in: every problem on my practice list, grouped by the pattern that solves them. A problem with a **Solution** link is solved and in this repo.

## Progress

**48 of 1,000** problems on the list are solved here so far. The list will keep growing.

| Pattern | Solved | Problems |
| --- | ---: | ---: |
| [Arrays, Hashing & Strings](#arrays-hashing--strings) | 13 | 125 |
| [Two Pointers](#two-pointers) | 15 | 64 |
| [Sliding Window](#sliding-window) | 2 | 48 |
| [Prefix Sum](#prefix-sum) | 0 | 33 |
| [Stack & Queue](#stack--queue) | 2 | 22 |
| [Monotonic Stack / Queue](#monotonic-stack--queue) | 0 | 28 |
| [Binary Search](#binary-search) | 7 | 74 |
| [Linked List](#linked-list) | 2 | 30 |
| [Trees](#trees) | 0 | 89 |
| [Heap / Top-K](#heap--top-k) | 1 | 51 |
| [Intervals](#intervals) | 0 | 23 |
| [Greedy](#greedy) | 0 | 38 |
| [Backtracking](#backtracking) | 0 | 40 |
| [Graphs](#graphs) | 0 | 119 |
| [Trie](#trie) | 1 | 19 |
| [Dynamic Programming](#dynamic-programming) | 2 | 130 |
| [Math & Geometry](#math--geometry) | 3 | 29 |
| [Design](#design) | 0 | 18 |
| [Bit Manipulation](#bit-manipulation) | 0 | 10 |
| [Advanced DS (Segment Tree / BIT / Ordered Set)](#advanced-ds-segment-tree--bit--ordered-set) | 0 | 10 |
| **Total** | **48** | **1000** |

## Patterns

Patterns run from the foundations to the hardest topics, so each one builds on the ones before it. Inside a pattern, problems are listed in the order I am solving them, so each variation leads into the next.

### Arrays, Hashing & Strings

<details>
<summary>125 problems, 13 solved</summary>

| # | Problem | Difficulty | Technique | Solution |
| ---: | --- | --- | --- | --- |
| 1929 | [Concatenation of Array](https://leetcode.com/problems/concatenation-of-array) | Easy | Array building |  |
| 1470 | [Shuffle the Array](https://leetcode.com/problems/shuffle-the-array) | Easy | Array building |  |
| 485 | [Max Consecutive Ones](https://leetcode.com/problems/max-consecutive-ones) | Easy | Running count |  |
| 1672 | [Richest Customer Wealth](https://leetcode.com/problems/richest-customer-wealth) | Easy | Running max |  |
| 1431 | [Kids With the Greatest Number of Candies](https://leetcode.com/problems/kids-with-the-greatest-number-of-candies) | Easy | Running max |  |
| 414 | [Third Maximum Number](https://leetcode.com/problems/third-maximum-number) | Easy | Top-k in one pass |  |
| 747 | [Largest Number At Least Twice of Others](https://leetcode.com/problems/largest-number-at-least-twice-of-others) | Easy | Top-k in one pass |  |
| 3110 | [Score of a String](https://leetcode.com/problems/score-of-a-string) | Easy | Adjacent comparison |  |
| 657 | [Robot Return to Origin](https://leetcode.com/problems/robot-return-to-origin) | Easy | Running count |  |
| 2011 | [Final Value of Variable After Performing Operations](https://leetcode.com/problems/final-value-of-variable-after-performing-operations) | Easy | Simulation |  |
| 58 | [Length of Last Word](https://leetcode.com/problems/length-of-last-word) | Easy | Run lengths | [Solution](problems/58-length-of-last-word) |
| 1108 | [Defanging an IP Address](https://leetcode.com/problems/defanging-an-ip-address) | Easy | String building |  |
| 520 | [Detect Capital](https://leetcode.com/problems/detect-capital) | Easy | Running count |  |
| 551 | [Student Attendance Record I](https://leetcode.com/problems/student-attendance-record-i) | Easy | Running count |  |
| 1752 | [Check if Array Is Sorted and Rotated](https://leetcode.com/problems/check-if-array-is-sorted-and-rotated) | Easy | Adjacent comparison |  |
| 1502 | [Can Make Arithmetic Progression From Sequence](https://leetcode.com/problems/can-make-arithmetic-progression-from-sequence) | Easy | Adjacent comparison |  |
| 941 | [Valid Mountain Array](https://leetcode.com/problems/valid-mountain-array) | Easy | Peak walk |  |
| 3349 | [Adjacent Increasing Subarrays Detection I](https://leetcode.com/problems/adjacent-increasing-subarrays-detection-i) | Easy | Run lengths |  |
| 2079 | [Watering Plants](https://leetcode.com/problems/watering-plants) | Medium | Simulation |  |
| 849 | [Maximize Distance to Closest Person](https://leetcode.com/problems/maximize-distance-to-closest-person) | Medium | Run lengths |  |
| 1503 | [Last Moment Before All Ants Fall Out of a Plank](https://leetcode.com/problems/last-moment-before-all-ants-fall-out-of-a-plank) | Medium | Simulation insight |  |
| 665 | [Non-decreasing Array](https://leetcode.com/problems/non-decreasing-array) | Medium | Adjacent comparison |  |
| 3151 | [Special Array I](https://leetcode.com/problems/special-array-i) | Easy | Adjacent comparison |  |
| 228 | [Summary Ranges](https://leetcode.com/problems/summary-ranges) | Easy | Run lengths |  |
| 867 | [Transpose Matrix](https://leetcode.com/problems/transpose-matrix) | Easy | Matrix indexing |  |
| 2022 | [Convert 1D Array Into 2D Array](https://leetcode.com/problems/convert-1d-array-into-2d-array) | Easy | Matrix indexing |  |
| 766 | [Toeplitz Matrix](https://leetcode.com/problems/toeplitz-matrix) | Easy | Matrix indexing |  |
| 1582 | [Special Positions in a Binary Matrix](https://leetcode.com/problems/special-positions-in-a-binary-matrix) | Easy | Row and column counts |  |
| 944 | [Delete Columns to Make Sorted](https://leetcode.com/problems/delete-columns-to-make-sorted) | Easy | Matrix indexing |  |
| 1630 | [Arithmetic Subarrays](https://leetcode.com/problems/arithmetic-subarrays) | Medium | Arithmetic check |  |
| 2874 | [Maximum Value of an Ordered Triplet II](https://leetcode.com/problems/maximum-value-of-an-ordered-triplet-ii) | Medium | Prefix max |  |
| 164 | [Maximum Gap](https://leetcode.com/problems/maximum-gap) | Medium | Bucket gaps |  |
| 217 | [Contains Duplicate](https://leetcode.com/problems/contains-duplicate) | Easy | Seen set | [Solution](problems/217-contains-duplicate) |
| 2215 | [Find the Difference of Two Arrays](https://leetcode.com/problems/find-the-difference-of-two-arrays) | Easy | Seen set |  |
| 771 | [Jewels and Stones](https://leetcode.com/problems/jewels-and-stones) | Easy | Seen set |  |
| 929 | [Unique Email Addresses](https://leetcode.com/problems/unique-email-addresses) | Easy | Normalised key |  |
| 1207 | [Unique Number of Occurrences](https://leetcode.com/problems/unique-number-of-occurrences) | Easy | Frequency map |  |
| 3195 | [Find the Minimum Area to Cover All Ones I](https://leetcode.com/problems/find-the-minimum-area-to-cover-all-ones-i) | Medium | Bounding box |  |
| 128 | [Longest Consecutive Sequence](https://leetcode.com/problems/longest-consecutive-sequence) | Medium | Seen set |  |
| 2150 | [Find All Lonely Numbers in the Array](https://leetcode.com/problems/find-all-lonely-numbers-in-the-array) | Medium | Frequency map |  |
| 3371 | [Identify the Largest Outlier in an Array](https://leetcode.com/problems/identify-the-largest-outlier-in-an-array) | Medium | Frequency map |  |
| 54 | [Spiral Matrix](https://leetcode.com/problems/spiral-matrix) | Medium | Spiral walk |  |
| 59 | [Spiral Matrix II](https://leetcode.com/problems/spiral-matrix-ii) | Medium | Spiral walk |  |
| 498 | [Diagonal Traverse](https://leetcode.com/problems/diagonal-traverse) | Medium | Diagonal walk |  |
| 885 | [Spiral Matrix III](https://leetcode.com/problems/spiral-matrix-iii) | Medium | Spiral walk |  |
| 48 | [Rotate Image](https://leetcode.com/problems/rotate-image) | Medium | Matrix rotation |  |
| 73 | [Set Matrix Zeroes](https://leetcode.com/problems/set-matrix-zeroes) | Medium | In-place markers |  |
| 36 | [Valid Sudoku](https://leetcode.com/problems/valid-sudoku) | Medium | Seen set |  |
| 289 | [Game of Life](https://leetcode.com/problems/game-of-life) | Medium | In-place markers |  |
| 3446 | [Sort Matrix by Diagonals](https://leetcode.com/problems/sort-matrix-by-diagonals) | Medium | Diagonal walk |  |
| 2661 | [First Completely Painted Row or Column](https://leetcode.com/problems/first-completely-painted-row-or-column) | Medium | Row and column counts |  |
| 1706 | [Where Will the Ball Fall](https://leetcode.com/problems/where-will-the-ball-fall) | Medium | Simulation |  |
| 2257 | [Count Unguarded Cells in the Grid](https://leetcode.com/problems/count-unguarded-cells-in-the-grid) | Medium | Directional sweep |  |
| 2018 | [Check if Word Can Be Placed In Crossword](https://leetcode.com/problems/check-if-word-can-be-placed-in-crossword) | Medium | Directional sweep |  |
| 3537 | [Fill a Special Grid](https://leetcode.com/problems/fill-a-special-grid) | Medium | Divide into quadrants |  |
| 1 | [Two Sum](https://leetcode.com/problems/two-sum) | Easy | Complement lookup | [Solution](problems/1-two-sum) |
| 1346 | [Check If N and Its Double Exist](https://leetcode.com/problems/check-if-n-and-its-double-exist) | Easy | Complement lookup |  |
| 242 | [Valid Anagram](https://leetcode.com/problems/valid-anagram) | Easy | Frequency map | [Solution](problems/242-valid-anagram) |
| 454 | [4Sum II](https://leetcode.com/problems/4sum-ii) | Medium | Complement lookup |  |
| 1010 | [Pairs of Songs With Total Durations Divisible by 60](https://leetcode.com/problems/pairs-of-songs-with-total-durations-divisible-by-60) | Medium | Complement lookup |  |
| 1497 | [Check If Array Pairs Are Divisible by k](https://leetcode.com/problems/check-if-array-pairs-are-divisible-by-k) | Medium | Complement lookup |  |
| 1726 | [Tuple with Same Product](https://leetcode.com/problems/tuple-with-same-product) | Medium | Pair counting |  |
| 3583 | [Count Special Triplets](https://leetcode.com/problems/count-special-triplets) | Medium | Left and right counts |  |
| 383 | [Ransom Note](https://leetcode.com/problems/ransom-note) | Easy | Frequency map | [Solution](problems/383-ransom-note) |
| 1365 | [How Many Numbers Are Smaller Than the Current Number](https://leetcode.com/problems/how-many-numbers-are-smaller-than-the-current-number) | Easy | Counting sort |  |
| 1331 | [Rank Transform of an Array](https://leetcode.com/problems/rank-transform-of-an-array) | Easy | Rank map |  |
| 49 | [Group Anagrams](https://leetcode.com/problems/group-anagrams) | Medium | Normalised key | [Solution](problems/49-group-anagrams) |
| 1347 | [Minimum Number of Steps to Make Two Strings Anagram](https://leetcode.com/problems/minimum-number-of-steps-to-make-two-strings-anagram) | Medium | Frequency map | [Solution](problems/1347-min-steps-to-anagram) |
| 1657 | [Determine if Two Strings Are Close](https://leetcode.com/problems/determine-if-two-strings-are-close) | Medium | Frequency map |  |
| 2531 | [Make Number of Distinct Characters Equal](https://leetcode.com/problems/make-number-of-distinct-characters-equal) | Medium | Frequency map |  |
| 916 | [Word Subsets](https://leetcode.com/problems/word-subsets) | Medium | Frequency map |  |
| 169 | [Majority Element](https://leetcode.com/problems/majority-element) | Easy | Majority vote | [Solution](problems/169-majority-element) |
| 3517 | [Smallest Palindromic Rearrangement I](https://leetcode.com/problems/smallest-palindromic-rearrangement-i) | Medium | Palindrome building |  |
| 3137 | [Minimum Number of Operations to Make Word K-Periodic](https://leetcode.com/problems/minimum-number-of-operations-to-make-word-k-periodic) | Medium | Frequency map |  |
| 229 | [Majority Element II](https://leetcode.com/problems/majority-element-ii) | Medium | Majority vote |  |
| 274 | [H-Index](https://leetcode.com/problems/h-index) | Medium | Counting sort |  |
| 811 | [Subdomain Visit Count](https://leetcode.com/problems/subdomain-visit-count) | Medium | Frequency map |  |
| 2284 | [Sender With Largest Word Count](https://leetcode.com/problems/sender-with-largest-word-count) | Medium | Frequency map |  |
| 1366 | [Rank Teams by Votes](https://leetcode.com/problems/rank-teams-by-votes) | Medium | Custom sort |  |
| 299 | [Bulls and Cows](https://leetcode.com/problems/bulls-and-cows) | Medium | Frequency map |  |
| 2225 | [Find Players With Zero or One Losses](https://leetcode.com/problems/find-players-with-zero-or-one-losses) | Medium | Frequency map |  |
| 3121 | [Count the Number of Special Characters II](https://leetcode.com/problems/count-the-number-of-special-characters-ii) | Medium | Position map |  |
| 3160 | [Find the Number of Distinct Colors Among the Balls](https://leetcode.com/problems/find-the-number-of-distinct-colors-among-the-balls) | Medium | Frequency map |  |
| 1152 | [Analyze User Website Visit Pattern](https://leetcode.com/problems/analyze-user-website-visit-pattern) | Medium | Group by key |  |
| 1169 | [Invalid Transactions](https://leetcode.com/problems/invalid-transactions) | Medium | Group by key |  |
| 3020 | [Find the Maximum Number of Elements in Subset](https://leetcode.com/problems/find-the-maximum-number-of-elements-in-subset) | Medium | Frequency map |  |
| 2780 | [Minimum Index of a Valid Split](https://leetcode.com/problems/minimum-index-of-a-valid-split) | Medium | Majority vote |  |
| 1452 | [People Whose List of Favorite Companies Is Not a Subset of Another List](https://leetcode.com/problems/people-whose-list-of-favorite-companies-is-not-a-subset-of-another-list) | Medium | Seen set |  |
| 2975 | [Maximum Square Area by Removing Fences From a Field](https://leetcode.com/problems/maximum-square-area-by-removing-fences-from-a-field) | Medium | Seen set |  |
| 3531 | [Count Covered Buildings](https://leetcode.com/problems/count-covered-buildings) | Medium | Row and column counts |  |
| 205 | [Isomorphic Strings](https://leetcode.com/problems/isomorphic-strings) | Easy | Bijection map | [Solution](problems/205-isomorphic-strings) |
| 290 | [Word Pattern](https://leetcode.com/problems/word-pattern) | Easy | Bijection map | [Solution](problems/290-word-pattern) |
| 3731 | [Find Missing Elements](https://leetcode.com/problems/find-missing-elements) | Easy | Seen set |  |
| 2965 | [Find Missing and Repeated Values](https://leetcode.com/problems/find-missing-and-repeated-values) | Easy | Index marking |  |
| 890 | [Find and Replace Pattern](https://leetcode.com/problems/find-and-replace-pattern) | Medium | Normalised key |  |
| 791 | [Custom Sort String](https://leetcode.com/problems/custom-sort-string) | Medium | Counting sort | [Solution](problems/791-custom-sort-string) |
| 1072 | [Flip Columns For Maximum Number of Equal Rows](https://leetcode.com/problems/flip-columns-for-maximum-number-of-equal-rows) | Medium | Normalised key |  |
| 2352 | [Equal Row and Column Pairs](https://leetcode.com/problems/equal-row-and-column-pairs) | Medium | Normalised key | [Solution](problems/2352-equal-row-column-pairs) |
| 448 | [Find All Numbers Disappeared in an Array](https://leetcode.com/problems/find-all-numbers-disappeared-in-an-array) | Easy | Index marking |  |
| 268 | [Missing Number](https://leetcode.com/problems/missing-number) | Easy | Math identity |  |
| 1920 | [Build Array from Permutation](https://leetcode.com/problems/build-array-from-permutation) | Easy | Array building |  |
| 554 | [Brick Wall](https://leetcode.com/problems/brick-wall) | Medium | Frequency map |  |
| 442 | [Find All Duplicates in an Array](https://leetcode.com/problems/find-all-duplicates-in-an-array) | Medium | Index marking |  |
| 3551 | [Minimum Swaps to Sort by Digit Sum](https://leetcode.com/problems/minimum-swaps-to-sort-by-digit-sum) | Medium | Cycle counting |  |
| 41 | [First Missing Positive](https://leetcode.com/problems/first-missing-positive) | Hard | Cyclic placement |  |
| 796 | [Rotate String](https://leetcode.com/problems/rotate-string) | Easy | String doubling | [Solution](problems/796-rotate-string) |
| 459 | [Repeated Substring Pattern](https://leetcode.com/problems/repeated-substring-pattern) | Easy | String doubling |  |
| 2185 | [Counting Words With a Given Prefix](https://leetcode.com/problems/counting-words-with-a-given-prefix) | Easy | String matching |  |
| 6 | [Zigzag Conversion](https://leetcode.com/problems/zigzag-conversion) | Medium | Row simulation |  |
| 8 | [String to Integer (atoi)](https://leetcode.com/problems/string-to-integer-atoi) | Medium | Careful parsing |  |
| 38 | [Count and Say](https://leetcode.com/problems/count-and-say) | Medium | Run lengths |  |
| 68 | [Text Justification](https://leetcode.com/problems/text-justification) | Hard | Greedy packing |  |
| 859 | [Buddy Strings](https://leetcode.com/problems/buddy-strings) | Easy | Difference check |  |
| 1291 | [Sequential Digits](https://leetcode.com/problems/sequential-digits) | Medium | Sliding substring |  |
| 1545 | [Find Kth Bit in Nth Binary String](https://leetcode.com/problems/find-kth-bit-in-nth-binary-string) | Medium | Divide by halves |  |
| 1138 | [Alphabet Board Path](https://leetcode.com/problems/alphabet-board-path) | Medium | Grid path building |  |
| 3499 | [Maximize Active Section with Trade I](https://leetcode.com/problems/maximize-active-section-with-trade-i) | Medium | Run lengths |  |
| 3234 | [Count the Number of Substrings With Dominant Ones](https://leetcode.com/problems/count-the-number-of-substrings-with-dominant-ones) | Medium | Bounded enumeration |  |
| 2785 | [Sort Vowels in a String](https://leetcode.com/problems/sort-vowels-in-a-string) | Medium | Extract, sort, write back |  |
| 833 | [Find And Replace in String](https://leetcode.com/problems/find-and-replace-in-string) | Medium | String building |  |
| 686 | [Repeated String Match](https://leetcode.com/problems/repeated-string-match) | Medium | String doubling |  |
| 1781 | [Sum of Beauty of All Substrings](https://leetcode.com/problems/sum-of-beauty-of-all-substrings) | Medium | Expand from each start |  |
| 1807 | [Evaluate the Bracket Pairs of a String](https://leetcode.com/problems/evaluate-the-bracket-pairs-of-a-string) | Medium | Careful parsing |  |
| 2914 | [Minimum Number of Changes to Make Binary String Beautiful](https://leetcode.com/problems/minimum-number-of-changes-to-make-binary-string-beautiful) | Medium | Adjacent comparison |  |
| 3163 | [String Compression III](https://leetcode.com/problems/string-compression-iii) | Medium | Run lengths |  |

</details>

### Two Pointers

<details>
<summary>64 problems, 15 solved</summary>

| # | Problem | Difficulty | Technique | Solution |
| ---: | --- | --- | --- | --- |
| 344 | [Reverse String](https://leetcode.com/problems/reverse-string) | Easy | Opposite-ends two pointers | [Solution](problems/344-reverse-string) |
| 125 | [Valid Palindrome](https://leetcode.com/problems/valid-palindrome) | Easy | Opposite-ends two pointers | [Solution](problems/125-valid-palindrome) |
| 977 | [Squares of a Sorted Array](https://leetcode.com/problems/squares-of-a-sorted-array) | Easy | Opposite-ends two pointers |  |
| 167 | [Two Sum II - Input Array Is Sorted](https://leetcode.com/problems/two-sum-ii-input-array-is-sorted) | Medium | Opposite-ends two pointers | [Solution](problems/167-two-sum-II) |
| 15 | [3Sum](https://leetcode.com/problems/3sum) | Medium | Fix one, squeeze two |  |
| 11 | [Container With Most Water](https://leetcode.com/problems/container-with-most-water) | Medium | Opposite-ends two pointers | [Solution](problems/11-container-with-most-water) |
| 42 | [Trapping Rain Water](https://leetcode.com/problems/trapping-rain-water) | Hard | Opposite-ends two pointers |  |
| 345 | [Reverse Vowels of a String](https://leetcode.com/problems/reverse-vowels-of-a-string) | Easy | Opposite-ends two pointers | [Solution](problems/345-reverse-vowels-of-a-string) |
| 680 | [Valid Palindrome II](https://leetcode.com/problems/valid-palindrome-ii) | Easy | Opposite-ends two pointers | [Solution](problems/680-valid-palindrome-II) |
| 151 | [Reverse Words in a String](https://leetcode.com/problems/reverse-words-in-a-string) | Medium | Reverse twice | [Solution](problems/151-reverse-words) |
| 1616 | [Split Two Strings to Make Palindrome](https://leetcode.com/problems/split-two-strings-to-make-palindrome) | Medium | Opposite-ends two pointers |  |
| 1813 | [Sentence Similarity III](https://leetcode.com/problems/sentence-similarity-iii) | Medium | Opposite-ends two pointers |  |
| 2105 | [Watering Plants II](https://leetcode.com/problems/watering-plants-ii) | Medium | Opposite-ends two pointers |  |
| 3240 | [Minimum Number of Flips to Make Binary Grid Palindromic II](https://leetcode.com/problems/minimum-number-of-flips-to-make-binary-grid-palindromic-ii) | Medium | Mirror groups |  |
| 26 | [Remove Duplicates from Sorted Array](https://leetcode.com/problems/remove-duplicates-from-sorted-array) | Easy | Read/write pointers | [Solution](problems/26-remove-duplicates-sorted-array) |
| 27 | [Remove Element](https://leetcode.com/problems/remove-element) | Easy | Read/write pointers | [Solution](problems/27-remove-element) |
| 283 | [Move Zeroes](https://leetcode.com/problems/move-zeroes) | Easy | Read/write pointers | [Solution](problems/283-move-zeroes) |
| 1089 | [Duplicate Zeros](https://leetcode.com/problems/duplicate-zeros) | Easy | Fill from the back |  |
| 2200 | [Find All K-Distant Indices in an Array](https://leetcode.com/problems/find-all-k-distant-indices-in-an-array) | Easy | Range cover sweep |  |
| 2410 | [Maximum Matching of Players With Trainers](https://leetcode.com/problems/maximum-matching-of-players-with-trainers) | Medium | Sort and match |  |
| 80 | [Remove Duplicates from Sorted Array II](https://leetcode.com/problems/remove-duplicates-from-sorted-array-ii) | Medium | Read/write pointers | [Solution](problems/80-remove-duplicates-sorted-array-II) |
| 75 | [Sort Colors](https://leetcode.com/problems/sort-colors) | Medium | Three-way partition |  |
| 2161 | [Partition Array According to Given Pivot](https://leetcode.com/problems/partition-array-according-to-given-pivot) | Medium | Stable partition |  |
| 541 | [Reverse String II](https://leetcode.com/problems/reverse-string-ii) | Easy | Opposite-ends two pointers |  |
| 455 | [Assign Cookies](https://leetcode.com/problems/assign-cookies) | Easy | Sort and match |  |
| 2824 | [Count Pairs Whose Sum is Less than Target](https://leetcode.com/problems/count-pairs-whose-sum-is-less-than-target) | Easy | Opposite-ends counting |  |
| 16 | [3Sum Closest](https://leetcode.com/problems/3sum-closest) | Medium | Fix one, squeeze two |  |
| 18 | [4Sum](https://leetcode.com/problems/4sum) | Medium | Fix one, squeeze two |  |
| 881 | [Boats to Save People](https://leetcode.com/problems/boats-to-save-people) | Medium | Opposite-ends greedy |  |
| 2122 | [Recover the Original Array](https://leetcode.com/problems/recover-the-original-array) | Hard | Sort and match |  |
| 1679 | [Max Number of K-Sum Pairs](https://leetcode.com/problems/max-number-of-k-sum-pairs) | Medium | Opposite-ends two pointers |  |
| 611 | [Valid Triangle Number](https://leetcode.com/problems/valid-triangle-number) | Medium | Opposite-ends counting |  |
| 923 | [3Sum With Multiplicity](https://leetcode.com/problems/3sum-with-multiplicity) | Medium | Fix one, squeeze two |  |
| 1877 | [Minimize Maximum Pair Sum in Array](https://leetcode.com/problems/minimize-maximum-pair-sum-in-array) | Medium | Opposite-ends greedy |  |
| 948 | [Bag of Tokens](https://leetcode.com/problems/bag-of-tokens) | Medium | Opposite-ends greedy |  |
| 1471 | [The k Strongest Values in an Array](https://leetcode.com/problems/the-k-strongest-values-in-an-array) | Medium | Opposite-ends two pointers |  |
| 88 | [Merge Sorted Array](https://leetcode.com/problems/merge-sorted-array) | Easy | Merge two sorted | [Solution](problems/88-merge-sorted-array) |
| 1768 | [Merge Strings Alternately](https://leetcode.com/problems/merge-strings-alternately) | Easy | Merge two sequences |  |
| 844 | [Backspace String Compare](https://leetcode.com/problems/backspace-string-compare) | Easy | Backward two-sequence scan |  |
| 2149 | [Rearrange Array Elements by Sign](https://leetcode.com/problems/rearrange-array-elements-by-sign) | Medium | Read/write pointers |  |
| 443 | [String Compression](https://leetcode.com/problems/string-compression) | Medium | Read/write pointers |  |
| 2938 | [Separate Black and White Balls](https://leetcode.com/problems/separate-black-and-white-balls) | Medium | Running count |  |
| 1861 | [Rotating the Box](https://leetcode.com/problems/rotating-the-box) | Medium | Read/write pointers |  |
| 2109 | [Adding Spaces to a String](https://leetcode.com/problems/adding-spaces-to-a-string) | Medium | Merge two sequences |  |
| 809 | [Expressive Words](https://leetcode.com/problems/expressive-words) | Medium | Run lengths |  |
| 524 | [Longest Word in Dictionary through Deleting](https://leetcode.com/problems/longest-word-in-dictionary-through-deleting) | Medium | Subsequence check |  |
| 522 | [Longest Uncommon Subsequence II](https://leetcode.com/problems/longest-uncommon-subsequence-ii) | Medium | Subsequence check |  |
| 2337 | [Move Pieces to Obtain a String](https://leetcode.com/problems/move-pieces-to-obtain-a-string) | Medium | Merge two sequences |  |
| 777 | [Swap Adjacent in LR String](https://leetcode.com/problems/swap-adjacent-in-lr-string) | Medium | Merge two sequences |  |
| 165 | [Compare Version Numbers](https://leetcode.com/problems/compare-version-numbers) | Medium | Merge two sequences |  |
| 28 | [Find the Index of the First Occurrence in a String](https://leetcode.com/problems/find-the-index-of-the-first-occurrence-in-a-string) | Easy | String matching | [Solution](problems/28-index-of-first-occurrence) |
| 392 | [Is Subsequence](https://leetcode.com/problems/is-subsequence) | Easy | Subsequence check | [Solution](problems/392-is-subsequence) |
| 202 | [Happy Number](https://leetcode.com/problems/happy-number) | Easy | Fast and slow pointers |  |
| 457 | [Circular Array Loop](https://leetcode.com/problems/circular-array-loop) | Medium | Fast and slow pointers |  |
| 189 | [Rotate Array](https://leetcode.com/problems/rotate-array) | Medium | Reverse twice | [Solution](problems/189-rotate-array) |
| 31 | [Next Permutation](https://leetcode.com/problems/next-permutation) | Medium | Next permutation |  |
| 1163 | [Last Substring in Lexicographical Order](https://leetcode.com/problems/last-substring-in-lexicographical-order) | Hard | Candidate comparison |  |
| 556 | [Next Greater Element III](https://leetcode.com/problems/next-greater-element-iii) | Medium | Next permutation |  |
| 1850 | [Minimum Adjacent Swaps to Reach the Kth Smallest Number](https://leetcode.com/problems/minimum-adjacent-swaps-to-reach-the-kth-smallest-number) | Medium | Next permutation |  |
| 481 | [Magical String](https://leetcode.com/problems/magical-string) | Medium | Read/write pointers |  |
| 763 | [Partition Labels](https://leetcode.com/problems/partition-labels) | Medium | Range cover sweep |  |
| 795 | [Number of Subarrays with Bounded Maximum](https://leetcode.com/problems/number-of-subarrays-with-bounded-maximum) | Medium | Last-seen indices |  |
| 1963 | [Minimum Number of Swaps to Make the String Balanced](https://leetcode.com/problems/minimum-number-of-swaps-to-make-the-string-balanced) | Medium | Running balance |  |
| 3403 | [Find the Lexicographically Largest String From the Box I](https://leetcode.com/problems/find-the-lexicographically-largest-string-from-the-box-i) | Medium | Candidate comparison |  |

</details>

### Sliding Window

<details>
<summary>48 problems, 2 solved</summary>

| # | Problem | Difficulty | Technique | Solution |
| ---: | --- | --- | --- | --- |
| 643 | [Maximum Average Subarray I](https://leetcode.com/problems/maximum-average-subarray-i) | Easy | Fixed sliding window |  |
| 2379 | [Minimum Recolors to Get K Consecutive Black Blocks](https://leetcode.com/problems/minimum-recolors-to-get-k-consecutive-black-blocks) | Easy | Fixed sliding window |  |
| 1652 | [Defuse the Bomb](https://leetcode.com/problems/defuse-the-bomb) | Easy | Fixed sliding window |  |
| 567 | [Permutation in String](https://leetcode.com/problems/permutation-in-string) | Medium | Fixed window with counts | [Solution](problems/567-permutation-in-string) |
| 438 | [Find All Anagrams in a String](https://leetcode.com/problems/find-all-anagrams-in-a-string) | Medium | Fixed window with counts | [Solution](problems/438-find-all-anagrams) |
| 2461 | [Maximum Sum of Distinct Subarrays With Length K](https://leetcode.com/problems/maximum-sum-of-distinct-subarrays-with-length-k) | Medium | Fixed window with counts |  |
| 30 | [Substring with Concatenation of All Words](https://leetcode.com/problems/substring-with-concatenation-of-all-words) | Hard | Fixed window with counts |  |
| 2269 | [Find the K-Beauty of a Number](https://leetcode.com/problems/find-the-k-beauty-of-a-number) | Easy | Fixed sliding window |  |
| 219 | [Contains Duplicate II](https://leetcode.com/problems/contains-duplicate-ii) | Easy | Fixed window with counts |  |
| 1423 | [Maximum Points You Can Obtain from Cards](https://leetcode.com/problems/maximum-points-you-can-obtain-from-cards) | Medium | Complement window |  |
| 187 | [Repeated DNA Sequences](https://leetcode.com/problems/repeated-dna-sequences) | Medium | Fixed window with counts |  |
| 1888 | [Minimum Number of Flips to Make the Binary String Alternating](https://leetcode.com/problems/minimum-number-of-flips-to-make-the-binary-string-alternating) | Medium | Fixed sliding window |  |
| 3208 | [Alternating Groups II](https://leetcode.com/problems/alternating-groups-ii) | Medium | Run lengths |  |
| 658 | [Find K Closest Elements](https://leetcode.com/problems/find-k-closest-elements) | Medium | Binary search on window start |  |
| 3090 | [Maximum Length Substring With Two Occurrences](https://leetcode.com/problems/maximum-length-substring-with-two-occurrences) | Easy | Variable window (longest) |  |
| 594 | [Longest Harmonious Subsequence](https://leetcode.com/problems/longest-harmonious-subsequence) | Easy | Frequency map |  |
| 1763 | [Longest Nice Substring](https://leetcode.com/problems/longest-nice-substring) | Easy | Divide on a bad char |  |
| 3 | [Longest Substring Without Repeating Characters](https://leetcode.com/problems/longest-substring-without-repeating-characters) | Medium | Variable window (longest) |  |
| 424 | [Longest Repeating Character Replacement](https://leetcode.com/problems/longest-repeating-character-replacement) | Medium | Variable window (longest) |  |
| 904 | [Fruit Into Baskets](https://leetcode.com/problems/fruit-into-baskets) | Medium | Variable window (longest) |  |
| 1044 | [Longest Duplicate Substring](https://leetcode.com/problems/longest-duplicate-substring) | Hard | Binary search on answer |  |
| 1004 | [Max Consecutive Ones III](https://leetcode.com/problems/max-consecutive-ones-iii) | Medium | Variable window (longest) |  |
| 1493 | [Longest Subarray of 1's After Deleting One Element](https://leetcode.com/problems/longest-subarray-of-1s-after-deleting-one-element) | Medium | Variable window (longest) |  |
| 1695 | [Maximum Erasure Value](https://leetcode.com/problems/maximum-erasure-value) | Medium | Variable window (longest) |  |
| 2401 | [Longest Nice Subarray](https://leetcode.com/problems/longest-nice-subarray) | Medium | Variable window (longest) |  |
| 1838 | [Frequency of the Most Frequent Element](https://leetcode.com/problems/frequency-of-the-most-frequent-element) | Medium | Variable window (longest) |  |
| 2779 | [Maximum Beauty of an Array After Applying Operation](https://leetcode.com/problems/maximum-beauty-of-an-array-after-applying-operation) | Medium | Variable window (longest) |  |
| 3346 | [Maximum Frequency of an Element After Performing Operations I](https://leetcode.com/problems/maximum-frequency-of-an-element-after-performing-operations-i) | Medium | Variable window (longest) |  |
| 395 | [Longest Substring with At Least K Repeating Characters](https://leetcode.com/problems/longest-substring-with-at-least-k-repeating-characters) | Medium | Variable window (longest) |  |
| 2981 | [Find Longest Special Substring That Occurs Thrice I](https://leetcode.com/problems/find-longest-special-substring-that-occurs-thrice-i) | Medium | Run lengths |  |
| 2982 | [Find Longest Special Substring That Occurs Thrice II](https://leetcode.com/problems/find-longest-special-substring-that-occurs-thrice-ii) | Medium | Run lengths |  |
| 1658 | [Minimum Operations to Reduce X to Zero](https://leetcode.com/problems/minimum-operations-to-reduce-x-to-zero) | Medium | Complement window |  |
| 1871 | [Jump Game VII](https://leetcode.com/problems/jump-game-vii) | Medium | Sliding window DP |  |
| 1248 | [Count Number of Nice Subarrays](https://leetcode.com/problems/count-number-of-nice-subarrays) | Medium | At-most-K counting |  |
| 1358 | [Number of Substrings Containing All Three Characters](https://leetcode.com/problems/number-of-substrings-containing-all-three-characters) | Medium | Variable window (counting) |  |
| 3318 | [Find X-Sum of All K-Long Subarrays I](https://leetcode.com/problems/find-x-sum-of-all-k-long-subarrays-i) | Easy | Fixed window with counts |  |
| 1984 | [Minimum Difference Between Highest and Lowest of K Scores](https://leetcode.com/problems/minimum-difference-between-highest-and-lowest-of-k-scores) | Easy | Fixed sliding window |  |
| 3411 | [Maximum Subarray With Equal Products](https://leetcode.com/problems/maximum-subarray-with-equal-products) | Easy | Expand from each start |  |
| 209 | [Minimum Size Subarray Sum](https://leetcode.com/problems/minimum-size-subarray-sum) | Medium | Variable window (shortest) |  |
| 713 | [Subarray Product Less Than K](https://leetcode.com/problems/subarray-product-less-than-k) | Medium | Variable window (counting) |  |
| 930 | [Binary Subarrays With Sum](https://leetcode.com/problems/binary-subarrays-with-sum) | Medium | At-most-K counting |  |
| 76 | [Minimum Window Substring](https://leetcode.com/problems/minimum-window-substring) | Hard | Variable window (shortest) |  |
| 2260 | [Minimum Consecutive Cards to Pick Up](https://leetcode.com/problems/minimum-consecutive-cards-to-pick-up) | Medium | Last-seen indices |  |
| 1477 | [Find Two Non-overlapping Sub-arrays Each With Target Sum](https://leetcode.com/problems/find-two-non-overlapping-sub-arrays-each-with-target-sum) | Medium | Prefix best |  |
| 1016 | [Binary String With Substrings Representing 1 To N](https://leetcode.com/problems/binary-string-with-substrings-representing-1-to-n) | Medium | String matching |  |
| 3191 | [Minimum Operations to Make Binary Array Elements Equal to One I](https://leetcode.com/problems/minimum-operations-to-make-binary-array-elements-equal-to-one-i) | Medium | Greedy flip |  |
| 837 | [New 21 Game](https://leetcode.com/problems/new-21-game) | Medium | Sliding window DP |  |
| 992 | [Subarrays with K Different Integers](https://leetcode.com/problems/subarrays-with-k-different-integers) | Hard | At-most-K counting |  |

</details>

### Prefix Sum

<details>
<summary>33 problems, 0 solved</summary>

| # | Problem | Difficulty | Technique | Solution |
| ---: | --- | --- | --- | --- |
| 1480 | [Running Sum of 1d Array](https://leetcode.com/problems/running-sum-of-1d-array) | Easy | Prefix sum |  |
| 303 | [Range Sum Query - Immutable](https://leetcode.com/problems/range-sum-query-immutable) | Easy | Prefix sum |  |
| 1732 | [Find the Highest Altitude](https://leetcode.com/problems/find-the-highest-altitude) | Easy | Prefix sum |  |
| 724 | [Find Pivot Index](https://leetcode.com/problems/find-pivot-index) | Easy | Prefix sum |  |
| 238 | [Product of Array Except Self](https://leetcode.com/problems/product-of-array-except-self) | Medium | Prefix and suffix |  |
| 1769 | [Minimum Number of Operations to Move All Balls to Each Box](https://leetcode.com/problems/minimum-number-of-operations-to-move-all-balls-to-each-box) | Medium | Prefix and suffix |  |
| 304 | [Range Sum Query 2D - Immutable](https://leetcode.com/problems/range-sum-query-2d-immutable) | Medium | 2D prefix sum |  |
| 1314 | [Matrix Block Sum](https://leetcode.com/problems/matrix-block-sum) | Medium | 2D prefix sum |  |
| 1352 | [Product of the Last K Numbers](https://leetcode.com/problems/product-of-the-last-k-numbers) | Medium | Prefix sum |  |
| 1737 | [Change Minimum Characters to Satisfy One of Three Conditions](https://leetcode.com/problems/change-minimum-characters-to-satisfy-one-of-three-conditions) | Medium | Prefix sum |  |
| 3698 | [Split Array With Minimum Difference](https://leetcode.com/problems/split-array-with-minimum-difference) | Medium | Prefix and suffix |  |
| 3494 | [Find the Minimum Amount of Time to Brew Potions](https://leetcode.com/problems/find-the-minimum-amount-of-time-to-brew-potions) | Medium | Prefix sum |  |
| 525 | [Contiguous Array](https://leetcode.com/problems/contiguous-array) | Medium | Prefix sum + hash map |  |
| 974 | [Subarray Sums Divisible by K](https://leetcode.com/problems/subarray-sums-divisible-by-k) | Medium | Prefix sum + hash map |  |
| 2574 | [Left and Right Sum Differences](https://leetcode.com/problems/left-and-right-sum-differences) | Easy | Prefix and suffix |  |
| 1422 | [Maximum Score After Splitting a String](https://leetcode.com/problems/maximum-score-after-splitting-a-string) | Easy | Prefix and suffix |  |
| 3028 | [Ant on the Boundary](https://leetcode.com/problems/ant-on-the-boundary) | Easy | Prefix sum |  |
| 1524 | [Number of Sub-arrays With Odd Sum](https://leetcode.com/problems/number-of-sub-arrays-with-odd-sum) | Medium | Prefix sum + hash map |  |
| 560 | [Subarray Sum Equals K](https://leetcode.com/problems/subarray-sum-equals-k) | Medium | Prefix sum + hash map |  |
| 523 | [Continuous Subarray Sum](https://leetcode.com/problems/continuous-subarray-sum) | Medium | Prefix sum + hash map |  |
| 2025 | [Maximum Number of Ways to Partition an Array](https://leetcode.com/problems/maximum-number-of-ways-to-partition-an-array) | Hard | Prefix sum + hash map |  |
| 1854 | [Maximum Population Year](https://leetcode.com/problems/maximum-population-year) | Easy | Difference array |  |
| 1590 | [Make Sum Divisible by P](https://leetcode.com/problems/make-sum-divisible-by-p) | Medium | Prefix sum + hash map |  |
| 3026 | [Maximum Good Subarray Sum](https://leetcode.com/problems/maximum-good-subarray-sum) | Medium | Prefix sum + hash map |  |
| 1906 | [Minimum Absolute Difference Queries](https://leetcode.com/problems/minimum-absolute-difference-queries) | Medium | Prefix sum |  |
| 3756 | [Concatenate Non-Zero Digits and Multiply by Sum II](https://leetcode.com/problems/concatenate-non-zero-digits-and-multiply-by-sum-ii) | Medium | Prefix sum |  |
| 2155 | [All Divisions With the Highest Score of a Binary Array](https://leetcode.com/problems/all-divisions-with-the-highest-score-of-a-binary-array) | Medium | Prefix and suffix |  |
| 1109 | [Corporate Flight Bookings](https://leetcode.com/problems/corporate-flight-bookings) | Medium | Difference array |  |
| 1094 | [Car Pooling](https://leetcode.com/problems/car-pooling) | Medium | Difference array |  |
| 3355 | [Zero Array Transformation I](https://leetcode.com/problems/zero-array-transformation-i) | Medium | Difference array |  |
| 2381 | [Shifting Letters II](https://leetcode.com/problems/shifting-letters-ii) | Medium | Difference array |  |
| 1943 | [Describe the Painting](https://leetcode.com/problems/describe-the-painting) | Medium | Difference array |  |
| 2536 | [Increment Submatrices by One](https://leetcode.com/problems/increment-submatrices-by-one) | Medium | Difference array |  |

</details>

### Stack & Queue

<details>
<summary>22 problems, 2 solved</summary>

| # | Problem | Difficulty | Technique | Solution |
| ---: | --- | --- | --- | --- |
| 20 | [Valid Parentheses](https://leetcode.com/problems/valid-parentheses) | Easy | Stack matching | [Solution](problems/20-valid-parentheses) |
| 921 | [Minimum Add to Make Parentheses Valid](https://leetcode.com/problems/minimum-add-to-make-parentheses-valid) | Medium | Running balance |  |
| 1249 | [Minimum Remove to Make Valid Parentheses](https://leetcode.com/problems/minimum-remove-to-make-valid-parentheses) | Medium | Stack matching |  |
| 1441 | [Build an Array With Stack Operations](https://leetcode.com/problems/build-an-array-with-stack-operations) | Medium | Stack simulation |  |
| 1910 | [Remove All Occurrences of a Substring](https://leetcode.com/problems/remove-all-occurrences-of-a-substring) | Medium | Stack undo |  |
| 1209 | [Remove All Adjacent Duplicates in String II](https://leetcode.com/problems/remove-all-adjacent-duplicates-in-string-ii) | Medium | Stack undo |  |
| 71 | [Simplify Path](https://leetcode.com/problems/simplify-path) | Medium | Stack undo |  |
| 946 | [Validate Stack Sequences](https://leetcode.com/problems/validate-stack-sequences) | Medium | Stack simulation |  |
| 155 | [Min Stack](https://leetcode.com/problems/min-stack) | Medium | Augmented stack |  |
| 1381 | [Design a Stack With Increment Operation](https://leetcode.com/problems/design-a-stack-with-increment-operation) | Medium | Augmented stack |  |
| 735 | [Asteroid Collision](https://leetcode.com/problems/asteroid-collision) | Medium | Stack simulation |  |
| 636 | [Exclusive Time of Functions](https://leetcode.com/problems/exclusive-time-of-functions) | Medium | Stack of open calls |  |
| 388 | [Longest Absolute File Path](https://leetcode.com/problems/longest-absolute-file-path) | Medium | Stack of open calls |  |
| 950 | [Reveal Cards In Increasing Order](https://leetcode.com/problems/reveal-cards-in-increasing-order) | Medium | Queue simulation |  |
| 726 | [Number of Atoms](https://leetcode.com/problems/number-of-atoms) | Hard | Nested decoding stack |  |
| 387 | [First Unique Character in a String](https://leetcode.com/problems/first-unique-character-in-a-string) | Easy | Frequency map | [Solution](problems/387-first-unique-character) |
| 232 | [Implement Queue using Stacks](https://leetcode.com/problems/implement-queue-using-stacks) | Easy | Two-stack queue |  |
| 225 | [Implement Stack using Queues](https://leetcode.com/problems/implement-stack-using-queues) | Easy | Queue simulation |  |
| 150 | [Evaluate Reverse Polish Notation](https://leetcode.com/problems/evaluate-reverse-polish-notation) | Medium | Expression stack |  |
| 394 | [Decode String](https://leetcode.com/problems/decode-string) | Medium | Nested decoding stack |  |
| 227 | [Basic Calculator II](https://leetcode.com/problems/basic-calculator-ii) | Medium | Expression stack |  |
| 224 | [Basic Calculator](https://leetcode.com/problems/basic-calculator) | Hard | Expression stack |  |

</details>

### Monotonic Stack / Queue

<details>
<summary>28 problems, 0 solved</summary>

| # | Problem | Difficulty | Technique | Solution |
| ---: | --- | --- | --- | --- |
| 496 | [Next Greater Element I](https://leetcode.com/problems/next-greater-element-i) | Easy | Monotonic stack (next greater or smaller) |  |
| 1475 | [Final Prices With a Special Discount in a Shop](https://leetcode.com/problems/final-prices-with-a-special-discount-in-a-shop) | Easy | Monotonic stack (next greater or smaller) |  |
| 739 | [Daily Temperatures](https://leetcode.com/problems/daily-temperatures) | Medium | Monotonic stack (next greater or smaller) |  |
| 503 | [Next Greater Element II](https://leetcode.com/problems/next-greater-element-ii) | Medium | Monotonic stack (next greater or smaller) |  |
| 901 | [Online Stock Span](https://leetcode.com/problems/online-stock-span) | Medium | Monotonic stack (next greater or smaller) |  |
| 853 | [Car Fleet](https://leetcode.com/problems/car-fleet) | Medium | Monotonic stack (fleets) |  |
| 962 | [Maximum Width Ramp](https://leetcode.com/problems/maximum-width-ramp) | Medium | Monotonic stack (candidates) |  |
| 1996 | [The Number of Weak Characters in the Game](https://leetcode.com/problems/the-number-of-weak-characters-in-the-game) | Medium | Sort then greedy |  |
| 456 | [132 Pattern](https://leetcode.com/problems/132-pattern) | Medium | Monotonic stack (next greater or smaller) |  |
| 581 | [Shortest Unsorted Continuous Subarray](https://leetcode.com/problems/shortest-unsorted-continuous-subarray) | Medium | Prefix and suffix |  |
| 1944 | [Number of Visible People in a Queue](https://leetcode.com/problems/number-of-visible-people-in-a-queue) | Hard | Monotonic stack (next greater or smaller) |  |
| 402 | [Remove K Digits](https://leetcode.com/problems/remove-k-digits) | Medium | Monotonic stack (greedy removal) |  |
| 316 | [Remove Duplicate Letters](https://leetcode.com/problems/remove-duplicate-letters) | Medium | Monotonic stack (greedy removal) |  |
| 1081 | [Smallest Subsequence of Distinct Characters](https://leetcode.com/problems/smallest-subsequence-of-distinct-characters) | Medium | Monotonic stack (greedy removal) |  |
| 1673 | [Find the Most Competitive Subsequence](https://leetcode.com/problems/find-the-most-competitive-subsequence) | Medium | Monotonic stack (greedy removal) |  |
| 1526 | [Minimum Number of Increments on Subarrays to Form a Target Array](https://leetcode.com/problems/minimum-number-of-increments-on-subarrays-to-form-a-target-array) | Hard | Rises count |  |
| 769 | [Max Chunks To Make Sorted](https://leetcode.com/problems/max-chunks-to-make-sorted) | Medium | Prefix max |  |
| 907 | [Sum of Subarray Minimums](https://leetcode.com/problems/sum-of-subarray-minimums) | Medium | Contribution counting |  |
| 2104 | [Sum of Subarray Ranges](https://leetcode.com/problems/sum-of-subarray-ranges) | Medium | Contribution counting |  |
| 1504 | [Count Submatrices With All Ones](https://leetcode.com/problems/count-submatrices-with-all-ones) | Medium | Histogram stack |  |
| 1130 | [Minimum Cost Tree From Leaf Values](https://leetcode.com/problems/minimum-cost-tree-from-leaf-values) | Medium | Monotonic stack (greedy removal) |  |
| 84 | [Largest Rectangle in Histogram](https://leetcode.com/problems/largest-rectangle-in-histogram) | Hard | Histogram stack |  |
| 1574 | [Shortest Subarray to be Removed to Make Array Sorted](https://leetcode.com/problems/shortest-subarray-to-be-removed-to-make-array-sorted) | Medium | Prefix and suffix |  |
| 1438 | [Longest Continuous Subarray With Absolute Diff Less Than or Equal to Limit](https://leetcode.com/problems/longest-continuous-subarray-with-absolute-diff-less-than-or-equal-to-limit) | Medium | Monotonic deque |  |
| 2762 | [Continuous Subarrays](https://leetcode.com/problems/continuous-subarrays) | Medium | Monotonic deque |  |
| 3578 | [Count Partitions With Max-Min Difference at Most K](https://leetcode.com/problems/count-partitions-with-max-min-difference-at-most-k) | Medium | Monotonic deque |  |
| 1696 | [Jump Game VI](https://leetcode.com/problems/jump-game-vi) | Medium | Monotonic deque |  |
| 239 | [Sliding Window Maximum](https://leetcode.com/problems/sliding-window-maximum) | Hard | Monotonic deque |  |

</details>

### Binary Search

<details>
<summary>74 problems, 7 solved</summary>

| # | Problem | Difficulty | Technique | Solution |
| ---: | --- | --- | --- | --- |
| 704 | [Binary Search](https://leetcode.com/problems/binary-search) | Easy | Classic binary search | [Solution](problems/704-binary-search) |
| 34 | [Find First and Last Position of Element in Sorted Array](https://leetcode.com/problems/find-first-and-last-position-of-element-in-sorted-array) | Medium | Lower and upper bound |  |
| 74 | [Search a 2D Matrix](https://leetcode.com/problems/search-a-2d-matrix) | Medium | Classic binary search |  |
| 240 | [Search a 2D Matrix II](https://leetcode.com/problems/search-a-2d-matrix-ii) | Medium | Staircase search |  |
| 540 | [Single Element in a Sorted Array](https://leetcode.com/problems/single-element-in-a-sorted-array) | Medium | Binary search on a condition |  |
| 1901 | [Find a Peak Element II](https://leetcode.com/problems/find-a-peak-element-ii) | Medium | Binary search on a slope |  |
| 162 | [Find Peak Element](https://leetcode.com/problems/find-peak-element) | Medium | Binary search on a slope |  |
| 1351 | [Count Negative Numbers in a Sorted Matrix](https://leetcode.com/problems/count-negative-numbers-in-a-sorted-matrix) | Easy | Staircase search |  |
| 1608 | [Special Array With X Elements Greater Than or Equal X](https://leetcode.com/problems/special-array-with-x-elements-greater-than-or-equal-x) | Easy | Binary search on answer |  |
| 1539 | [Kth Missing Positive Number](https://leetcode.com/problems/kth-missing-positive-number) | Easy | Binary search on a condition |  |
| 33 | [Search in Rotated Sorted Array](https://leetcode.com/problems/search-in-rotated-sorted-array) | Medium | Rotated binary search |  |
| 153 | [Find Minimum in Rotated Sorted Array](https://leetcode.com/problems/find-minimum-in-rotated-sorted-array) | Medium | Rotated binary search |  |
| 81 | [Search in Rotated Sorted Array II](https://leetcode.com/problems/search-in-rotated-sorted-array-ii) | Medium | Rotated binary search |  |
| 154 | [Find Minimum in Rotated Sorted Array II](https://leetcode.com/problems/find-minimum-in-rotated-sorted-array-ii) | Hard | Rotated binary search |  |
| 852 | [Peak Index in a Mountain Array](https://leetcode.com/problems/peak-index-in-a-mountain-array) | Medium | Binary search on a slope |  |
| 2594 | [Minimum Time to Repair Cars](https://leetcode.com/problems/minimum-time-to-repair-cars) | Medium | Binary search on answer |  |
| 2616 | [Minimize the Maximum Difference of Pairs](https://leetcode.com/problems/minimize-the-maximum-difference-of-pairs) | Medium | Binary search on answer |  |
| 2560 | [House Robber IV](https://leetcode.com/problems/house-robber-iv) | Medium | Binary search on answer |  |
| 2498 | [Frog Jump II](https://leetcode.com/problems/frog-jump-ii) | Medium | Alternate picks |  |
| 3453 | [Separate Squares I](https://leetcode.com/problems/separate-squares-i) | Medium | Binary search on answer |  |
| 1300 | [Sum of Mutated Array Closest to Target](https://leetcode.com/problems/sum-of-mutated-array-closest-to-target) | Medium | Binary search on answer |  |
| 349 | [Intersection of Two Arrays](https://leetcode.com/problems/intersection-of-two-arrays) | Easy | Seen set | [Solution](problems/349-intersect-arrays) |
| 350 | [Intersection of Two Arrays II](https://leetcode.com/problems/intersection-of-two-arrays-ii) | Easy | Frequency map | [Solution](problems/350-intersect-arrays-II) |
| 888 | [Fair Candy Swap](https://leetcode.com/problems/fair-candy-swap) | Easy | Complement lookup |  |
| 875 | [Koko Eating Bananas](https://leetcode.com/problems/koko-eating-bananas) | Medium | Binary search on answer |  |
| 1011 | [Capacity To Ship Packages Within D Days](https://leetcode.com/problems/capacity-to-ship-packages-within-d-days) | Medium | Binary search on answer |  |
| 1482 | [Minimum Number of Days to Make m Bouquets](https://leetcode.com/problems/minimum-number-of-days-to-make-m-bouquets) | Medium | Binary search on answer |  |
| 410 | [Split Array Largest Sum](https://leetcode.com/problems/split-array-largest-sum) | Hard | Binary search on answer |  |
| 2540 | [Minimum Common Value](https://leetcode.com/problems/minimum-common-value) | Easy | Merge two sorted |  |
| 2389 | [Longest Subsequence With Limited Sum](https://leetcode.com/problems/longest-subsequence-with-limited-sum) | Easy | Prefix sum + bisect |  |
| 3633 | [Earliest Finish Time for Land and Water Rides I](https://leetcode.com/problems/earliest-finish-time-for-land-and-water-rides-i) | Easy | Prefix best |  |
| 1283 | [Find the Smallest Divisor Given a Threshold](https://leetcode.com/problems/find-the-smallest-divisor-given-a-threshold) | Medium | Binary search on answer |  |
| 287 | [Find the Duplicate Number](https://leetcode.com/problems/find-the-duplicate-number) | Medium | Binary search on a condition |  |
| 2226 | [Maximum Candies Allocated to K Children](https://leetcode.com/problems/maximum-candies-allocated-to-k-children) | Medium | Binary search on answer |  |
| 1970 | [Last Day Where You Can Still Cross](https://leetcode.com/problems/last-day-where-you-can-still-cross) | Hard | Binary search on answer |  |
| 441 | [Arranging Coins](https://leetcode.com/problems/arranging-coins) | Easy | Binary search on answer |  |
| 2089 | [Find Target Indices After Sorting Array](https://leetcode.com/problems/find-target-indices-after-sorting-array) | Easy | Frequency map |  |
| 2529 | [Maximum Count of Positive Integer and Negative Integer](https://leetcode.com/problems/maximum-count-of-positive-integer-and-negative-integer) | Easy | Lower and upper bound |  |
| 1870 | [Minimum Speed to Arrive on Time](https://leetcode.com/problems/minimum-speed-to-arrive-on-time) | Medium | Binary search on answer |  |
| 1552 | [Magnetic Force Between Two Balls](https://leetcode.com/problems/magnetic-force-between-two-balls) | Medium | Binary search on answer |  |
| 1760 | [Minimum Limit of Balls in a Bag](https://leetcode.com/problems/minimum-limit-of-balls-in-a-bag) | Medium | Binary search on answer |  |
| 483 | [Smallest Good Base](https://leetcode.com/problems/smallest-good-base) | Hard | Binary search on answer |  |
| 3007 | [Maximum Number That Sum of the Prices Is Less Than or Equal to K](https://leetcode.com/problems/maximum-number-that-sum-of-the-prices-is-less-than-or-equal-to-k) | Medium | Binary search on answer |  |
| 1292 | [Maximum Side Length of a Square with Sum Less than or Equal to Threshold](https://leetcode.com/problems/maximum-side-length-of-a-square-with-sum-less-than-or-equal-to-threshold) | Medium | Binary search on answer |  |
| 2563 | [Count the Number of Fair Pairs](https://leetcode.com/problems/count-the-number-of-fair-pairs) | Medium | Prefix sum + bisect |  |
| 1498 | [Number of Subsequences That Satisfy the Given Sum Condition](https://leetcode.com/problems/number-of-subsequences-that-satisfy-the-given-sum-condition) | Medium | Opposite-ends counting |  |
| 633 | [Sum of Square Numbers](https://leetcode.com/problems/sum-of-square-numbers) | Medium | Opposite-ends two pointers |  |
| 475 | [Heaters](https://leetcode.com/problems/heaters) | Medium | Bisect nearest |  |
| 1170 | [Compare Strings by Frequency of the Smallest Character](https://leetcode.com/problems/compare-strings-by-frequency-of-the-smallest-character) | Medium | Prefix sum + bisect |  |
| 1182 | [Shortest Distance to Target Color](https://leetcode.com/problems/shortest-distance-to-target-color) | Medium | Bisect nearest |  |
| 2601 | [Prime Subtraction Operation](https://leetcode.com/problems/prime-subtraction-operation) | Medium | Bisect nearest |  |
| 3350 | [Adjacent Increasing Subarrays Detection II](https://leetcode.com/problems/adjacent-increasing-subarrays-detection-ii) | Medium | Run lengths |  |
| 1237 | [Find Positive Integer Solution for a Given Equation](https://leetcode.com/problems/find-positive-integer-solution-for-a-given-equation) | Medium | Staircase search |  |
| 400 | [Nth Digit](https://leetcode.com/problems/nth-digit) | Medium | Digit grouping |  |
| 1508 | [Range Sum of Sorted Subarray Sums](https://leetcode.com/problems/range-sum-of-sorted-subarray-sums) | Medium | Binary search on answer |  |
| 2332 | [The Latest Time to Catch a Bus](https://leetcode.com/problems/the-latest-time-to-catch-a-bus) | Medium | Sort and match |  |
| 2967 | [Minimum Cost to Make Array Equalindromic](https://leetcode.com/problems/minimum-cost-to-make-array-equalindromic) | Medium | Bisect nearest |  |
| 532 | [K-diff Pairs in an Array](https://leetcode.com/problems/k-diff-pairs-in-an-array) | Medium | Complement lookup |  |
| 3532 | [Path Existence Queries in a Graph I](https://leetcode.com/problems/path-existence-queries-in-a-graph-i) | Medium | Component labels |  |
| 1095 | [Find in Mountain Array](https://leetcode.com/problems/find-in-mountain-array) | Hard | Binary search on a slope |  |
| 744 | [Find Smallest Letter Greater Than Target](https://leetcode.com/problems/find-smallest-letter-greater-than-target) | Easy | Lower and upper bound |  |
| 69 | [Sqrt(x)](https://leetcode.com/problems/sqrtx) | Easy | Binary search on answer | [Solution](problems/69-sqrt) |
| 367 | [Valid Perfect Square](https://leetcode.com/problems/valid-perfect-square) | Easy | Classic binary search | [Solution](problems/367-valid-perfect-square) |
| 981 | [Time Based Key-Value Store](https://leetcode.com/problems/time-based-key-value-store) | Medium | Bisect over history |  |
| 1146 | [Snapshot Array](https://leetcode.com/problems/snapshot-array) | Medium | Bisect over history |  |
| 911 | [Online Election](https://leetcode.com/problems/online-election) | Medium | Bisect over history |  |
| 4 | [Median of Two Sorted Arrays](https://leetcode.com/problems/median-of-two-sorted-arrays) | Hard | Partition binary search |  |
| 35 | [Search Insert Position](https://leetcode.com/problems/search-insert-position) | Easy | Lower and upper bound | [Solution](problems/35-search-insert-position) |
| 374 | [Guess Number Higher or Lower](https://leetcode.com/problems/guess-number-higher-or-lower) | Easy | Classic binary search |  |
| 278 | [First Bad Version](https://leetcode.com/problems/first-bad-version) | Easy | Binary search on a condition | [Solution](problems/278-first-bad-version) |
| 528 | [Random Pick with Weight](https://leetcode.com/problems/random-pick-with-weight) | Medium | Prefix sum + bisect |  |
| 1562 | [Find Latest Group of Size M](https://leetcode.com/problems/find-latest-group-of-size-m) | Medium | Run lengths |  |
| 3356 | [Zero Array Transformation II](https://leetcode.com/problems/zero-array-transformation-ii) | Medium | Binary search on answer |  |
| 1235 | [Maximum Profit in Job Scheduling](https://leetcode.com/problems/maximum-profit-in-job-scheduling) | Hard | DP with bisect |  |

</details>

### Linked List

<details>
<summary>30 problems, 2 solved</summary>

| # | Problem | Difficulty | Technique | Solution |
| ---: | --- | --- | --- | --- |
| 206 | [Reverse Linked List](https://leetcode.com/problems/reverse-linked-list) | Easy | Reverse a linked list | [Solution](problems/206-reverse-linked-list) |
| 21 | [Merge Two Sorted Lists](https://leetcode.com/problems/merge-two-sorted-lists) | Easy | Merge two sorted | [Solution](problems/21-merge-sorted-linked-lists) |
| 83 | [Remove Duplicates from Sorted List](https://leetcode.com/problems/remove-duplicates-from-sorted-list) | Easy | Pointer rewiring |  |
| 203 | [Remove Linked List Elements](https://leetcode.com/problems/remove-linked-list-elements) | Easy | Dummy head |  |
| 92 | [Reverse Linked List II](https://leetcode.com/problems/reverse-linked-list-ii) | Medium | Reverse a linked list |  |
| 24 | [Swap Nodes in Pairs](https://leetcode.com/problems/swap-nodes-in-pairs) | Medium | Pointer rewiring |  |
| 2 | [Add Two Numbers](https://leetcode.com/problems/add-two-numbers) | Medium | Digit carry |  |
| 160 | [Intersection of Two Linked Lists](https://leetcode.com/problems/intersection-of-two-linked-lists) | Easy | Two-pointer alignment |  |
| 237 | [Delete Node in a Linked List](https://leetcode.com/problems/delete-node-in-a-linked-list) | Medium | Pointer rewiring |  |
| 147 | [Insertion Sort List](https://leetcode.com/problems/insertion-sort-list) | Medium | Dummy head |  |
| 143 | [Reorder List](https://leetcode.com/problems/reorder-list) | Medium | Split, reverse, merge |  |
| 1721 | [Swapping Nodes in a Linked List](https://leetcode.com/problems/swapping-nodes-in-a-linked-list) | Medium | Gap pointers |  |
| 148 | [Sort List](https://leetcode.com/problems/sort-list) | Medium | Merge sort |  |
| 61 | [Rotate List](https://leetcode.com/problems/rotate-list) | Medium | Pointer rewiring |  |
| 328 | [Odd Even Linked List](https://leetcode.com/problems/odd-even-linked-list) | Medium | Split into chains |  |
| 86 | [Partition List](https://leetcode.com/problems/partition-list) | Medium | Split into chains |  |
| 82 | [Remove Duplicates from Sorted List II](https://leetcode.com/problems/remove-duplicates-from-sorted-list-ii) | Medium | Dummy head |  |
| 3217 | [Delete Nodes From Linked List Present in Array](https://leetcode.com/problems/delete-nodes-from-linked-list-present-in-array) | Medium | Dummy head |  |
| 141 | [Linked List Cycle](https://leetcode.com/problems/linked-list-cycle) | Easy | Fast and slow pointers |  |
| 876 | [Middle of the Linked List](https://leetcode.com/problems/middle-of-the-linked-list) | Easy | Fast and slow pointers |  |
| 234 | [Palindrome Linked List](https://leetcode.com/problems/palindrome-linked-list) | Easy | Split, reverse, merge |  |
| 142 | [Linked List Cycle II](https://leetcode.com/problems/linked-list-cycle-ii) | Medium | Fast and slow pointers |  |
| 19 | [Remove Nth Node From End of List](https://leetcode.com/problems/remove-nth-node-from-end-of-list) | Medium | Gap pointers |  |
| 2095 | [Delete the Middle Node of a Linked List](https://leetcode.com/problems/delete-the-middle-node-of-a-linked-list) | Medium | Fast and slow pointers |  |
| 23 | [Merge k Sorted Lists](https://leetcode.com/problems/merge-k-sorted-lists) | Hard | K-way merge |  |
| 707 | [Design Linked List](https://leetcode.com/problems/design-linked-list) | Medium | Dummy head |  |
| 622 | [Design Circular Queue](https://leetcode.com/problems/design-circular-queue) | Medium | Circular buffer |  |
| 138 | [Copy List with Random Pointer](https://leetcode.com/problems/copy-list-with-random-pointer) | Medium | Clone with a map |  |
| 382 | [Linked List Random Node](https://leetcode.com/problems/linked-list-random-node) | Medium | Reservoir sampling |  |
| 355 | [Design Twitter](https://leetcode.com/problems/design-twitter) | Medium | K-way merge |  |

</details>

### Trees

<details>
<summary>89 problems, 0 solved</summary>

| # | Problem | Difficulty | Technique | Solution |
| ---: | --- | --- | --- | --- |
| 104 | [Maximum Depth of Binary Tree](https://leetcode.com/problems/maximum-depth-of-binary-tree) | Easy | Bottom-up DFS |  |
| 111 | [Minimum Depth of Binary Tree](https://leetcode.com/problems/minimum-depth-of-binary-tree) | Easy | Bottom-up DFS |  |
| 100 | [Same Tree](https://leetcode.com/problems/same-tree) | Easy | Paired DFS |  |
| 101 | [Symmetric Tree](https://leetcode.com/problems/symmetric-tree) | Easy | Paired DFS |  |
| 226 | [Invert Binary Tree](https://leetcode.com/problems/invert-binary-tree) | Easy | Top-down DFS with state |  |
| 110 | [Balanced Binary Tree](https://leetcode.com/problems/balanced-binary-tree) | Easy | Bottom-up DFS |  |
| 543 | [Diameter of Binary Tree](https://leetcode.com/problems/diameter-of-binary-tree) | Easy | Bottom-up DFS with global best |  |
| 617 | [Merge Two Binary Trees](https://leetcode.com/problems/merge-two-binary-trees) | Easy | Paired DFS |  |
| 572 | [Subtree of Another Tree](https://leetcode.com/problems/subtree-of-another-tree) | Easy | Paired DFS |  |
| 2331 | [Evaluate Boolean Binary Tree](https://leetcode.com/problems/evaluate-boolean-binary-tree) | Easy | Bottom-up DFS |  |
| 1325 | [Delete Leaves With a Given Value](https://leetcode.com/problems/delete-leaves-with-a-given-value) | Medium | Post-order pruning |  |
| 1110 | [Delete Nodes And Return Forest](https://leetcode.com/problems/delete-nodes-and-return-forest) | Medium | Post-order pruning |  |
| 951 | [Flip Equivalent Binary Trees](https://leetcode.com/problems/flip-equivalent-binary-trees) | Medium | Paired DFS |  |
| 427 | [Construct Quad Tree](https://leetcode.com/problems/construct-quad-tree) | Medium | Divide into quadrants |  |
| 988 | [Smallest String Starting From Leaf](https://leetcode.com/problems/smallest-string-starting-from-leaf) | Medium | Top-down DFS with path |  |
| 687 | [Longest Univalue Path](https://leetcode.com/problems/longest-univalue-path) | Medium | Bottom-up DFS with global best |  |
| 1339 | [Maximum Product of Splitted Binary Tree](https://leetcode.com/problems/maximum-product-of-splitted-binary-tree) | Medium | Subtree sums |  |
| 979 | [Distribute Coins in Binary Tree](https://leetcode.com/problems/distribute-coins-in-binary-tree) | Medium | Bottom-up DFS with global best |  |
| 337 | [House Robber III](https://leetcode.com/problems/house-robber-iii) | Medium | Tree DP (two values) |  |
| 94 | [Binary Tree Inorder Traversal](https://leetcode.com/problems/binary-tree-inorder-traversal) | Easy | Inorder traversal |  |
| 144 | [Binary Tree Preorder Traversal](https://leetcode.com/problems/binary-tree-preorder-traversal) | Easy | Preorder traversal |  |
| 145 | [Binary Tree Postorder Traversal](https://leetcode.com/problems/binary-tree-postorder-traversal) | Easy | Postorder traversal |  |
| 257 | [Binary Tree Paths](https://leetcode.com/problems/binary-tree-paths) | Easy | Top-down DFS with path |  |
| 1145 | [Binary Tree Coloring Game](https://leetcode.com/problems/binary-tree-coloring-game) | Medium | Subtree sums |  |
| 2925 | [Maximum Score After Applying Operations on a Tree](https://leetcode.com/problems/maximum-score-after-applying-operations-on-a-tree) | Medium | Tree DP (two values) |  |
| 3593 | [Minimum Increments to Equalize Leaf Paths](https://leetcode.com/problems/minimum-increments-to-equalize-leaf-paths) | Medium | Bottom-up DFS |  |
| 173 | [Binary Search Tree Iterator](https://leetcode.com/problems/binary-search-tree-iterator) | Medium | Controlled stack iterator |  |
| 341 | [Flatten Nested List Iterator](https://leetcode.com/problems/flatten-nested-list-iterator) | Medium | Controlled stack iterator |  |
| 2236 | [Root Equals Sum of Children](https://leetcode.com/problems/root-equals-sum-of-children) | Easy | Bottom-up DFS |  |
| 404 | [Sum of Left Leaves](https://leetcode.com/problems/sum-of-left-leaves) | Easy | Top-down DFS with state |  |
| 112 | [Path Sum](https://leetcode.com/problems/path-sum) | Easy | Top-down DFS with state |  |
| 129 | [Sum Root to Leaf Numbers](https://leetcode.com/problems/sum-root-to-leaf-numbers) | Medium | Top-down DFS with state |  |
| 113 | [Path Sum II](https://leetcode.com/problems/path-sum-ii) | Medium | Top-down DFS with path |  |
| 437 | [Path Sum III](https://leetcode.com/problems/path-sum-iii) | Medium | Prefix sum + hash map |  |
| 124 | [Binary Tree Maximum Path Sum](https://leetcode.com/problems/binary-tree-maximum-path-sum) | Hard | Bottom-up DFS with global best |  |
| 331 | [Verify Preorder Serialization of a Binary Tree](https://leetcode.com/problems/verify-preorder-serialization-of-a-binary-tree) | Medium | Slot counting |  |
| 114 | [Flatten Binary Tree to Linked List](https://leetcode.com/problems/flatten-binary-tree-to-linked-list) | Medium | Pointer rewiring on trees |  |
| 1261 | [Find Elements in a Contaminated Binary Tree](https://leetcode.com/problems/find-elements-in-a-contaminated-binary-tree) | Medium | Top-down DFS with state |  |
| 2196 | [Create Binary Tree From Descriptions](https://leetcode.com/problems/create-binary-tree-from-descriptions) | Medium | Build from edges |  |
| 655 | [Print Binary Tree](https://leetcode.com/problems/print-binary-tree) | Medium | Top-down DFS with state |  |
| 102 | [Binary Tree Level Order Traversal](https://leetcode.com/problems/binary-tree-level-order-traversal) | Medium | BFS by level |  |
| 107 | [Binary Tree Level Order Traversal II](https://leetcode.com/problems/binary-tree-level-order-traversal-ii) | Medium | BFS by level |  |
| 700 | [Search in a Binary Search Tree](https://leetcode.com/problems/search-in-a-binary-search-tree) | Easy | BST walk |  |
| 117 | [Populating Next Right Pointers in Each Node II](https://leetcode.com/problems/populating-next-right-pointers-in-each-node-ii) | Medium | BFS by level |  |
| 2415 | [Reverse Odd Levels of Binary Tree](https://leetcode.com/problems/reverse-odd-levels-of-binary-tree) | Medium | BFS by level |  |
| 2641 | [Cousins in Binary Tree II](https://leetcode.com/problems/cousins-in-binary-tree-ii) | Medium | BFS by level |  |
| 958 | [Check Completeness of a Binary Tree](https://leetcode.com/problems/check-completeness-of-a-binary-tree) | Medium | BFS by level |  |
| 919 | [Complete Binary Tree Inserter](https://leetcode.com/problems/complete-binary-tree-inserter) | Medium | BFS by level |  |
| 222 | [Count Complete Tree Nodes](https://leetcode.com/problems/count-complete-tree-nodes) | Medium | Height shortcut |  |
| 103 | [Binary Tree Zigzag Level Order Traversal](https://leetcode.com/problems/binary-tree-zigzag-level-order-traversal) | Medium | BFS by level |  |
| 199 | [Binary Tree Right Side View](https://leetcode.com/problems/binary-tree-right-side-view) | Medium | BFS by level |  |
| 515 | [Find Largest Value in Each Tree Row](https://leetcode.com/problems/find-largest-value-in-each-tree-row) | Medium | BFS by level |  |
| 1161 | [Maximum Level Sum of a Binary Tree](https://leetcode.com/problems/maximum-level-sum-of-a-binary-tree) | Medium | BFS by level |  |
| 1302 | [Deepest Leaves Sum](https://leetcode.com/problems/deepest-leaves-sum) | Medium | BFS by level |  |
| 662 | [Maximum Width of Binary Tree](https://leetcode.com/problems/maximum-width-of-binary-tree) | Medium | BFS with indices |  |
| 116 | [Populating Next Right Pointers in Each Node](https://leetcode.com/problems/populating-next-right-pointers-in-each-node) | Medium | BFS by level |  |
| 938 | [Range Sum of BST](https://leetcode.com/problems/range-sum-of-bst) | Easy | BST walk |  |
| 530 | [Minimum Absolute Difference in BST](https://leetcode.com/problems/minimum-absolute-difference-in-bst) | Easy | Inorder traversal |  |
| 783 | [Minimum Distance Between BST Nodes](https://leetcode.com/problems/minimum-distance-between-bst-nodes) | Easy | Inorder traversal |  |
| 98 | [Validate Binary Search Tree](https://leetcode.com/problems/validate-binary-search-tree) | Medium | BST bounds |  |
| 230 | [Kth Smallest Element in a BST](https://leetcode.com/problems/kth-smallest-element-in-a-bst) | Medium | Inorder traversal |  |
| 235 | [Lowest Common Ancestor of a Binary Search Tree](https://leetcode.com/problems/lowest-common-ancestor-of-a-binary-search-tree) | Medium | BST walk |  |
| 701 | [Insert into a Binary Search Tree](https://leetcode.com/problems/insert-into-a-binary-search-tree) | Medium | BST walk |  |
| 450 | [Delete Node in a BST](https://leetcode.com/problems/delete-node-in-a-bst) | Medium | BST walk |  |
| 99 | [Recover Binary Search Tree](https://leetcode.com/problems/recover-binary-search-tree) | Medium | Inorder traversal |  |
| 1008 | [Construct Binary Search Tree from Preorder Traversal](https://leetcode.com/problems/construct-binary-search-tree-from-preorder-traversal) | Medium | BST bounds |  |
| 109 | [Convert Sorted List to Binary Search Tree](https://leetcode.com/problems/convert-sorted-list-to-binary-search-tree) | Medium | Build from the middle |  |
| 1382 | [Balance a Binary Search Tree](https://leetcode.com/problems/balance-a-binary-search-tree) | Medium | Build from the middle |  |
| 2476 | [Closest Nodes Queries in a Binary Search Tree](https://leetcode.com/problems/closest-nodes-queries-in-a-binary-search-tree) | Medium | Prefix sum + bisect |  |
| 95 | [Unique Binary Search Trees II](https://leetcode.com/problems/unique-binary-search-trees-ii) | Medium | Build all trees |  |
| 96 | [Unique Binary Search Trees](https://leetcode.com/problems/unique-binary-search-trees) | Medium | Catalan DP |  |
| 894 | [All Possible Full Binary Trees](https://leetcode.com/problems/all-possible-full-binary-trees) | Medium | Build all trees |  |
| 652 | [Find Duplicate Subtrees](https://leetcode.com/problems/find-duplicate-subtrees) | Medium | Subtree serialisation |  |
| 236 | [Lowest Common Ancestor of a Binary Tree](https://leetcode.com/problems/lowest-common-ancestor-of-a-binary-tree) | Medium | Bottom-up DFS |  |
| 1123 | [Lowest Common Ancestor of Deepest Leaves](https://leetcode.com/problems/lowest-common-ancestor-of-deepest-leaves) | Medium | Bottom-up DFS |  |
| 863 | [All Nodes Distance K in Binary Tree](https://leetcode.com/problems/all-nodes-distance-k-in-binary-tree) | Medium | Tree as graph BFS |  |
| 501 | [Find Mode in Binary Search Tree](https://leetcode.com/problems/find-mode-in-binary-search-tree) | Easy | Inorder traversal |  |
| 653 | [Two Sum IV - Input is a BST](https://leetcode.com/problems/two-sum-iv-input-is-a-bst) | Easy | Complement lookup |  |
| 108 | [Convert Sorted Array to Binary Search Tree](https://leetcode.com/problems/convert-sorted-array-to-binary-search-tree) | Easy | Build from the middle |  |
| 105 | [Construct Binary Tree from Preorder and Inorder Traversal](https://leetcode.com/problems/construct-binary-tree-from-preorder-and-inorder-traversal) | Medium | Build from traversals |  |
| 106 | [Construct Binary Tree from Inorder and Postorder Traversal](https://leetcode.com/problems/construct-binary-tree-from-inorder-and-postorder-traversal) | Medium | Build from traversals |  |
| 889 | [Construct Binary Tree from Preorder and Postorder Traversal](https://leetcode.com/problems/construct-binary-tree-from-preorder-and-postorder-traversal) | Medium | Build from traversals |  |
| 297 | [Serialize and Deserialize Binary Tree](https://leetcode.com/problems/serialize-and-deserialize-binary-tree) | Hard | Subtree serialisation |  |
| 2096 | [Step-By-Step Directions From a Binary Tree Node to Another](https://leetcode.com/problems/step-by-step-directions-from-a-binary-tree-node-to-another) | Medium | Root paths |  |
| 1530 | [Number of Good Leaf Nodes Pairs](https://leetcode.com/problems/number-of-good-leaf-nodes-pairs) | Medium | Bottom-up DFS with global best |  |
| 1376 | [Time Needed to Inform All Employees](https://leetcode.com/problems/time-needed-to-inform-all-employees) | Medium | Top-down DFS with state |  |
| 690 | [Employee Importance](https://leetcode.com/problems/employee-importance) | Medium | Tree as graph BFS |  |
| 1600 | [Throne Inheritance](https://leetcode.com/problems/throne-inheritance) | Medium | Preorder traversal |  |
| 1993 | [Operations on Tree](https://leetcode.com/problems/operations-on-tree) | Medium | Tree as graph BFS |  |

</details>

### Heap / Top-K

<details>
<summary>51 problems, 1 solved</summary>

| # | Problem | Difficulty | Technique | Solution |
| ---: | --- | --- | --- | --- |
| 2558 | [Take Gifts From the Richest Pile](https://leetcode.com/problems/take-gifts-from-the-richest-pile) | Easy | Max heap repeat |  |
| 2974 | [Minimum Number Game](https://leetcode.com/problems/minimum-number-game) | Easy | Min heap repeat |  |
| 2099 | [Find Subsequence of Length K With the Largest Sum](https://leetcode.com/problems/find-subsequence-of-length-k-with-the-largest-sum) | Easy | Top-k heap |  |
| 1337 | [The K Weakest Rows in a Matrix](https://leetcode.com/problems/the-k-weakest-rows-in-a-matrix) | Easy | Top-k heap |  |
| 692 | [Top K Frequent Words](https://leetcode.com/problems/top-k-frequent-words) | Medium | Top-k heap |  |
| 973 | [K Closest Points to Origin](https://leetcode.com/problems/k-closest-points-to-origin) | Medium | Top-k heap |  |
| 912 | [Sort an Array](https://leetcode.com/problems/sort-an-array) | Medium | Merge sort |  |
| 378 | [Kth Smallest Element in a Sorted Matrix](https://leetcode.com/problems/kth-smallest-element-in-a-sorted-matrix) | Medium | K-way merge |  |
| 506 | [Relative Ranks](https://leetcode.com/problems/relative-ranks) | Easy | Custom sort |  |
| 1464 | [Maximum Product of Two Elements in an Array](https://leetcode.com/problems/maximum-product-of-two-elements-in-an-array) | Easy | Top-k in one pass |  |
| 1046 | [Last Stone Weight](https://leetcode.com/problems/last-stone-weight) | Easy | Max heap repeat |  |
| 215 | [Kth Largest Element in an Array](https://leetcode.com/problems/kth-largest-element-in-an-array) | Medium | Top-k heap |  |
| 347 | [Top K Frequent Elements](https://leetcode.com/problems/top-k-frequent-elements) | Medium | Bucket by frequency |  |
| 451 | [Sort Characters By Frequency](https://leetcode.com/problems/sort-characters-by-frequency) | Medium | Bucket by frequency | [Solution](problems/451-sort-characters-by-frequency) |
| 295 | [Find Median from Data Stream](https://leetcode.com/problems/find-median-from-data-stream) | Hard | Two heaps |  |
| 373 | [Find K Pairs with Smallest Sums](https://leetcode.com/problems/find-k-pairs-with-smallest-sums) | Medium | K-way merge |  |
| 1738 | [Find Kth Largest XOR Coordinate Value](https://leetcode.com/problems/find-kth-largest-xor-coordinate-value) | Medium | Top-k heap |  |
| 2342 | [Max Sum of a Pair With Equal Sum of Digits](https://leetcode.com/problems/max-sum-of-a-pair-with-equal-sum-of-digits) | Medium | Group by key |  |
| 1753 | [Maximum Score From Removing Stones](https://leetcode.com/problems/maximum-score-from-removing-stones) | Medium | Max heap repeat |  |
| 1792 | [Maximum Average Pass Ratio](https://leetcode.com/problems/maximum-average-pass-ratio) | Medium | Max heap by gain |  |
| 1167 | [Minimum Cost to Connect Sticks](https://leetcode.com/problems/minimum-cost-to-connect-sticks) | Medium | Min heap repeat |  |
| 264 | [Ugly Number II](https://leetcode.com/problems/ugly-number-ii) | Medium | Multiple pointers merge |  |
| 2336 | [Smallest Number in Infinite Set](https://leetcode.com/problems/smallest-number-in-infinite-set) | Medium | Min heap with a pointer |  |
| 2542 | [Maximum Subsequence Score](https://leetcode.com/problems/maximum-subsequence-score) | Medium | Sort plus heap |  |
| 2182 | [Construct String With Repeat Limit](https://leetcode.com/problems/construct-string-with-repeat-limit) | Medium | Max heap scheduling |  |
| 1834 | [Single-Threaded CPU](https://leetcode.com/problems/single-threaded-cpu) | Medium | Ready-queue scheduling |  |
| 1353 | [Maximum Number of Events That Can Be Attended](https://leetcode.com/problems/maximum-number-of-events-that-can-be-attended) | Medium | Ready-queue scheduling |  |
| 2357 | [Make Array Zero by Subtracting Equal Amounts](https://leetcode.com/problems/make-array-zero-by-subtracting-equal-amounts) | Easy | Seen set |  |
| 2335 | [Minimum Amount of Time to Fill Cups](https://leetcode.com/problems/minimum-amount-of-time-to-fill-cups) | Easy | Math identity |  |
| 2231 | [Largest Number After Digit Swaps by Parity](https://leetcode.com/problems/largest-number-after-digit-swaps-by-parity) | Easy | Extract, sort, write back |  |
| 621 | [Task Scheduler](https://leetcode.com/problems/task-scheduler) | Medium | Max heap scheduling |  |
| 767 | [Reorganize String](https://leetcode.com/problems/reorganize-string) | Medium | Max heap scheduling |  |
| 1405 | [Longest Happy String](https://leetcode.com/problems/longest-happy-string) | Medium | Max heap scheduling |  |
| 1825 | [Finding MK Average](https://leetcode.com/problems/finding-mk-average) | Hard | Sorted containers |  |
| 1642 | [Furthest Building You Can Reach](https://leetcode.com/problems/furthest-building-you-can-reach) | Medium | Min heap of chosen |  |
| 659 | [Split Array into Consecutive Subsequences](https://leetcode.com/problems/split-array-into-consecutive-subsequences) | Medium | Greedy extend |  |
| 1488 | [Avoid Flood in The City](https://leetcode.com/problems/avoid-flood-in-the-city) | Medium | Bisect nearest |  |
| 3362 | [Zero Array Transformation III](https://leetcode.com/problems/zero-array-transformation-iii) | Medium | Ready-queue scheduling |  |
| 855 | [Exam Room](https://leetcode.com/problems/exam-room) | Medium | Sorted containers |  |
| 2034 | [Stock Price Fluctuation](https://leetcode.com/problems/stock-price-fluctuation) | Medium | Lazy deletion heap |  |
| 2349 | [Design a Number Container System](https://leetcode.com/problems/design-a-number-container-system) | Medium | Lazy deletion heap |  |
| 3408 | [Design Task Manager](https://leetcode.com/problems/design-task-manager) | Medium | Lazy deletion heap |  |
| 2424 | [Longest Uploaded Prefix](https://leetcode.com/problems/longest-uploaded-prefix) | Medium | Min heap with a pointer |  |
| 1424 | [Diagonal Traverse II](https://leetcode.com/problems/diagonal-traverse-ii) | Medium | Diagonal walk |  |
| 2500 | [Delete Greatest Value in Each Row](https://leetcode.com/problems/delete-greatest-value-in-each-row) | Easy | Extract, sort, write back |  |
| 703 | [Kth Largest Element in a Stream](https://leetcode.com/problems/kth-largest-element-in-a-stream) | Easy | Top-k heap |  |
| 3264 | [Final Array State After K Multiplication Operations I](https://leetcode.com/problems/final-array-state-after-k-multiplication-operations-i) | Easy | Min heap repeat |  |
| 1631 | [Path With Minimum Effort](https://leetcode.com/problems/path-with-minimum-effort) | Medium | Dijkstra on a grid |  |
| 2812 | [Find the Safest Path in a Grid](https://leetcode.com/problems/find-the-safest-path-in-a-grid) | Medium | Dijkstra on a grid |  |
| 1102 | [Path With Maximum Minimum Value](https://leetcode.com/problems/path-with-maximum-minimum-value) | Medium | Dijkstra on a grid |  |
| 778 | [Swim in Rising Water](https://leetcode.com/problems/swim-in-rising-water) | Hard | Dijkstra on a grid |  |

</details>

### Intervals

<details>
<summary>23 problems, 0 solved</summary>

| # | Problem | Difficulty | Technique | Solution |
| ---: | --- | --- | --- | --- |
| 1523 | [Count Odd Numbers in an Interval Range](https://leetcode.com/problems/count-odd-numbers-in-an-interval-range) | Easy | Math identity |  |
| 836 | [Rectangle Overlap](https://leetcode.com/problems/rectangle-overlap) | Easy | Interval overlap check |  |
| 56 | [Merge Intervals](https://leetcode.com/problems/merge-intervals) | Medium | Sort and merge |  |
| 57 | [Insert Interval](https://leetcode.com/problems/insert-interval) | Medium | Sort and merge |  |
| 435 | [Non-overlapping Intervals](https://leetcode.com/problems/non-overlapping-intervals) | Medium | Earliest end first |  |
| 452 | [Minimum Number of Arrows to Burst Balloons](https://leetcode.com/problems/minimum-number-of-arrows-to-burst-balloons) | Medium | Earliest end first |  |
| 986 | [Interval List Intersections](https://leetcode.com/problems/interval-list-intersections) | Medium | Merge two sorted |  |
| 1272 | [Remove Interval](https://leetcode.com/problems/remove-interval) | Medium | Interval overlap check |  |
| 3169 | [Count Days Without Meetings](https://leetcode.com/problems/count-days-without-meetings) | Medium | Sort and merge |  |
| 1229 | [Meeting Scheduler](https://leetcode.com/problems/meeting-scheduler) | Medium | Merge two sorted |  |
| 1546 | [Maximum Number of Non-Overlapping Subarrays With Sum Equals Target](https://leetcode.com/problems/maximum-number-of-non-overlapping-subarrays-with-sum-equals-target) | Medium | Prefix sum + hash map |  |
| 3394 | [Check if Grid can be Cut into Sections](https://leetcode.com/problems/check-if-grid-can-be-cut-into-sections) | Medium | Sort and merge |  |
| 729 | [My Calendar I](https://leetcode.com/problems/my-calendar-i) | Medium | Sorted containers |  |
| 731 | [My Calendar II](https://leetcode.com/problems/my-calendar-ii) | Medium | Interval overlap check |  |
| 2054 | [Two Best Non-Overlapping Events](https://leetcode.com/problems/two-best-non-overlapping-events) | Medium | Prefix best |  |
| 3440 | [Reschedule Meetings for Maximum Free Time II](https://leetcode.com/problems/reschedule-meetings-for-maximum-free-time-ii) | Medium | Prefix and suffix |  |
| 497 | [Random Point in Non-overlapping Rectangles](https://leetcode.com/problems/random-point-in-non-overlapping-rectangles) | Medium | Prefix sum + bisect |  |
| 715 | [Range Module](https://leetcode.com/problems/range-module) | Hard | Sorted containers |  |
| 835 | [Image Overlap](https://leetcode.com/problems/image-overlap) | Medium | Frequency map |  |
| 3529 | [Count Cells in Overlapping Horizontal and Vertical Substrings](https://leetcode.com/problems/count-cells-in-overlapping-horizontal-and-vertical-substrings) | Medium | String matching |  |
| 1401 | [Circle and Rectangle Overlapping](https://leetcode.com/problems/circle-and-rectangle-overlapping) | Medium | Clamp to box |  |
| 3439 | [Reschedule Meetings for Maximum Free Time I](https://leetcode.com/problems/reschedule-meetings-for-maximum-free-time-i) | Medium | Fixed sliding window |  |
| 2402 | [Meeting Rooms III](https://leetcode.com/problems/meeting-rooms-iii) | Hard | Two heaps |  |

</details>

### Greedy

<details>
<summary>38 problems, 0 solved</summary>

| # | Problem | Difficulty | Technique | Solution |
| ---: | --- | --- | --- | --- |
| 561 | [Array Partition](https://leetcode.com/problems/array-partition) | Easy | Sort then greedy |  |
| 976 | [Largest Perimeter Triangle](https://leetcode.com/problems/largest-perimeter-triangle) | Easy | Sort then greedy |  |
| 179 | [Largest Number](https://leetcode.com/problems/largest-number) | Medium | Custom sort |  |
| 670 | [Maximum Swap](https://leetcode.com/problems/maximum-swap) | Medium | Last-seen indices |  |
| 1509 | [Minimum Difference Between Largest and Smallest Value in Three Moves](https://leetcode.com/problems/minimum-difference-between-largest-and-smallest-value-in-three-moves) | Medium | Sort then greedy |  |
| 2966 | [Divide Array Into Arrays With Max Difference](https://leetcode.com/problems/divide-array-into-arrays-with-max-difference) | Medium | Sort then greedy |  |
| 1921 | [Eliminate Maximum Number of Monsters](https://leetcode.com/problems/eliminate-maximum-number-of-monsters) | Medium | Sort then greedy |  |
| 2126 | [Destroying Asteroids](https://leetcode.com/problems/destroying-asteroids) | Medium | Sort then greedy |  |
| 3397 | [Maximum Number of Distinct Elements After Operations](https://leetcode.com/problems/maximum-number-of-distinct-elements-after-operations) | Medium | Sort then greedy |  |
| 1727 | [Largest Submatrix With Rearrangements](https://leetcode.com/problems/largest-submatrix-with-rearrangements) | Medium | Sort then greedy |  |
| 1975 | [Maximum Matrix Sum](https://leetcode.com/problems/maximum-matrix-sum) | Medium | Parity greedy |  |
| 955 | [Delete Columns to Make Sorted II](https://leetcode.com/problems/delete-columns-to-make-sorted-ii) | Medium | One-pass greedy |  |
| 1899 | [Merge Triplets to Form Target Triplet](https://leetcode.com/problems/merge-triplets-to-form-target-triplet) | Medium | One-pass greedy |  |
| 781 | [Rabbits in Forest](https://leetcode.com/problems/rabbits-in-forest) | Medium | Group by key |  |
| 1414 | [Find the Minimum Number of Fibonacci Numbers Whose Sum Is K](https://leetcode.com/problems/find-the-minimum-number-of-fibonacci-numbers-whose-sum-is-k) | Medium | Largest fit greedy |  |
| 1605 | [Find Valid Matrix Given Row and Column Sums](https://leetcode.com/problems/find-valid-matrix-given-row-and-column-sums) | Medium | One-pass greedy |  |
| 2842 | [Count K-Subsequences of a String With Maximum Beauty](https://leetcode.com/problems/count-k-subsequences-of-a-string-with-maximum-beauty) | Hard | Counting with combinations |  |
| 2078 | [Two Furthest Houses With Different Colors](https://leetcode.com/problems/two-furthest-houses-with-different-colors) | Easy | Check the ends |  |
| 1736 | [Latest Time by Replacing Hidden Digits](https://leetcode.com/problems/latest-time-by-replacing-hidden-digits) | Easy | Digit by digit greedy |  |
| 2224 | [Minimum Number of Operations to Convert Time](https://leetcode.com/problems/minimum-number-of-operations-to-convert-time) | Easy | Largest fit greedy |  |
| 846 | [Hand of Straights](https://leetcode.com/problems/hand-of-straights) | Medium | Greedy extend |  |
| 1296 | [Divide Array in Sets of K Consecutive Numbers](https://leetcode.com/problems/divide-array-in-sets-of-k-consecutive-numbers) | Medium | Greedy extend |  |
| 2007 | [Find Original Array From Doubled Array](https://leetcode.com/problems/find-original-array-from-doubled-array) | Medium | Greedy pairing with counts |  |
| 135 | [Candy](https://leetcode.com/problems/candy) | Hard | Prefix and suffix |  |
| 1903 | [Largest Odd Number in String](https://leetcode.com/problems/largest-odd-number-in-string) | Easy | Check the ends |  |
| 605 | [Can Place Flowers](https://leetcode.com/problems/can-place-flowers) | Easy | One-pass greedy |  |
| 860 | [Lemonade Change](https://leetcode.com/problems/lemonade-change) | Easy | One-pass greedy |  |
| 954 | [Array of Doubled Pairs](https://leetcode.com/problems/array-of-doubled-pairs) | Medium | Greedy pairing with counts |  |
| 1007 | [Minimum Domino Rotations For Equal Row](https://leetcode.com/problems/minimum-domino-rotations-for-equal-row) | Medium | Candidate check |  |
| 1717 | [Maximum Score From Removing Substrings](https://leetcode.com/problems/maximum-score-from-removing-substrings) | Medium | Stack undo |  |
| 2663 | [Lexicographically Smallest Beautiful String](https://leetcode.com/problems/lexicographically-smallest-beautiful-string) | Hard | Increment from the right |  |
| 1710 | [Maximum Units on a Truck](https://leetcode.com/problems/maximum-units-on-a-truck) | Easy | Sort then greedy |  |
| 3014 | [Minimum Number of Pushes to Type Word I](https://leetcode.com/problems/minimum-number-of-pushes-to-type-word-i) | Easy | Largest fit greedy |  |
| 409 | [Longest Palindrome](https://leetcode.com/problems/longest-palindrome) | Easy | Palindrome building |  |
| 324 | [Wiggle Sort II](https://leetcode.com/problems/wiggle-sort-ii) | Medium | Sort then greedy |  |
| 334 | [Increasing Triplet Subsequence](https://leetcode.com/problems/increasing-triplet-subsequence) | Medium | Running min |  |
| 134 | [Gas Station](https://leetcode.com/problems/gas-station) | Medium | Reset on failure |  |
| 330 | [Patching Array](https://leetcode.com/problems/patching-array) | Hard | Reach extension greedy |  |

</details>

### Backtracking

<details>
<summary>40 problems, 0 solved</summary>

| # | Problem | Difficulty | Technique | Solution |
| ---: | --- | --- | --- | --- |
| 401 | [Binary Watch](https://leetcode.com/problems/binary-watch) | Easy | Bitmask enumeration |  |
| 1863 | [Sum of All Subset XOR Totals](https://leetcode.com/problems/sum-of-all-subset-xor-totals) | Easy | Include or skip |  |
| 78 | [Subsets](https://leetcode.com/problems/subsets) | Medium | Include or skip |  |
| 90 | [Subsets II](https://leetcode.com/problems/subsets-ii) | Medium | Backtrack with dedupe |  |
| 77 | [Combinations](https://leetcode.com/problems/combinations) | Medium | Choose from start |  |
| 39 | [Combination Sum](https://leetcode.com/problems/combination-sum) | Medium | Choose from start |  |
| 40 | [Combination Sum II](https://leetcode.com/problems/combination-sum-ii) | Medium | Backtrack with dedupe |  |
| 282 | [Expression Add Operators](https://leetcode.com/problems/expression-add-operators) | Hard | Expression backtracking |  |
| 17 | [Letter Combinations of a Phone Number](https://leetcode.com/problems/letter-combinations-of-a-phone-number) | Medium | Choose per position |  |
| 22 | [Generate Parentheses](https://leetcode.com/problems/generate-parentheses) | Medium | Constrained build |  |
| 1286 | [Iterator for Combination](https://leetcode.com/problems/iterator-for-combination) | Medium | Choose from start |  |
| 1087 | [Brace Expansion](https://leetcode.com/problems/brace-expansion) | Medium | Choose per position |  |
| 357 | [Count Numbers with Unique Digits](https://leetcode.com/problems/count-numbers-with-unique-digits) | Medium | Counting choices |  |
| 3646 | [Next Special Palindrome Number](https://leetcode.com/problems/next-special-palindrome-number) | Hard | Palindrome building |  |
| 46 | [Permutations](https://leetcode.com/problems/permutations) | Medium | Permutation backtracking |  |
| 47 | [Permutations II](https://leetcode.com/problems/permutations-ii) | Medium | Backtrack with dedupe |  |
| 526 | [Beautiful Arrangement](https://leetcode.com/problems/beautiful-arrangement) | Medium | Permutation backtracking |  |
| 1079 | [Letter Tile Possibilities](https://leetcode.com/problems/letter-tile-possibilities) | Medium | Backtrack over counts |  |
| 1415 | [The k-th Lexicographical String of All Happy Strings of Length n](https://leetcode.com/problems/the-k-th-lexicographical-string-of-all-happy-strings-of-length-n) | Medium | Rank by counting |  |
| 1980 | [Find Unique Binary String](https://leetcode.com/problems/find-unique-binary-string) | Medium | Diagonal flip |  |
| 1240 | [Tiling a Rectangle with the Fewest Squares](https://leetcode.com/problems/tiling-a-rectangle-with-the-fewest-squares) | Hard | Fill-the-gap backtracking |  |
| 494 | [Target Sum](https://leetcode.com/problems/target-sum) | Medium | 0/1 knapsack |  |
| 638 | [Shopping Offers](https://leetcode.com/problems/shopping-offers) | Medium | Memoised search |  |
| 1774 | [Closest Dessert Cost](https://leetcode.com/problems/closest-dessert-cost) | Medium | Include or skip |  |
| 1066 | [Campus Bikes II](https://leetcode.com/problems/campus-bikes-ii) | Medium | Bitmask DP |  |
| 131 | [Palindrome Partitioning](https://leetcode.com/problems/palindrome-partitioning) | Medium | Partition backtracking |  |
| 93 | [Restore IP Addresses](https://leetcode.com/problems/restore-ip-addresses) | Medium | Partition backtracking |  |
| 126 | [Word Ladder II](https://leetcode.com/problems/word-ladder-ii) | Hard | BFS then backtrack |  |
| 2698 | [Find the Punishment Number of an Integer](https://leetcode.com/problems/find-the-punishment-number-of-an-integer) | Medium | Partition backtracking |  |
| 816 | [Ambiguous Coordinates](https://leetcode.com/problems/ambiguous-coordinates) | Medium | Partition backtracking |  |
| 79 | [Word Search](https://leetcode.com/problems/word-search) | Medium | Grid backtracking |  |
| 1219 | [Path with Maximum Gold](https://leetcode.com/problems/path-with-maximum-gold) | Medium | Grid backtracking |  |
| 756 | [Pyramid Transition Matrix](https://leetcode.com/problems/pyramid-transition-matrix) | Medium | Row-by-row backtracking |  |
| 51 | [N-Queens](https://leetcode.com/problems/n-queens) | Hard | Row-by-row backtracking |  |
| 216 | [Combination Sum III](https://leetcode.com/problems/combination-sum-iii) | Medium | Choose from start |  |
| 2178 | [Maximum Split of Positive Even Integers](https://leetcode.com/problems/maximum-split-of-positive-even-integers) | Medium | Largest fit greedy |  |
| 698 | [Partition to K Equal Sum Subsets](https://leetcode.com/problems/partition-to-k-equal-sum-subsets) | Medium | Bucket backtracking |  |
| 1593 | [Split a String Into the Max Number of Unique Substrings](https://leetcode.com/problems/split-a-string-into-the-max-number-of-unique-substrings) | Medium | Partition backtracking |  |
| 37 | [Sudoku Solver](https://leetcode.com/problems/sudoku-solver) | Hard | Row-by-row backtracking |  |
| 679 | [24 Game](https://leetcode.com/problems/24-game) | Hard | Pairwise combine backtracking |  |

</details>

### Graphs

<details>
<summary>119 problems, 0 solved</summary>

| # | Problem | Difficulty | Technique | Solution |
| ---: | --- | --- | --- | --- |
| 733 | [Flood Fill](https://leetcode.com/problems/flood-fill) | Easy | Grid flood fill |  |
| 463 | [Island Perimeter](https://leetcode.com/problems/island-perimeter) | Easy | Grid counting |  |
| 200 | [Number of Islands](https://leetcode.com/problems/number-of-islands) | Medium | Grid flood fill |  |
| 695 | [Max Area of Island](https://leetcode.com/problems/max-area-of-island) | Medium | Grid flood fill |  |
| 1254 | [Number of Closed Islands](https://leetcode.com/problems/number-of-closed-islands) | Medium | Border flood first |  |
| 1020 | [Number of Enclaves](https://leetcode.com/problems/number-of-enclaves) | Medium | Border flood first |  |
| 130 | [Surrounded Regions](https://leetcode.com/problems/surrounded-regions) | Medium | Border flood first |  |
| 1632 | [Rank Transform of a Matrix](https://leetcode.com/problems/rank-transform-of-a-matrix) | Hard | Union-Find by value |  |
| 1905 | [Count Sub Islands](https://leetcode.com/problems/count-sub-islands) | Medium | Grid flood fill |  |
| 2658 | [Maximum Number of Fish in a Grid](https://leetcode.com/problems/maximum-number-of-fish-in-a-grid) | Medium | Grid flood fill |  |
| 1992 | [Find All Groups of Farmland](https://leetcode.com/problems/find-all-groups-of-farmland) | Medium | Grid counting |  |
| 419 | [Battleships in a Board](https://leetcode.com/problems/battleships-in-a-board) | Medium | Grid counting |  |
| 1034 | [Coloring A Border](https://leetcode.com/problems/coloring-a-border) | Medium | Grid flood fill |  |
| 529 | [Minesweeper](https://leetcode.com/problems/minesweeper) | Medium | Grid flood fill |  |
| 2392 | [Build a Matrix With Conditions](https://leetcode.com/problems/build-a-matrix-with-conditions) | Hard | Kahn's topological sort |  |
| 1559 | [Detect Cycles in 2D Grid](https://leetcode.com/problems/detect-cycles-in-2d-grid) | Medium | Cycle detection DFS |  |
| 959 | [Regions Cut By Slashes](https://leetcode.com/problems/regions-cut-by-slashes) | Medium | Union-Find on a grid |  |
| 994 | [Rotting Oranges](https://leetcode.com/problems/rotting-oranges) | Medium | Multi-source BFS |  |
| 1091 | [Shortest Path in Binary Matrix](https://leetcode.com/problems/shortest-path-in-binary-matrix) | Medium | Grid BFS |  |
| 542 | [01 Matrix](https://leetcode.com/problems/01-matrix) | Medium | Multi-source BFS |  |
| 1765 | [Map of Highest Peak](https://leetcode.com/problems/map-of-highest-peak) | Medium | Multi-source BFS |  |
| 827 | [Making A Large Island](https://leetcode.com/problems/making-a-large-island) | Hard | Grid flood fill |  |
| 1926 | [Nearest Exit from Entrance in Maze](https://leetcode.com/problems/nearest-exit-from-entrance-in-maze) | Medium | Grid BFS |  |
| 934 | [Shortest Bridge](https://leetcode.com/problems/shortest-bridge) | Medium | Flood then BFS |  |
| 1197 | [Minimum Knight Moves](https://leetcode.com/problems/minimum-knight-moves) | Medium | Grid BFS |  |
| 1391 | [Check if There is a Valid Path in a Grid](https://leetcode.com/problems/check-if-there-is-a-valid-path-in-a-grid) | Medium | Grid flood fill |  |
| 1267 | [Count Servers that Communicate](https://leetcode.com/problems/count-servers-that-communicate) | Medium | Row and column counts |  |
| 2596 | [Check Knight Tour Configuration](https://leetcode.com/problems/check-knight-tour-configuration) | Medium | Simulation |  |
| 1293 | [Shortest Path in a Grid with Obstacles Elimination](https://leetcode.com/problems/shortest-path-in-a-grid-with-obstacles-elimination) | Hard | BFS over states |  |
| 2924 | [Find Champion II](https://leetcode.com/problems/find-champion-ii) | Medium | In-degree count |  |
| 1466 | [Reorder Routes to Make All Paths Lead to the City Zero](https://leetcode.com/problems/reorder-routes-to-make-all-paths-lead-to-the-city-zero) | Medium | Graph DFS |  |
| 2316 | [Count Unreachable Pairs of Nodes in an Undirected Graph](https://leetcode.com/problems/count-unreachable-pairs-of-nodes-in-an-undirected-graph) | Medium | Component sizes |  |
| 2685 | [Count the Number of Complete Components](https://leetcode.com/problems/count-the-number-of-complete-components) | Medium | Component sizes |  |
| 2492 | [Minimum Score of a Path Between Two Cities](https://leetcode.com/problems/minimum-score-of-a-path-between-two-cities) | Medium | Graph DFS |  |
| 1319 | [Number of Operations to Make Network Connected](https://leetcode.com/problems/number-of-operations-to-make-network-connected) | Medium | Union-Find |  |
| 864 | [Shortest Path to Get All Keys](https://leetcode.com/problems/shortest-path-to-get-all-keys) | Hard | BFS over states |  |
| 1971 | [Find if Path Exists in Graph](https://leetcode.com/problems/find-if-path-exists-in-graph) | Easy | Graph DFS |  |
| 997 | [Find the Town Judge](https://leetcode.com/problems/find-the-town-judge) | Easy | In-degree count |  |
| 1791 | [Find Center of Star Graph](https://leetcode.com/problems/find-center-of-star-graph) | Easy | In-degree count |  |
| 133 | [Clone Graph](https://leetcode.com/problems/clone-graph) | Medium | Clone with a map |  |
| 841 | [Keys and Rooms](https://leetcode.com/problems/keys-and-rooms) | Medium | Graph DFS |  |
| 1557 | [Minimum Number of Vertices to Reach All Nodes](https://leetcode.com/problems/minimum-number-of-vertices-to-reach-all-nodes) | Medium | In-degree count |  |
| 2242 | [Maximum Score of a Node Sequence](https://leetcode.com/problems/maximum-score-of-a-node-sequence) | Hard | Top-k neighbours |  |
| 2101 | [Detonate the Maximum Bombs](https://leetcode.com/problems/detonate-the-maximum-bombs) | Medium | Graph DFS |  |
| 2359 | [Find Closest Node to Given Two Nodes](https://leetcode.com/problems/find-closest-node-to-given-two-nodes) | Medium | Graph DFS |  |
| 1743 | [Restore the Array From Adjacent Pairs](https://leetcode.com/problems/restore-the-array-from-adjacent-pairs) | Medium | Graph DFS |  |
| 565 | [Array Nesting](https://leetcode.com/problems/array-nesting) | Medium | Cycle counting |  |
| 3310 | [Remove Methods From Project](https://leetcode.com/problems/remove-methods-from-project) | Medium | Graph DFS |  |
| 3243 | [Shortest Distance After Road Addition Queries I](https://leetcode.com/problems/shortest-distance-after-road-addition-queries-i) | Medium | Graph BFS |  |
| 1192 | [Critical Connections in a Network](https://leetcode.com/problems/critical-connections-in-a-network) | Hard | Tarjan bridges |  |
| 1306 | [Jump Game III](https://leetcode.com/problems/jump-game-iii) | Medium | Graph BFS |  |
| 1129 | [Shortest Path with Alternating Colors](https://leetcode.com/problems/shortest-path-with-alternating-colors) | Medium | BFS over states |  |
| 886 | [Possible Bipartition](https://leetcode.com/problems/possible-bipartition) | Medium | Bipartite colouring |  |
| 752 | [Open the Lock](https://leetcode.com/problems/open-the-lock) | Medium | BFS over states |  |
| 433 | [Minimum Genetic Mutation](https://leetcode.com/problems/minimum-genetic-mutation) | Medium | BFS over states |  |
| 909 | [Snakes and Ladders](https://leetcode.com/problems/snakes-and-ladders) | Medium | BFS over states |  |
| 2092 | [Find All People With Secret](https://leetcode.com/problems/find-all-people-with-secret) | Hard | Union-Find by time |  |
| 547 | [Number of Provinces](https://leetcode.com/problems/number-of-provinces) | Medium | Union-Find |  |
| 684 | [Redundant Connection](https://leetcode.com/problems/redundant-connection) | Medium | Union-Find |  |
| 1101 | [The Earliest Moment When Everyone Become Friends](https://leetcode.com/problems/the-earliest-moment-when-everyone-become-friends) | Medium | Union-Find by time |  |
| 721 | [Accounts Merge](https://leetcode.com/problems/accounts-merge) | Medium | Union-Find |  |
| 990 | [Satisfiability of Equality Equations](https://leetcode.com/problems/satisfiability-of-equality-equations) | Medium | Union-Find |  |
| 1061 | [Lexicographically Smallest Equivalent String](https://leetcode.com/problems/lexicographically-smallest-equivalent-string) | Medium | Union-Find |  |
| 854 | [K-Similar Strings](https://leetcode.com/problems/k-similar-strings) | Hard | BFS over states |  |
| 210 | [Course Schedule II](https://leetcode.com/problems/course-schedule-ii) | Medium | Kahn's topological sort |  |
| 1136 | [Parallel Courses](https://leetcode.com/problems/parallel-courses) | Medium | Kahn's topological sort |  |
| 1462 | [Course Schedule IV](https://leetcode.com/problems/course-schedule-iv) | Medium | Kahn's topological sort |  |
| 2115 | [Find All Possible Recipes from Given Supplies](https://leetcode.com/problems/find-all-possible-recipes-from-given-supplies) | Medium | Kahn's topological sort |  |
| 802 | [Find Eventual Safe States](https://leetcode.com/problems/find-eventual-safe-states) | Medium | Kahn's topological sort |  |
| 753 | [Cracking the Safe](https://leetcode.com/problems/cracking-the-safe) | Hard | Eulerian path |  |
| 2059 | [Minimum Operations to Convert Number](https://leetcode.com/problems/minimum-operations-to-convert-number) | Medium | BFS over states |  |
| 365 | [Water and Jug Problem](https://leetcode.com/problems/water-and-jug-problem) | Medium | Math identity |  |
| 3629 | [Minimum Jumps to Reach End via Prime Teleportation](https://leetcode.com/problems/minimum-jumps-to-reach-end-via-prime-teleportation) | Medium | BFS over states |  |
| 207 | [Course Schedule](https://leetcode.com/problems/course-schedule) | Medium | Kahn's topological sort |  |
| 127 | [Word Ladder](https://leetcode.com/problems/word-ladder) | Hard | BFS over states |  |
| 815 | [Bus Routes](https://leetcode.com/problems/bus-routes) | Hard | BFS over states |  |
| 1345 | [Jump Game IV](https://leetcode.com/problems/jump-game-iv) | Hard | BFS over states |  |
| 947 | [Most Stones Removed with Same Row or Column](https://leetcode.com/problems/most-stones-removed-with-same-row-or-column) | Medium | Union-Find |  |
| 2948 | [Make Lexicographically Smallest Array by Swapping Elements](https://leetcode.com/problems/make-lexicographically-smallest-array-by-swapping-elements) | Medium | Union-Find by value |  |
| 1202 | [Smallest String With Swaps](https://leetcode.com/problems/smallest-string-with-swaps) | Medium | Union-Find |  |
| 1722 | [Minimize Hamming Distance After Swap Operations](https://leetcode.com/problems/minimize-hamming-distance-after-swap-operations) | Medium | Union-Find |  |
| 743 | [Network Delay Time](https://leetcode.com/problems/network-delay-time) | Medium | Dijkstra |  |
| 952 | [Largest Component Size by Common Factor](https://leetcode.com/problems/largest-component-size-by-common-factor) | Hard | Union-Find |  |
| 787 | [Cheapest Flights Within K Stops](https://leetcode.com/problems/cheapest-flights-within-k-stops) | Medium | Bellman-Ford |  |
| 1514 | [Path with Maximum Probability](https://leetcode.com/problems/path-with-maximum-probability) | Medium | Dijkstra |  |
| 1334 | [Find the City With the Smallest Number of Neighbors at a Threshold Distance](https://leetcode.com/problems/find-the-city-with-the-smallest-number-of-neighbors-at-a-threshold-distance) | Medium | Floyd-Warshall |  |
| 399 | [Evaluate Division](https://leetcode.com/problems/evaluate-division) | Medium | Weighted graph DFS |  |
| 3341 | [Find Minimum Time to Reach Last Room I](https://leetcode.com/problems/find-minimum-time-to-reach-last-room-i) | Medium | Dijkstra on a grid |  |
| 803 | [Bricks Falling When Hit](https://leetcode.com/problems/bricks-falling-when-hit) | Hard | Union-Find in reverse |  |
| 3286 | [Find a Safe Walk Through a Grid](https://leetcode.com/problems/find-a-safe-walk-through-a-grid) | Medium | Dijkstra on a grid |  |
| 3419 | [Minimize the Maximum Edge Weight of Graph](https://leetcode.com/problems/minimize-the-maximum-edge-weight-of-graph) | Medium | Binary search on answer |  |
| 2976 | [Minimum Cost to Convert String I](https://leetcode.com/problems/minimum-cost-to-convert-string-i) | Medium | Floyd-Warshall |  |
| 3650 | [Minimum Cost Path with Edge Reversals](https://leetcode.com/problems/minimum-cost-path-with-edge-reversals) | Medium | Dijkstra |  |
| 1976 | [Number of Ways to Arrive at Destination](https://leetcode.com/problems/number-of-ways-to-arrive-at-destination) | Medium | Dijkstra with counts |  |
| 839 | [Similar String Groups](https://leetcode.com/problems/similar-string-groups) | Hard | Union-Find |  |
| 1584 | [Min Cost to Connect All Points](https://leetcode.com/problems/min-cost-to-connect-all-points) | Medium | Minimum spanning tree |  |
| 3342 | [Find Minimum Time to Reach Last Room II](https://leetcode.com/problems/find-minimum-time-to-reach-last-room-ii) | Medium | Dijkstra on a grid |  |
| 3695 | [Maximize Alternating Sum Using Swaps](https://leetcode.com/problems/maximize-alternating-sum-using-swaps) | Hard | Union-Find |  |
| 685 | [Redundant Connection II](https://leetcode.com/problems/redundant-connection-ii) | Hard | Union-Find |  |
| 765 | [Couples Holding Hands](https://leetcode.com/problems/couples-holding-hands) | Hard | Union-Find |  |
| 1697 | [Checking Existence of Edge Length Limited Paths](https://leetcode.com/problems/checking-existence-of-edge-length-limited-paths) | Hard | Union-Find offline |  |
| 3619 | [Count Islands With Total Value Divisible by K](https://leetcode.com/problems/count-islands-with-total-value-divisible-by-k) | Medium | Grid flood fill |  |
| 310 | [Minimum Height Trees](https://leetcode.com/problems/minimum-height-trees) | Medium | Leaf peeling |  |
| 2192 | [All Ancestors of a Node in a Directed Acyclic Graph](https://leetcode.com/problems/all-ancestors-of-a-node-in-a-directed-acyclic-graph) | Medium | Kahn's topological sort |  |
| 1245 | [Tree Diameter](https://leetcode.com/problems/tree-diameter) | Medium | Bottom-up DFS with global best |  |
| 2050 | [Parallel Courses III](https://leetcode.com/problems/parallel-courses-iii) | Hard | Kahn's topological sort |  |
| 1857 | [Largest Color Value in a Directed Graph](https://leetcode.com/problems/largest-color-value-in-a-directed-graph) | Hard | Kahn's topological sort |  |
| 417 | [Pacific Atlantic Water Flow](https://leetcode.com/problems/pacific-atlantic-water-flow) | Medium | Border flood first |  |
| 2127 | [Maximum Employees to Be Invited to a Meeting](https://leetcode.com/problems/maximum-employees-to-be-invited-to-a-meeting) | Hard | Leaf peeling |  |
| 329 | [Longest Increasing Path in a Matrix](https://leetcode.com/problems/longest-increasing-path-in-a-matrix) | Hard | Memoised search |  |
| 1591 | [Strange Printer II](https://leetcode.com/problems/strange-printer-ii) | Hard | Cycle detection DFS |  |
| 913 | [Cat and Mouse](https://leetcode.com/problems/cat-and-mouse) | Hard | Game state BFS |  |
| 1728 | [Cat and Mouse II](https://leetcode.com/problems/cat-and-mouse-ii) | Hard | Game state BFS |  |
| 1786 | [Number of Restricted Paths From First to Last Node](https://leetcode.com/problems/number-of-restricted-paths-from-first-to-last-node) | Medium | Dijkstra with counts |  |
| 3387 | [Maximize Amount After Two Days of Conversions](https://leetcode.com/problems/maximize-amount-after-two-days-of-conversions) | Medium | Weighted graph DFS |  |
| 2203 | [Minimum Weighted Subgraph With the Required Paths](https://leetcode.com/problems/minimum-weighted-subgraph-with-the-required-paths) | Hard | Dijkstra |  |
| 1368 | [Minimum Cost to Make at Least One Valid Path in a Grid](https://leetcode.com/problems/minimum-cost-to-make-at-least-one-valid-path-in-a-grid) | Hard | 0-1 BFS |  |
| 2290 | [Minimum Obstacle Removal to Reach Corner](https://leetcode.com/problems/minimum-obstacle-removal-to-reach-corner) | Hard | 0-1 BFS |  |
| 2577 | [Minimum Time to Visit a Cell In a Grid](https://leetcode.com/problems/minimum-time-to-visit-a-cell-in-a-grid) | Hard | Dijkstra on a grid |  |

</details>

### Trie

<details>
<summary>19 problems, 1 solved</summary>

| # | Problem | Difficulty | Technique | Solution |
| ---: | --- | --- | --- | --- |
| 14 | [Longest Common Prefix](https://leetcode.com/problems/longest-common-prefix) | Easy | Prefix scan | [Solution](problems/14-longest-common-prefix) |
| 3042 | [Count Prefix and Suffix Pairs I](https://leetcode.com/problems/count-prefix-and-suffix-pairs-i) | Easy | String matching |  |
| 208 | [Implement Trie (Prefix Tree)](https://leetcode.com/problems/implement-trie-prefix-tree) | Medium | Trie |  |
| 211 | [Design Add and Search Words Data Structure](https://leetcode.com/problems/design-add-and-search-words-data-structure) | Medium | Trie with DFS |  |
| 1268 | [Search Suggestions System](https://leetcode.com/problems/search-suggestions-system) | Medium | Trie |  |
| 3043 | [Find the Length of the Longest Common Prefix](https://leetcode.com/problems/find-the-length-of-the-longest-common-prefix) | Medium | Prefix set |  |
| 440 | [K-th Smallest in Lexicographical Order](https://leetcode.com/problems/k-th-smallest-in-lexicographical-order) | Hard | Trie counting walk |  |
| 676 | [Implement Magic Dictionary](https://leetcode.com/problems/implement-magic-dictionary) | Medium | Trie with DFS |  |
| 2452 | [Words Within Two Edits of Dictionary](https://leetcode.com/problems/words-within-two-edits-of-dictionary) | Medium | String matching |  |
| 1023 | [Camelcase Matching](https://leetcode.com/problems/camelcase-matching) | Medium | Subsequence check |  |
| 386 | [Lexicographical Numbers](https://leetcode.com/problems/lexicographical-numbers) | Medium | Trie counting walk |  |
| 792 | [Number of Matching Subsequences](https://leetcode.com/problems/number-of-matching-subsequences) | Medium | Waiting buckets |  |
| 336 | [Palindrome Pairs](https://leetcode.com/problems/palindrome-pairs) | Hard | Normalised key |  |
| 1233 | [Remove Sub-Folders from the Filesystem](https://leetcode.com/problems/remove-sub-folders-from-the-filesystem) | Medium | Prefix scan |  |
| 3597 | [Partition String](https://leetcode.com/problems/partition-string) | Medium | Seen set |  |
| 421 | [Maximum XOR of Two Numbers in an Array](https://leetcode.com/problems/maximum-xor-of-two-numbers-in-an-array) | Medium | Bit trie |  |
| 139 | [Word Break](https://leetcode.com/problems/word-break) | Medium | String DP |  |
| 212 | [Word Search II](https://leetcode.com/problems/word-search-ii) | Hard | Trie with DFS |  |
| 140 | [Word Break II](https://leetcode.com/problems/word-break-ii) | Hard | Memoised search |  |

</details>

### Dynamic Programming

<details>
<summary>130 problems, 2 solved</summary>

| # | Problem | Difficulty | Technique | Solution |
| ---: | --- | --- | --- | --- |
| 509 | [Fibonacci Number](https://leetcode.com/problems/fibonacci-number) | Easy | Fibonacci DP |  |
| 198 | [House Robber](https://leetcode.com/problems/house-robber) | Medium | Take or skip DP |  |
| 213 | [House Robber II](https://leetcode.com/problems/house-robber-ii) | Medium | Take or skip DP |  |
| 740 | [Delete and Earn](https://leetcode.com/problems/delete-and-earn) | Medium | Take or skip DP |  |
| 2140 | [Solving Questions With Brainpower](https://leetcode.com/problems/solving-questions-with-brainpower) | Medium | Take or skip DP |  |
| 91 | [Decode Ways](https://leetcode.com/problems/decode-ways) | Medium | Fibonacci DP |  |
| 790 | [Domino and Tromino Tiling](https://leetcode.com/problems/domino-and-tromino-tiling) | Medium | State machine DP |  |
| 935 | [Knight Dialer](https://leetcode.com/problems/knight-dialer) | Medium | State machine DP |  |
| 2327 | [Number of People Aware of a Secret](https://leetcode.com/problems/number-of-people-aware-of-a-secret) | Medium | Sliding window DP |  |
| 397 | [Integer Replacement](https://leetcode.com/problems/integer-replacement) | Medium | Bit greedy |  |
| 650 | [2 Keys Keyboard](https://leetcode.com/problems/2-keys-keyboard) | Medium | Prime factor sum |  |
| 309 | [Best Time to Buy and Sell Stock with Cooldown](https://leetcode.com/problems/best-time-to-buy-and-sell-stock-with-cooldown) | Medium | Buy/sell state DP |  |
| 714 | [Best Time to Buy and Sell Stock with Transaction Fee](https://leetcode.com/problems/best-time-to-buy-and-sell-stock-with-transaction-fee) | Medium | Buy/sell state DP |  |
| 338 | [Counting Bits](https://leetcode.com/problems/counting-bits) | Easy | Bit DP |  |
| 1025 | [Divisor Game](https://leetcode.com/problems/divisor-game) | Easy | Math identity |  |
| 121 | [Best Time to Buy and Sell Stock](https://leetcode.com/problems/best-time-to-buy-and-sell-stock) | Easy | Running min | [Solution](problems/121-buy-sell-stock) |
| 53 | [Maximum Subarray](https://leetcode.com/problems/maximum-subarray) | Medium | Kadane | [Solution](problems/53-maximum-subarray) |
| 152 | [Maximum Product Subarray](https://leetcode.com/problems/maximum-product-subarray) | Medium | Kadane with min and max |  |
| 1749 | [Maximum Absolute Sum of Any Subarray](https://leetcode.com/problems/maximum-absolute-sum-of-any-subarray) | Medium | Kadane |  |
| 123 | [Best Time to Buy and Sell Stock III](https://leetcode.com/problems/best-time-to-buy-and-sell-stock-iii) | Hard | Buy/sell state DP |  |
| 1137 | [N-th Tribonacci Number](https://leetcode.com/problems/n-th-tribonacci-number) | Easy | Fibonacci DP |  |
| 70 | [Climbing Stairs](https://leetcode.com/problems/climbing-stairs) | Easy | Fibonacci DP |  |
| 746 | [Min Cost Climbing Stairs](https://leetcode.com/problems/min-cost-climbing-stairs) | Easy | Fibonacci DP |  |
| 1186 | [Maximum Subarray Sum with One Deletion](https://leetcode.com/problems/maximum-subarray-sum-with-one-deletion) | Medium | Kadane with states |  |
| 1014 | [Best Sightseeing Pair](https://leetcode.com/problems/best-sightseeing-pair) | Medium | Running max |  |
| 122 | [Best Time to Buy and Sell Stock II](https://leetcode.com/problems/best-time-to-buy-and-sell-stock-ii) | Medium | Rises count |  |
| 188 | [Best Time to Buy and Sell Stock IV](https://leetcode.com/problems/best-time-to-buy-and-sell-stock-iv) | Hard | Buy/sell state DP |  |
| 3573 | [Best Time to Buy and Sell Stock V](https://leetcode.com/problems/best-time-to-buy-and-sell-stock-v) | Medium | Buy/sell state DP |  |
| 3196 | [Maximize Total Cost of Alternating Subarrays](https://leetcode.com/problems/maximize-total-cost-of-alternating-subarrays) | Medium | Kadane with states |  |
| 1937 | [Maximum Number of Points with Cost](https://leetcode.com/problems/maximum-number-of-points-with-cost) | Medium | Row DP with prefix max |  |
| 3147 | [Taking Maximum Energy From the Mystic Dungeon](https://leetcode.com/problems/taking-maximum-energy-from-the-mystic-dungeon) | Medium | Fibonacci DP |  |
| 2919 | [Minimum Increment Operations to Make Array Beautiful](https://leetcode.com/problems/minimum-increment-operations-to-make-array-beautiful) | Medium | Sliding window DP |  |
| 847 | [Shortest Path Visiting All Nodes](https://leetcode.com/problems/shortest-path-visiting-all-nodes) | Hard | Bitmask BFS |  |
| 322 | [Coin Change](https://leetcode.com/problems/coin-change) | Medium | Unbounded knapsack |  |
| 518 | [Coin Change II](https://leetcode.com/problems/coin-change-ii) | Medium | Unbounded knapsack |  |
| 377 | [Combination Sum IV](https://leetcode.com/problems/combination-sum-iv) | Medium | Unbounded knapsack |  |
| 279 | [Perfect Squares](https://leetcode.com/problems/perfect-squares) | Medium | Unbounded knapsack |  |
| 343 | [Integer Break](https://leetcode.com/problems/integer-break) | Medium | Split DP |  |
| 44 | [Wildcard Matching](https://leetcode.com/problems/wildcard-matching) | Hard | Two-string DP |  |
| 416 | [Partition Equal Subset Sum](https://leetcode.com/problems/partition-equal-subset-sum) | Medium | 0/1 knapsack |  |
| 474 | [Ones and Zeroes](https://leetcode.com/problems/ones-and-zeroes) | Medium | 0/1 knapsack |  |
| 1049 | [Last Stone Weight II](https://leetcode.com/problems/last-stone-weight-ii) | Medium | 0/1 knapsack |  |
| 1155 | [Number of Dice Rolls With Target Sum](https://leetcode.com/problems/number-of-dice-rolls-with-target-sum) | Medium | Bounded knapsack |  |
| 2787 | [Ways to Express an Integer as Sum of Powers](https://leetcode.com/problems/ways-to-express-an-integer-as-sum-of-powers) | Medium | 0/1 knapsack |  |
| 233 | [Number of Digit One](https://leetcode.com/problems/number-of-digit-one) | Hard | Digit DP |  |
| 118 | [Pascal's Triangle](https://leetcode.com/problems/pascals-triangle) | Easy | Grid DP |  |
| 119 | [Pascal's Triangle II](https://leetcode.com/problems/pascals-triangle-ii) | Easy | Grid DP |  |
| 1668 | [Maximum Repeating Substring](https://leetcode.com/problems/maximum-repeating-substring) | Easy | String DP |  |
| 62 | [Unique Paths](https://leetcode.com/problems/unique-paths) | Medium | Grid DP |  |
| 63 | [Unique Paths II](https://leetcode.com/problems/unique-paths-ii) | Medium | Grid DP |  |
| 64 | [Minimum Path Sum](https://leetcode.com/problems/minimum-path-sum) | Medium | Grid DP |  |
| 1931 | [Painting a Grid With Three Different Colors](https://leetcode.com/problems/painting-a-grid-with-three-different-colors) | Hard | Profile DP |  |
| 120 | [Triangle](https://leetcode.com/problems/triangle) | Medium | Grid DP |  |
| 931 | [Minimum Falling Path Sum](https://leetcode.com/problems/minimum-falling-path-sum) | Medium | Grid DP |  |
| 221 | [Maximal Square](https://leetcode.com/problems/maximal-square) | Medium | Grid DP |  |
| 1277 | [Count Square Submatrices with All Ones](https://leetcode.com/problems/count-square-submatrices-with-all-ones) | Medium | Grid DP |  |
| 2304 | [Minimum Path Cost in a Grid](https://leetcode.com/problems/minimum-path-cost-in-a-grid) | Medium | Grid DP |  |
| 115 | [Distinct Subsequences](https://leetcode.com/problems/distinct-subsequences) | Hard | Two-string DP |  |
| 3665 | [Twisted Mirror Path Count](https://leetcode.com/problems/twisted-mirror-path-count) | Medium | Grid DP |  |
| 3742 | [Maximum Path Score in a Grid](https://leetcode.com/problems/maximum-path-score-in-a-grid) | Medium | Grid DP |  |
| 799 | [Champagne Tower](https://leetcode.com/problems/champagne-tower) | Medium | Grid DP |  |
| 2556 | [Disconnect Path in a Binary Matrix by at Most One Flip](https://leetcode.com/problems/disconnect-path-in-a-binary-matrix-by-at-most-one-flip) | Medium | Grid DFS |  |
| 1143 | [Longest Common Subsequence](https://leetcode.com/problems/longest-common-subsequence) | Medium | Two-string DP |  |
| 552 | [Student Attendance Record II](https://leetcode.com/problems/student-attendance-record-ii) | Hard | State machine DP |  |
| 368 | [Largest Divisible Subset](https://leetcode.com/problems/largest-divisible-subset) | Medium | LIS DP |  |
| 1048 | [Longest String Chain](https://leetcode.com/problems/longest-string-chain) | Medium | LIS DP |  |
| 1218 | [Longest Arithmetic Subsequence of Given Difference](https://leetcode.com/problems/longest-arithmetic-subsequence-of-given-difference) | Medium | LIS with hash map |  |
| 1027 | [Longest Arithmetic Subsequence](https://leetcode.com/problems/longest-arithmetic-subsequence) | Medium | LIS with hash map |  |
| 873 | [Length of Longest Fibonacci Subsequence](https://leetcode.com/problems/length-of-longest-fibonacci-subsequence) | Medium | LIS with hash map |  |
| 3201 | [Find the Maximum Length of Valid Subsequence I](https://leetcode.com/problems/find-the-maximum-length-of-valid-subsequence-i) | Medium | Parity states |  |
| 1092 | [Shortest Common Supersequence](https://leetcode.com/problems/shortest-common-supersequence) | Hard | Two-string DP |  |
| 712 | [Minimum ASCII Delete Sum for Two Strings](https://leetcode.com/problems/minimum-ascii-delete-sum-for-two-strings) | Medium | Two-string DP |  |
| 72 | [Edit Distance](https://leetcode.com/problems/edit-distance) | Medium | Two-string DP |  |
| 97 | [Interleaving String](https://leetcode.com/problems/interleaving-string) | Medium | Two-string DP |  |
| 718 | [Maximum Length of Repeated Subarray](https://leetcode.com/problems/maximum-length-of-repeated-subarray) | Medium | Two-string DP |  |
| 5 | [Longest Palindromic Substring](https://leetcode.com/problems/longest-palindromic-substring) | Medium | Expand around centre |  |
| 818 | [Race Car](https://leetcode.com/problems/race-car) | Hard | Shortest-step DP |  |
| 983 | [Minimum Cost For Tickets](https://leetcode.com/problems/minimum-cost-for-tickets) | Medium | Unbounded knapsack |  |
| 1594 | [Maximum Non Negative Product in a Matrix](https://leetcode.com/problems/maximum-non-negative-product-in-a-matrix) | Medium | Grid DP |  |
| 516 | [Longest Palindromic Subsequence](https://leetcode.com/problems/longest-palindromic-subsequence) | Medium | Interval DP |  |
| 3472 | [Longest Palindromic Subsequence After at Most K Operations](https://leetcode.com/problems/longest-palindromic-subsequence-after-at-most-k-operations) | Medium | Interval DP |  |
| 300 | [Longest Increasing Subsequence](https://leetcode.com/problems/longest-increasing-subsequence) | Medium | LIS DP |  |
| 10 | [Regular Expression Matching](https://leetcode.com/problems/regular-expression-matching) | Hard | Two-string DP |  |
| 3202 | [Find the Maximum Length of Valid Subsequence II](https://leetcode.com/problems/find-the-maximum-length-of-valid-subsequence-ii) | Medium | Parity states |  |
| 845 | [Longest Mountain in Array](https://leetcode.com/problems/longest-mountain-in-array) | Medium | Run lengths |  |
| 3738 | [Longest Non-Decreasing Subarray After Replacing at Most One Element](https://leetcode.com/problems/longest-non-decreasing-subarray-after-replacing-at-most-one-element) | Medium | Prefix and suffix |  |
| 926 | [Flip String to Monotone Increasing](https://leetcode.com/problems/flip-string-to-monotone-increasing) | Medium | Prefix and suffix |  |
| 1653 | [Minimum Deletions to Make String Balanced](https://leetcode.com/problems/minimum-deletions-to-make-string-balanced) | Medium | Prefix and suffix |  |
| 2311 | [Longest Binary Subsequence Less Than or Equal to K](https://leetcode.com/problems/longest-binary-subsequence-less-than-or-equal-to-k) | Medium | Digit by digit greedy |  |
| 354 | [Russian Doll Envelopes](https://leetcode.com/problems/russian-doll-envelopes) | Hard | LIS DP |  |
| 486 | [Predict the Winner](https://leetcode.com/problems/predict-the-winner) | Medium | Game DP |  |
| 877 | [Stone Game](https://leetcode.com/problems/stone-game) | Medium | Game DP |  |
| 1140 | [Stone Game II](https://leetcode.com/problems/stone-game-ii) | Medium | Game DP |  |
| 464 | [Can I Win](https://leetcode.com/problems/can-i-win) | Medium | Bitmask game DP |  |
| 375 | [Guess Number Higher or Lower II](https://leetcode.com/problems/guess-number-higher-or-lower-ii) | Medium | Interval DP |  |
| 241 | [Different Ways to Add Parentheses](https://leetcode.com/problems/different-ways-to-add-parentheses) | Medium | Split DP |  |
| 3351 | [Sum of Good Subsequences](https://leetcode.com/problems/sum-of-good-subsequences) | Hard | LIS with hash map |  |
| 1525 | [Number of Good Ways to Split a String](https://leetcode.com/problems/number-of-good-ways-to-split-a-string) | Medium | Prefix and suffix |  |
| 898 | [Bitwise ORs of Subarrays](https://leetcode.com/problems/bitwise-ors-of-subarrays) | Medium | Rolling sets |  |
| 3434 | [Maximum Frequency After Subarray Operation](https://leetcode.com/problems/maximum-frequency-after-subarray-operation) | Medium | Kadane |  |
| 3129 | [Find All Possible Stable Binary Arrays I](https://leetcode.com/problems/find-all-possible-stable-binary-arrays-i) | Medium | State machine DP |  |
| 2572 | [Count the Number of Square-Free Subsets](https://leetcode.com/problems/count-the-number-of-square-free-subsets) | Medium | Bitmask DP |  |
| 3302 | [Find the Lexicographically Smallest Valid Sequence](https://leetcode.com/problems/find-the-lexicographically-smallest-valid-sequence) | Medium | Prefix and suffix |  |
| 1406 | [Stone Game III](https://leetcode.com/problems/stone-game-iii) | Hard | Game DP |  |
| 1039 | [Minimum Score Triangulation of Polygon](https://leetcode.com/problems/minimum-score-triangulation-of-polygon) | Medium | Interval DP |  |
| 813 | [Largest Sum of Averages](https://leetcode.com/problems/largest-sum-of-averages) | Medium | Partition DP |  |
| 1105 | [Filling Bookcase Shelves](https://leetcode.com/problems/filling-bookcase-shelves) | Medium | Partition DP |  |
| 1043 | [Partition Array for Maximum Sum](https://leetcode.com/problems/partition-array-for-maximum-sum) | Medium | Partition DP |  |
| 396 | [Rotate Function](https://leetcode.com/problems/rotate-function) | Medium | Rolling recurrence |  |
| 312 | [Burst Balloons](https://leetcode.com/problems/burst-balloons) | Hard | Interval DP |  |
| 55 | [Jump Game](https://leetcode.com/problems/jump-game) | Medium | Reach extension greedy |  |
| 45 | [Jump Game II](https://leetcode.com/problems/jump-game-ii) | Medium | Reach extension greedy |  |
| 1024 | [Video Stitching](https://leetcode.com/problems/video-stitching) | Medium | Reach extension greedy |  |
| 3660 | [Jump Game IX](https://leetcode.com/problems/jump-game-ix) | Medium | Prefix and suffix |  |
| 838 | [Push Dominoes](https://leetcode.com/problems/push-dominoes) | Medium | Prefix and suffix |  |
| 678 | [Valid Parenthesis String](https://leetcode.com/problems/valid-parenthesis-string) | Medium | Running balance |  |
| 32 | [Longest Valid Parentheses](https://leetcode.com/problems/longest-valid-parentheses) | Hard | Stack matching |  |
| 647 | [Palindromic Substrings](https://leetcode.com/problems/palindromic-substrings) | Medium | Expand around centre |  |
| 808 | [Soup Servings](https://leetcode.com/problems/soup-servings) | Medium | Probability DP |  |
| 688 | [Knight Probability in Chessboard](https://leetcode.com/problems/knight-probability-in-chessboard) | Medium | Probability DP |  |
| 1387 | [Sort Integers by The Power Value](https://leetcode.com/problems/sort-integers-by-the-power-value) | Medium | Memoised search |  |
| 788 | [Rotated Digits](https://leetcode.com/problems/rotated-digits) | Medium | Digit DP |  |
| 313 | [Super Ugly Number](https://leetcode.com/problems/super-ugly-number) | Medium | Multiple pointers merge |  |
| 403 | [Frog Jump](https://leetcode.com/problems/frog-jump) | Hard | Reachability sets |  |
| 918 | [Maximum Sum Circular Subarray](https://leetcode.com/problems/maximum-sum-circular-subarray) | Medium | Kadane with min and max |  |
| 3592 | [Inverse Coin Change](https://leetcode.com/problems/inverse-coin-change) | Medium | Unbounded knapsack |  |
| 583 | [Delete Operation for Two Strings](https://leetcode.com/problems/delete-operation-for-two-strings) | Medium | Two-string DP |  |
| 1884 | [Egg Drop With 2 Eggs and N Floors](https://leetcode.com/problems/egg-drop-with-2-eggs-and-n-floors) | Medium | Math identity |  |
| 1262 | [Greatest Sum Divisible by Three](https://leetcode.com/problems/greatest-sum-divisible-by-three) | Medium | Remainder DP |  |
| 2188 | [Minimum Time to Finish the Race](https://leetcode.com/problems/minimum-time-to-finish-the-race) | Hard | Partition DP |  |

</details>

### Math & Geometry

<details>
<summary>29 problems, 3 solved</summary>

| # | Problem | Difficulty | Technique | Solution |
| ---: | --- | --- | --- | --- |
| 9 | [Palindrome Number](https://leetcode.com/problems/palindrome-number) | Easy | Digit reversal | [Solution](problems/9-palindrome-number) |
| 13 | [Roman to Integer](https://leetcode.com/problems/roman-to-integer) | Easy | Symbol scan | [Solution](problems/13-roman-to-integer) |
| 66 | [Plus One](https://leetcode.com/problems/plus-one) | Easy | Digit carry |  |
| 326 | [Power of Three](https://leetcode.com/problems/power-of-three) | Easy | Math identity |  |
| 7 | [Reverse Integer](https://leetcode.com/problems/reverse-integer) | Medium | Digit reversal |  |
| 12 | [Integer to Roman](https://leetcode.com/problems/integer-to-roman) | Medium | Largest fit greedy |  |
| 43 | [Multiply Strings](https://leetcode.com/problems/multiply-strings) | Medium | Digit carry |  |
| 50 | [Pow(x, n)](https://leetcode.com/problems/powx-n) | Medium | Fast exponentiation |  |
| 166 | [Fraction to Recurring Decimal](https://leetcode.com/problems/fraction-to-recurring-decimal) | Medium | Remainder cycle |  |
| 1015 | [Smallest Integer Divisible by K](https://leetcode.com/problems/smallest-integer-divisible-by-k) | Medium | Remainder cycle |  |
| 1780 | [Check if Number is a Sum of Powers of Three](https://leetcode.com/problems/check-if-number-is-a-sum-of-powers-of-three) | Medium | Base conversion |  |
| 172 | [Factorial Trailing Zeroes](https://leetcode.com/problems/factorial-trailing-zeroes) | Medium | Math identity |  |
| 1922 | [Count Good Numbers](https://leetcode.com/problems/count-good-numbers) | Medium | Fast exponentiation |  |
| 319 | [Bulb Switcher](https://leetcode.com/problems/bulb-switcher) | Medium | Math identity |  |
| 204 | [Count Primes](https://leetcode.com/problems/count-primes) | Medium | Prime sieve |  |
| 1492 | [The kth Factor of n](https://leetcode.com/problems/the-kth-factor-of-n) | Medium | Divisor enumeration |  |
| 2396 | [Strictly Palindromic Number](https://leetcode.com/problems/strictly-palindromic-number) | Medium | Math identity |  |
| 412 | [Fizz Buzz](https://leetcode.com/problems/fizz-buzz) | Easy | Simulation | [Solution](problems/412-fizz-buzz) |
| 415 | [Add Strings](https://leetcode.com/problems/add-strings) | Easy | Digit carry |  |
| 1071 | [Greatest Common Divisor of Strings](https://leetcode.com/problems/greatest-common-divisor-of-strings) | Easy | Math identity |  |
| 3623 | [Count Number of Trapezoids I](https://leetcode.com/problems/count-number-of-trapezoids-i) | Medium | Pair counting |  |
| 939 | [Minimum Area Rectangle](https://leetcode.com/problems/minimum-area-rectangle) | Medium | Seen set |  |
| 963 | [Minimum Area Rectangle II](https://leetcode.com/problems/minimum-area-rectangle-ii) | Medium | Group by key |  |
| 3625 | [Count Number of Trapezoids II](https://leetcode.com/problems/count-number-of-trapezoids-ii) | Hard | Pair counting |  |
| 539 | [Minimum Time Difference](https://leetcode.com/problems/minimum-time-difference) | Medium | Adjacent comparison |  |
| 3404 | [Count Special Subsequences](https://leetcode.com/problems/count-special-subsequences) | Medium | Pair counting |  |
| 2364 | [Count Number of Bad Pairs](https://leetcode.com/problems/count-number-of-bad-pairs) | Medium | Pair counting |  |
| 840 | [Magic Squares In Grid](https://leetcode.com/problems/magic-squares-in-grid) | Medium | Grid counting |  |
| 3025 | [Find the Number of Ways to Place People I](https://leetcode.com/problems/find-the-number-of-ways-to-place-people-i) | Medium | Sort then greedy |  |

</details>

### Design

<details>
<summary>18 problems, 0 solved</summary>

| # | Problem | Difficulty | Technique | Solution |
| ---: | --- | --- | --- | --- |
| 1603 | [Design Parking System](https://leetcode.com/problems/design-parking-system) | Easy | Counters |  |
| 380 | [Insert Delete GetRandom O(1)](https://leetcode.com/problems/insert-delete-getrandom-o1) | Medium | Array plus index map |  |
| 146 | [LRU Cache](https://leetcode.com/problems/lru-cache) | Medium | Hash map plus linked list |  |
| 2013 | [Detect Squares](https://leetcode.com/problems/detect-squares) | Medium | Frequency map |  |
| 900 | [RLE Iterator](https://leetcode.com/problems/rle-iterator) | Medium | Read/write pointers |  |
| 535 | [Encode and Decode TinyURL](https://leetcode.com/problems/encode-and-decode-tinyurl) | Medium | Two-way map |  |
| 284 | [Peeking Iterator](https://leetcode.com/problems/peeking-iterator) | Medium | Controlled stack iterator |  |
| 384 | [Shuffle an Array](https://leetcode.com/problems/shuffle-an-array) | Medium | Fisher-Yates |  |
| 2069 | [Walking Robot Simulation II](https://leetcode.com/problems/walking-robot-simulation-ii) | Medium | Simulation |  |
| 2043 | [Simple Bank System](https://leetcode.com/problems/simple-bank-system) | Medium | Simulation |  |
| 1865 | [Finding Pairs With a Certain Sum](https://leetcode.com/problems/finding-pairs-with-a-certain-sum) | Medium | Complement lookup |  |
| 381 | [Insert Delete GetRandom O(1) - Duplicates allowed](https://leetcode.com/problems/insert-delete-getrandom-o1-duplicates-allowed) | Hard | Array plus index map |  |
| 3484 | [Design Spreadsheet](https://leetcode.com/problems/design-spreadsheet) | Medium | Careful parsing |  |
| 1244 | [Design A Leaderboard](https://leetcode.com/problems/design-a-leaderboard) | Medium | Top-k heap |  |
| 1396 | [Design Underground System](https://leetcode.com/problems/design-underground-system) | Medium | Group by key |  |
| 1476 | [Subrectangle Queries](https://leetcode.com/problems/subrectangle-queries) | Medium | Update log |  |
| 2502 | [Design Memory Allocator](https://leetcode.com/problems/design-memory-allocator) | Medium | Run lengths |  |
| 460 | [LFU Cache](https://leetcode.com/problems/lfu-cache) | Hard | Hash map plus linked list |  |

</details>

### Bit Manipulation

<details>
<summary>10 problems, 0 solved</summary>

| # | Problem | Difficulty | Technique | Solution |
| ---: | --- | --- | --- | --- |
| 190 | [Reverse Bits](https://leetcode.com/problems/reverse-bits) | Easy | Bit shifting |  |
| 136 | [Single Number](https://leetcode.com/problems/single-number) | Easy | XOR cancelling |  |
| 371 | [Sum of Two Integers](https://leetcode.com/problems/sum-of-two-integers) | Medium | Bit arithmetic |  |
| 29 | [Divide Two Integers](https://leetcode.com/problems/divide-two-integers) | Medium | Bit arithmetic |  |
| 137 | [Single Number II](https://leetcode.com/problems/single-number-ii) | Medium | Bit counting |  |
| 1930 | [Unique Length-3 Palindromic Subsequences](https://leetcode.com/problems/unique-length-3-palindromic-subsequences) | Medium | Position map |  |
| 779 | [K-th Symbol in Grammar](https://leetcode.com/problems/k-th-symbol-in-grammar) | Medium | Bit counting |  |
| 318 | [Maximum Product of Word Lengths](https://leetcode.com/problems/maximum-product-of-word-lengths) | Medium | Letter bitmask |  |
| 2657 | [Find the Prefix Common Array of Two Arrays](https://leetcode.com/problems/find-the-prefix-common-array-of-two-arrays) | Medium | Seen set |  |
| 782 | [Transform to Chessboard](https://leetcode.com/problems/transform-to-chessboard) | Hard | Parity greedy |  |

</details>

### Advanced DS (Segment Tree / BIT / Ordered Set)

<details>
<summary>10 problems, 0 solved</summary>

| # | Problem | Difficulty | Technique | Solution |
| ---: | --- | --- | --- | --- |
| 3477 | [Fruits Into Baskets II](https://leetcode.com/problems/fruits-into-baskets-ii) | Easy | Simulation |  |
| 2363 | [Merge Similar Items](https://leetcode.com/problems/merge-similar-items) | Easy | Group by key |  |
| 406 | [Queue Reconstruction by Height](https://leetcode.com/problems/queue-reconstruction-by-height) | Medium | Sort then greedy |  |
| 3380 | [Maximum Area Rectangle With Point Constraints I](https://leetcode.com/problems/maximum-area-rectangle-with-point-constraints-i) | Medium | Grid counting |  |
| 673 | [Number of Longest Increasing Subsequence](https://leetcode.com/problems/number-of-longest-increasing-subsequence) | Medium | LIS DP |  |
| 2817 | [Minimum Absolute Difference Between Elements With Constraint](https://leetcode.com/problems/minimum-absolute-difference-between-elements-with-constraint) | Medium | Sorted containers |  |
| 3479 | [Fruits Into Baskets III](https://leetcode.com/problems/fruits-into-baskets-iii) | Medium | Segment tree |  |
| 307 | [Range Sum Query - Mutable](https://leetcode.com/problems/range-sum-query-mutable) | Medium | Fenwick tree |  |
| 3737 | [Count Subarrays With Majority Element I](https://leetcode.com/problems/count-subarrays-with-majority-element-i) | Medium | Expand from each start |  |
| 315 | [Count of Smaller Numbers After Self](https://leetcode.com/problems/count-of-smaller-numbers-after-self) | Hard | Fenwick tree |  |

</details>

## Also solved

Problems in this repo that are not on the practice list yet.

| # | Solution |
| ---: | --- |
| 246 | [246-strobogrammatic-number](problems/246-strobogrammatic-number) |
| 389 | [389-find-the-difference](problems/389-find-the-difference) |
| 557 | [557-reverse-words-III](problems/557-reverse-words-III) |
| 821 | [821-shortest-distance-to-a-characater](problems/821-shortest-distance-to-a-characater) |
| 917 | [917-reverse-only-letters](problems/917-reverse-only-letters) |
| 1002 | [1002-find-common-characters](problems/1002-find-common-characters) |
| 1189 | [1189-maximum-number-of-balloons](problems/1189-maximum-number-of-balloons) |
| 1332 | [1332-remove-palindromic-subsequences](problems/1332-remove-palindromic-subsequences) |
| 1832 | [1832-is-pangram](problems/1832-is-pangram) |
| 2108 | [2108-first-palindrome-in-array](problems/2108-first-palindrome-in-array) |

