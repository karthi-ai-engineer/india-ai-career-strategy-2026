# Core-fundamentals question bank: DSA, LLD, HLD, CS fundamentals, behavioural

*Interview-first 6-month plan (Jan–Jun 2027). Compiled 21 Dec 2026 for a Python engineer with ~2 YOE (≈2.5 when interviewing; corrected from the 1–1.5 in the brief) targeting SDE-2-equivalent roles at Indian product companies, Big Tech India (Google, Amazon, Microsoft, Uber, Atlassian) and AI startups.*

**How to read this file**
- **[E]** marks my estimate or inference. Anything without [E] comes from the source cited in §10.
- **†** = probably LeetCode-Premium-locked (from my knowledge plus NeetCode's `premium` flag; check before relying on it). **‡** = added as an India-company reserve row (see §2 method).
- "Search snippet" means the claim came from a search-engine summary of a page that I did not fetch myself. Many LeetCode Discuss and Glassdoor pages return HTTP 403 to automated fetches, so those claims are labelled that way.
- **All LeetCode numbers in the generated tables were looked up mechanically from slugs**, using the snehasishroy company-wise CSVs (which carry IDs) and cross-checked against NeetCode's `.problemSiteData.json`. If a number could not be resolved, the cell is blank. No numbers were typed from memory. Numbers in the prose (§1b anchors, the +25 set, §4) were typed, then each was verified against the same slug map. SQL numbers were checked against the doocs/leetcode `DATABASE_README_EN.md` index.

**Bottom line [E]**
1. **DSA is the gate everywhere.** In the 2025–26 LeetCode company tags, the same ~60 problems lead at Google, Amazon and Microsoft. The rest of the weight sits on 6 families: hashing, two-pointers/sliding window, binary search on answer, monotonic stack, graph BFS/DFS (including topo sort and union-find), and DP. Uber and PhonePe lean noticeably harder on graphs and union-find. Atlassian leans on "design a data structure" problems.
2. **Machine coding (LLD) is the differentiator at Indian product companies** (Flipkart, Swiggy, PhonePe, Razorpay, Uber India, Meesho). It is graded on **working, demoable code first**, then modularity and extensibility. Microsoft and Amazon SDE-2 loops also include LLD.
3. **HLD matters at the SDE-2 bar, which is this candidate's target at ~2.5 YOE.** (For SDE-1 it is usually one light round or none [E].) Learn the framework plus about 12 prompts. Add 2 AI-system prompts (RAG platform, LLM gateway) for AI startups.
4. **CS fundamentals and SQL are a small, cheap layer.** They are mostly probed at Oracle, Microsoft, Adobe, Goldman-style companies, and as warm-ups [E].
5. **Behavioural can veto an offer** at Amazon (LPs in every round), Atlassian (failing the values round is reportedly an automatic no-hire) and Google (G&L). Prepare 8–10 STAR stories and map them to the questions in §8.

---

## 1. Pattern ranking

### 1a. Measured: pattern share in 2025–26 LeetCode company tags
**Data.** Source: liquidslr/leetcode-company-wise-problems, last pushed **2026-12-21**. Sample:
- the top 150 problems from the **6-month** lists for Google, Amazon and Microsoft;
- Uber's full 6-month list (20 rows);
- the **all-time** lists for Atlassian, Flipkart, PhonePe, Swiggy and Razorpay, whose 6-month lists have fewer than 15 rows;
- Zomato, Meesho, Walmart and Adobe at weight 0.4.

**Method.** Each problem gets **one primary pattern**. Where the problem is in NeetCode's list, I used NeetCode's label. Otherwise I applied a rule over LeetCode's topic tags. Note: "Hashing / arrays" absorbs many easy array problems, so it is inflated.

**Weights.** The "freq-weighted" column weights each problem by LeetCode's per-company frequency score (0–100). **This is an [E] proxy, not interview-round frequency.** LeetCode frequency is normalised per company, so absolute values cannot be compared across companies.

| Rank | Pattern | Freq-weighted share [E] | Share of problem count | Top-3 pattern at (companies) |
|---|---|---|---|---|
| 1 | Hashing / arrays | 12.8% | 12.9% | Google, Amazon, Microsoft, Atlassian, Swiggy |
| 2 | Binary search (incl. on answer) | 9.1% | 8.9% | Google, Flipkart, Razorpay |
| 3 | Stack / monotonic stack | 8.5% | 8.4% | Amazon, Microsoft, Flipkart, PhonePe, Swiggy, Razorpay |
| 4 | Two pointers | 6.8% | 7.0% | Google, Amazon, Microsoft |
| 5 | Sliding window | 6.6% | 6.3% | Swiggy |
| 6 | DP 1-D | 5.8% | 6.5% | PhonePe |
| 7 | Matrix / math simulation | 5.4% | 5.9% |  |
| 8 | Graph BFS/DFS (grid & adjacency) | 5.3% | 5.5% | Uber, Flipkart, PhonePe |
| 9 | Design (data-structure) | 5.1% | 4.7% | Uber, Atlassian |
| 10 | Trees (DFS/BFS) | 4.5% | 4.8% | Atlassian |
| 11 | Linked list | 4.3% | 4.3% |  |
| 12 | DP 2-D / strings | 3.5% | 3.7% |  |
| 13 | Backtracking | 3.4% | 3.5% |  |
| 14 | Heap / Top-K | 3.3% | 3.6% | Uber |
| 15 | Greedy | 3.1% | 2.9% | Razorpay |
| 16 | Graph: topological sort | 2.5% | 2.3% |  |
| 17 | Prefix sum + hashmap | 2.4% | 2.4% |  |
| 18 | Union-Find | 2.0% | 1.5% |  |
| 19 | Intervals / sweep line | 1.8% | 1.5% |  |
| 20 | Shortest path / advanced graph | 1.8% | 1.4% |  |
| 21 | Bit manipulation | 1.8% | 1.8% |  |
| 22 | Trie | 0.2% | 0.2% |  |

### 1b. Estimated interview frequency: the ~20 patterns to drill, in priority order [E]
This list combines §1a with the overlap of Blind 75 / NeetCode 150 / Striver and with the interview reports in §5–§6. "Est. share" is a rough guess at the fraction of India SDE-1/2 DSA rounds where the pattern is the main idea.

| Prio | Pattern | Est. share of DSA rounds [E] | Where it is over-weighted | Anchor problems (LC #) |
|---|---|---|---|---|
| 1 | Hash map / set + counting | 15–20% | Everyone; Google/Amazon/Microsoft screens | 1, 49, 128, 347, 560 |
| 2 | Sliding window (variable + fixed) | 8–10% | Amazon, Microsoft, Swiggy | 3, 76, 424, 239, 1423 |
| 3 | Two pointers / sorting | 8–10% | Google, Amazon, Microsoft | 15, 11, 42, 75, 31 |
| 4 | Binary search, including "binary search on the answer" | 7–9% | Google, Flipkart, PhonePe | 33, 4, 875, 1482, 410, 1011 |
| 5 | Graph BFS/DFS on grids and adjacency lists | 7–9% | Uber, PhonePe, Flipkart | 200, 994, 815, 749, 2812 |
| 6 | Monotonic stack / deque | 6–8% | Flipkart, PhonePe, Microsoft | 739, 496, 84, 402, 735, 1438 |
| 7 | Trees: DFS/BFS, LCA, serialize | 6–8% | Atlassian, Amazon, Flipkart | 236, 297, 124, 103, 98 |
| 8 | DP 1-D (house robber, coin change, LIS, Kadane) | 6–8% | Microsoft, PhonePe | 70, 198, 322, 300, 53, 139 |
| 9 | Design-a-data-structure (LRU, LFU, hit counter, time-KV) | 5–7% | Atlassian, Uber, Amazon | 146, 460, 981, 2034, 1429, 359 |
| 10 | Heap / Top-K / two heaps | 4–6% | Uber, Amazon | 215, 347, 295, 621, 23 |
| 11 | Intervals / sweep line | 3–5% | Atlassian, Google, Uber | 56, 253, 57, 435, 729 |
| 12 | Linked list manipulation | 3–5% | Microsoft, Amazon | 2, 206, 23, 138, 25 |
| 13 | DP 2-D / string DP (LCS, edit distance, distinct subsequences, palindromes) | 3–5% | Swiggy, Google | 1143, 72, 115, 5 (the table labels 5 as DP 1-D, per NeetCode) |
| 14 | Topological sort | 3–4% | Uber, Google, Flipkart | 207, 210, 269, 851 |
| 15 | Union-Find (DSU) | 2–4% | Uber, PhonePe | 305, 1101, 947, 2948, 1202 |
| 16 | Backtracking | 2–4% | Google, Amazon | 78, 17, 79, 22, 51 |
| 17 | Prefix sum + hash map | 2–4% | Microsoft, Amazon | 560, 525, 238 |
| 18 | Greedy | 2–4% | Flipkart, PhonePe, Razorpay | 55, 45, 134, 621 |
| 19 | Shortest path (Dijkstra / BFS-with-state / Bellman-Ford K-stops) | 2–3% | Flipkart, PhonePe, Atlassian | 743, 787, 1928, 2093 |
| 20 | Trie | 1–2% | Google, Amazon | 208, 211, 14 |
| 21 | Matrix simulation and math | 1–3% | Microsoft, Google | 54, 48, 50 |
| 22 | Bit manipulation | ≤1–2% | Atlassian, Uber | 136, 191, 338, 2571 |

---

## 2. Top 100 DSA must-solve

**Method [E].** For each target company I took one list: its 6-month list (top 150) if that list has at least 15 rows, otherwise its all-time list.
- **Score** = Σ over companies of weight × (LeetCode frequency ÷ 100). Google, Amazon, Microsoft, Uber, Atlassian, Flipkart, PhonePe, Swiggy and Razorpay have weight 1.0. Zomato, Meesho, Walmart, Adobe, Salesforce, Oracle, Paytm and Intuit have weight 0.4.
- **Bonus:** +0.5 if the problem is in NeetCode 150 (+0.2 if it is only in the wider NeetCode list), and +0.25 if it is in Blind 75.
- **Excluded as low-signal or online-assessment artifacts:** Palindrome Number, Reverse Integer, Zigzag Conversion, atoi, Roman to Integer, Concatenation of Array, Merge Strings Alternately, and LC 3413 (Amazon's 6-month #1, very likely an OA question [E]).
- **Rows 1–85** come straight from the score. **Rows 86–100 (‡)** are reserved for the highest-scoring problems on the India-company lists (Uber, Atlassian, Flipkart, PhonePe, Swiggy, Razorpay; 6-month lists weighted above all-time) that the Google/Amazon/Microsoft weighting buries.
- **Score column on ‡ rows:** rows 86–100 are ordered by the India-company score, but the column shows the global score, so they look out of order. shows which of the 9 target companies tag the problem in any window. A problem tagged by many companies is more robust than one with a high score.

| # | LC # | Problem | Pattern | Diff | Target-co tags (LeetCode company tag, any window) | NC150 / B75 | Score [E] |
|---|---|---|---|---|---|---|---|
| 1 | 56 | Merge Intervals | Intervals / sweep line | Medium | Google, Amazon, Microsoft, Uber, Atlassian, Flipkart, Swiggy, Razorpay | NC150 / B75 | 6.79 |
| 2 | 146 | LRU Cache | Design (data-structure) | Medium | Google, Amazon, Microsoft, Uber, Atlassian, Flipkart, PhonePe, Razorpay | NC150 | 6.17 |
| 3 | 1 | Two Sum | Hashing / arrays | Easy | Google, Amazon, Microsoft, Uber, Atlassian, Flipkart, PhonePe | NC150 / B75 | 5.74 |
| 4 | 200 | Number of Islands | Graph BFS/DFS (grid & adjacency) | Medium | Google, Amazon, Microsoft, Uber, PhonePe | NC150 / B75 | 5.28 |
| 5 | 3 | Longest Substring Without Repeating Characters | Sliding window | Medium | Google, Amazon, Microsoft, Uber, Atlassian, Swiggy | NC150 / B75 | 5.21 |
| 6 | 121 | Best Time to Buy and Sell Stock | Sliding window | Easy | Google, Amazon, Microsoft, Uber, Atlassian, Flipkart, Swiggy | NC150 / B75 | 5.11 |
| 7 | 42 | Trapping Rain Water | Stack / monotonic stack | Hard | Google, Amazon, Microsoft, Uber, Flipkart, PhonePe, Swiggy | NC150 | 5.03 |
| 8 | 20 | Valid Parentheses | Stack / monotonic stack | Easy | Google, Amazon, Microsoft, Uber, Flipkart, PhonePe | NC150 / B75 | 4.58 |
| 9 | 15 | 3Sum | Two pointers | Medium | Google, Amazon, Microsoft, Flipkart, PhonePe | NC150 / B75 | 4.17 |
| 10 | 128 | Longest Consecutive Sequence | Hashing / arrays | Medium | Google, Amazon, Microsoft, Uber, Atlassian, Swiggy | NC150 / B75 | 4.16 |
| 11 | 49 | Group Anagrams | Hashing / arrays | Medium | Google, Amazon, Microsoft, Uber, PhonePe | NC150 / B75 | 4.13 |
| 12 | 53 | Maximum Subarray | DP 1-D | Medium | Google, Amazon, Microsoft, Atlassian, PhonePe, Swiggy | NC150 / B75 | 4.10 |
| 13 | 207 | Course Schedule | Graph: topological sort | Medium | Google, Amazon, Microsoft, Uber, Flipkart, Swiggy | NC150 / B75 | 4.08 |
| 14 | 253 | Meeting Rooms II † | Intervals / sweep line | Medium | Google, Amazon, Microsoft, Uber, Atlassian | NC150 / B75 | 4.05 |
| 15 | 79 | Word Search | Backtracking | Medium | Google, Amazon, Microsoft, Uber, Atlassian | NC150 / B75 | 3.86 |
| 16 | 215 | Kth Largest Element in an Array | Heap / Top-K | Medium | Google, Amazon, Microsoft, Uber, Flipkart | NC150 | 3.78 |
| 17 | 347 | Top K Frequent Elements | Hashing / arrays | Medium | Google, Amazon, Microsoft, Uber, Atlassian | NC150 / B75 | 3.75 |
| 18 | 5 | Longest Palindromic Substring | DP 1-D | Medium | Google, Amazon, Microsoft, Uber, Flipkart, PhonePe | NC150 / B75 | 3.73 |
| 19 | 994 | Rotting Oranges | Graph BFS/DFS (grid & adjacency) | Medium | Google, Amazon, Microsoft, Uber, Flipkart | NC150 | 3.72 |
| 20 | 11 | Container With Most Water | Two pointers | Medium | Google, Amazon, Microsoft, Uber, Flipkart | NC150 / B75 | 3.53 |
| 21 | 54 | Spiral Matrix | Matrix / math simulation | Medium | Google, Amazon, Microsoft, Uber, Flipkart, PhonePe | NC150 / B75 | 3.47 |
| 22 | 295 | Find Median from Data Stream | Heap / Top-K | Hard | Google, Amazon, Microsoft, Uber, Flipkart | NC150 / B75 | 3.46 |
| 23 | 76 | Minimum Window Substring | Sliding window | Hard | Google, Amazon, Microsoft, Uber, Swiggy | NC150 / B75 | 3.40 |
| 24 | 4 | Median of Two Sorted Arrays | Binary search (incl. on answer) | Hard | Google, Amazon, Microsoft, Uber, Flipkart | NC150 | 3.39 |
| 25 | 210 | Course Schedule II | Graph: topological sort | Medium | Google, Amazon, Microsoft, Uber, Flipkart | NC150 | 3.27 |
| 26 | 23 | Merge k Sorted Lists | Linked list | Hard | Google, Amazon, Microsoft, Uber, Flipkart | NC150 / B75 | 3.25 |
| 27 | 322 | Coin Change | DP 1-D | Medium | Google, Amazon, Microsoft, Uber, PhonePe | NC150 / B75 | 3.22 |
| 28 | 33 | Search in Rotated Sorted Array | Binary search (incl. on answer) | Medium | Google, Amazon, Microsoft, Uber, Flipkart | NC150 / B75 | 3.19 |
| 29 | 2 | Add Two Numbers | Linked list | Medium | Google, Amazon, Microsoft, Uber | NC150 | 3.18 |
| 30 | 735 | Asteroid Collision | Stack / monotonic stack | Medium | Google, Amazon, Microsoft, Uber, Flipkart, PhonePe, Swiggy | NC-all | 3.15 |
| 31 | 560 | Subarray Sum Equals K | Prefix sum + hashmap | Medium | Google, Amazon, Microsoft, Flipkart | NC-all | 3.10 |
| 32 | 70 | Climbing Stairs | DP 1-D | Easy | Google, Amazon, Microsoft | NC150 / B75 | 3.06 |
| 33 | 206 | Reverse Linked List | Linked list | Easy | Google, Amazon, Microsoft, Uber | NC150 / B75 | 3.05 |
| 34 | 31 | Next Permutation | Two pointers | Medium | Google, Amazon, Microsoft, Uber, Flipkart |  | 3.00 |
| 35 | 198 | House Robber | DP 1-D | Medium | Google, Amazon, Microsoft, Uber | NC150 / B75 | 3.00 |
| 36 | 875 | Koko Eating Bananas | Binary search (incl. on answer) | Medium | Google, Amazon, Microsoft, Uber, Atlassian, Flipkart, Swiggy | NC150 | 2.97 |
| 37 | 55 | Jump Game | Greedy | Medium | Google, Amazon, Microsoft, Flipkart | NC150 / B75 | 2.91 |
| 38 | 239 | Sliding Window Maximum | Sliding window | Hard | Google, Amazon, Microsoft, Uber, PhonePe | NC150 | 2.89 |
| 39 | 496 | Next Greater Element I | Stack / monotonic stack | Easy | Google, Amazon, Microsoft, Uber, Flipkart, Swiggy | NC-all | 2.88 |
| 40 | 17 | Letter Combinations of a Phone Number | Backtracking | Medium | Google, Amazon, Microsoft, Uber, PhonePe | NC150 | 2.81 |
| 41 | 125 | Valid Palindrome | Two pointers | Easy | Google, Amazon, Microsoft, Uber | NC150 / B75 | 2.75 |
| 42 | 84 | Largest Rectangle in Histogram | Stack / monotonic stack | Hard | Google, Amazon, Microsoft, Uber, Flipkart | NC150 | 2.72 |
| 43 | 739 | Daily Temperatures | Stack / monotonic stack | Medium | Google, Amazon, Microsoft, Flipkart, Swiggy | NC150 | 2.68 |
| 44 | 14 | Longest Common Prefix | Hashing / arrays | Easy | Google, Amazon, Microsoft, Uber, PhonePe | NC-all | 2.67 |
| 45 | 78 | Subsets | Backtracking | Medium | Google, Amazon, Microsoft, Uber, Flipkart | NC150 | 2.66 |
| 46 | 402 | Remove K Digits | Stack / monotonic stack | Medium | Google, Amazon, Microsoft, PhonePe | NC-all | 2.60 |
| 47 | 238 | Product of Array Except Self | Hashing / arrays | Medium | Google, Amazon, Microsoft, Uber | NC150 / B75 | 2.57 |
| 48 | 424 | Longest Repeating Character Replacement | Sliding window | Medium | Google, Amazon, Microsoft | NC150 / B75 | 2.54 |
| 49 | 242 | Valid Anagram | Hashing / arrays | Easy | Google, Amazon, Microsoft, Uber | NC150 / B75 | 2.52 |
| 50 | 394 | Decode String | Stack / monotonic stack | Medium | Google, Amazon, Microsoft, PhonePe, Razorpay | NC-all | 2.50 |
| 51 | 22 | Generate Parentheses | Stack / monotonic stack | Medium | Google, Amazon, Microsoft, Uber, Flipkart | NC150 | 2.49 |
| 52 | 115 | Distinct Subsequences | DP 2-D / strings | Hard | Google, Amazon, Microsoft, Swiggy | NC150 | 2.49 |
| 53 | 217 | Contains Duplicate | Hashing / arrays | Easy | Google, Amazon, Microsoft | NC150 / B75 | 2.43 |
| 54 | 21 | Merge Two Sorted Lists | Linked list | Easy | Google, Amazon, Microsoft | NC150 / B75 | 2.41 |
| 55 | 51 | N-Queens | Backtracking | Hard | Google, Amazon, Microsoft | NC150 | 2.38 |
| 56 | 88 | Merge Sorted Array | Two pointers | Easy | Google, Amazon, Microsoft, Swiggy | NC-all | 2.37 |
| 57 | 387 | First Unique Character in a String | Hashing / arrays | Easy | Google, Amazon, Microsoft, Razorpay |  | 2.36 |
| 58 | 269 | Alien Dictionary † | Graph: topological sort | Hard | Google, Amazon, Microsoft, Uber | NC150 / B75 | 2.34 |
| 59 | 283 | Move Zeroes | Two pointers | Easy | Google, Amazon, Microsoft, Uber | NC-all | 2.32 |
| 60 | 904 | Fruit Into Baskets | Sliding window | Medium | Google, Amazon, Microsoft | NC-all | 2.31 |
| 61 | 155 | Min Stack | Design (data-structure) | Medium | Google, Amazon, Microsoft, Uber, Atlassian, Flipkart | NC150 | 2.30 |
| 62 | 98 | Validate Binary Search Tree | Trees (DFS/BFS) | Medium | Google, Amazon, Microsoft | NC150 / B75 | 2.29 |
| 63 | 139 | Word Break | DP 1-D | Medium | Google, Amazon, Microsoft, Uber | NC150 / B75 | 2.29 |
| 64 | 169 | Majority Element | Hashing / arrays | Easy | Google, Amazon, Microsoft | NC-all | 2.27 |
| 65 | 138 | Copy List with Random Pointer | Linked list | Medium | Google, Amazon, Microsoft, Uber, Flipkart | NC150 | 2.26 |
| 66 | 1423 | Maximum Points You Can Obtain from Cards | Sliding window | Medium | Google, Amazon, Microsoft, Uber, Flipkart, PhonePe | NC-all | 2.18 |
| 67 | 50 | Pow(x, n) | Matrix / math simulation | Medium | Google, Amazon, Microsoft | NC150 | 2.16 |
| 68 | 26 | Remove Duplicates from Sorted Array | Two pointers | Easy | Google, Amazon, Microsoft | NC-all | 2.14 |
| 69 | 75 | Sort Colors | Two pointers | Medium | Google, Amazon, Microsoft, Uber, Swiggy | NC-all | 2.11 |
| 70 | 410 | Split Array Largest Sum | Binary search (incl. on answer) | Hard | Google, Amazon, Microsoft, Uber, Flipkart | NC-all | 2.06 |
| 71 | 48 | Rotate Image | Matrix / math simulation | Medium | Google, Amazon, Microsoft, Uber, Flipkart | NC150 / B75 | 2.03 |
| 72 | 134 | Gas Station | Greedy | Medium | Google, Amazon, Microsoft, Flipkart, PhonePe | NC150 | 2.02 |
| 73 | 167 | Two Sum II - Input Array Is Sorted | Two pointers | Medium | Google, Amazon, Microsoft | NC150 | 1.98 |
| 74 | 18 | 4Sum | Two pointers | Medium | Google, Amazon, Microsoft | NC-all | 1.96 |
| 75 | 103 | Binary Tree Zigzag Level Order Traversal | Trees (DFS/BFS) | Medium | Google, Amazon, Microsoft, Flipkart | NC-all | 1.94 |
| 76 | 202 | Happy Number | Matrix / math simulation | Easy | Google, Amazon, Microsoft, Uber, Swiggy | NC150 | 1.93 |
| 77 | 152 | Maximum Product Subarray | DP 1-D | Medium | Google, Amazon, Microsoft, Swiggy | NC150 / B75 | 1.91 |
| 78 | 124 | Binary Tree Maximum Path Sum | Trees (DFS/BFS) | Hard | Google, Amazon, Microsoft, Uber, Flipkart | NC150 / B75 | 1.90 |
| 79 | 704 | Binary Search | Binary search (incl. on answer) | Easy | Google, Amazon, Microsoft | NC150 | 1.90 |
| 80 | 981 | Time Based Key-Value Store | Design (data-structure) | Medium | Google, Amazon, Microsoft, Uber | NC150 | 1.90 |
| 81 | 219 | Contains Duplicate II | Sliding window | Easy | Google, Amazon, Microsoft | NC-all | 1.88 |
| 82 | 297 | Serialize and Deserialize Binary Tree | Trees (DFS/BFS) | Hard | Google, Amazon, Microsoft, Uber, Atlassian, Flipkart, PhonePe | NC150 / B75 | 1.85 |
| 83 | 621 | Task Scheduler | Heap / Top-K | Medium | Google, Amazon, Microsoft, Uber | NC150 | 1.83 |
| 84 | 45 | Jump Game II | Greedy | Medium | Google, Amazon, Microsoft, Uber, Flipkart, PhonePe | NC150 | 1.83 |
| 85 | 28 | Find the Index of the First Occurrence in a String | Hashing / arrays | Easy | Google, Amazon, Microsoft | NC-all | 1.83 |
| 86 | 1482 | Minimum Number of Days to Make m Bouquets ‡ | Binary search (incl. on answer) | Medium | Google, Amazon, Microsoft, Flipkart, PhonePe |  | 1.57 |
| 87 | 1438 | Longest Continuous Subarray With Absolute Diff Less Than or Equal to Limit ‡ | Stack / monotonic stack | Medium | Google, Amazon, Microsoft, Uber, PhonePe |  | 0.94 |
| 88 | 2948 | Make Lexicographically Smallest Array by Swapping Elements ‡ | Union-Find | Medium | Google, Amazon, Microsoft, Uber, Atlassian, PhonePe |  | 1.46 |
| 89 | 1429 | First Unique Number † ‡ | Design (data-structure) | Medium | Google, Amazon, Microsoft, Uber |  | 1.47 |
| 90 | 749 | Contain Virus ‡ | Graph BFS/DFS (grid & adjacency) | Hard | Google, Flipkart |  | 1.00 |
| 91 | 2858 | Minimum Edge Reversals So Every Node Is Reachable ‡ | Graph BFS/DFS (grid & adjacency) | Hard | Google, Amazon, Microsoft, Uber, PhonePe |  | 1.80 |
| 92 | 947 | Most Stones Removed with Same Row or Column ‡ | Union-Find | Medium | Google, Amazon, Microsoft, PhonePe |  | 0.88 |
| 93 | 305 | Number of Islands II † ‡ | Union-Find | Hard | Google, Amazon, Uber |  | 0.92 |
| 94 | 815 | Bus Routes ‡ | Graph BFS/DFS (grid & adjacency) | Hard | Google, Amazon, Microsoft, Uber, PhonePe |  | 1.77 |
| 95 | 96 | Unique Binary Search Trees ‡ | DP 1-D (Catalan) | Medium | Google, Amazon, Microsoft, Swiggy | NC-all | 0.96 |
| 96 | 1676 | Lowest Common Ancestor of a Binary Tree IV † ‡ | Trees (DFS/BFS) | Medium | Google, Amazon, Atlassian |  | 0.78 |
| 97 | 2034 | Stock Price Fluctuation ‡ | Design (data-structure) | Medium | Google, Amazon, Atlassian |  | 1.00 |
| 98 | 1335 | Minimum Difficulty of a Job Schedule ‡ | DP 1-D | Hard | Google, Amazon, Microsoft, Atlassian |  | 1.46 |
| 99 | 2444 | Count Subarrays With Fixed Bounds ‡ | Stack / monotonic stack | Hard | Google, Amazon, Microsoft, Uber, PhonePe |  | 1.10 |
| 100 | 236 | Lowest Common Ancestor of a Binary Tree ‡ | Trees (DFS/BFS) | Medium | Google, Amazon, Microsoft, Atlassian |  | 1.68 |

**+25 coverage set (solve after the 100).** These are NeetCode 150 / Blind 75 classics. Their company-tag scores fall below the cut-off, but they fill pattern gaps such as Trie, LIS/LCS, MST and intervals [E]:
102 Binary Tree Level Order Traversal · 199 Binary Tree Right Side View · 543 Diameter of Binary Tree · 226 Invert Binary Tree · 105 Construct Binary Tree from Preorder and Inorder · 230 Kth Smallest in BST · 19 Remove Nth Node From End · 141 Linked List Cycle · 143 Reorder List · 133 Clone Graph · 417 Pacific Atlantic Water Flow · 684 Redundant Connection · 743 Network Delay Time · 1584 Min Cost to Connect All Points · 787 Cheapest Flights Within K Stops · 127 Word Ladder · 300 Longest Increasing Subsequence · 1143 Longest Common Subsequence · 72 Edit Distance · 416 Partition Equal Subset Sum · 208 Implement Trie · 211 Design Add and Search Words · 57 Insert Interval · 435 Non-overlapping Intervals · 460 LFU Cache.

**Cross-reference sheets.**
- **Blind 75:** the minimum core.
- **NeetCode 150:** the recommended spine. 66 of the Top 100 are in NeetCode 150 (see the column).
- **Striver SDE Sheet (~190 problems) / A2Z (~450):** use for revision and depth [E: sizes from memory, not re-fetched].
- **GFG "Must Do Coding Questions company-wise":** useful for GFG-style rounds (Amazon/Microsoft OA). Not fetched this session.

---

## 3. Company-tagged lists

**Rule.** Use the 6-month list if it has at least 15 rows, otherwise the all-time list (labelled per company). Frequency is LeetCode's per-company score, normalised so that 100 = that company's most-reported problem, so it cannot be compared across companies.

**Caveats for reading these lists [E]:**
- **Google's** 6-month list is topped by universally popular low-ID problems (Two Sum, Add Two Numbers…). This reflects how often LeetCode users tag them, not Google's real onsite difficulty. Google onsites usually use unseen variants of graph, DP and binary-search problems.
- **Amazon's** #1, LC 3413 *Maximum Coins From K Consecutive Bags*, is very likely an online-assessment question, so it is excluded from the Top 100.
- **Atlassian's** and **Flipkart's** all-time lists contain blocks of problems tied at an identical score (83.1 and 87.7). Those are probably single reports, so treat them as weak signal.
- **Uber's** list is visibly different: graphs, union-find, topological sort and design-a-data-structure. Prepare Uber separately.

#### Google — window: 6-month list; rows in all-time list: 2289

| # | LC # | Problem | Diff | Freq (per-company, 0–100) | Pattern |
|---|---|---|---|---|---|
| 1 | 1 | Two Sum | Easy | 100.0 | Hashing / arrays |
| 2 | 2 | Add Two Numbers | Medium | 72.3 | Linked list |
| 3 | 3 | Longest Substring Without Repeating Characters | Medium | 71.6 | Sliding window |
| 4 | 20 | Valid Parentheses | Easy | 69.5 | Stack / monotonic stack |
| 5 | 15 | 3Sum | Medium | 69.0 | Two pointers |
| 6 | 128 | Longest Consecutive Sequence | Medium | 68.1 | Hashing / arrays |
| 7 | 121 | Best Time to Buy and Sell Stock | Easy | 67.9 | Sliding window |
| 8 | 9 | Palindrome Number | Easy | 66.6 | Matrix / math simulation |
| 9 | 49 | Group Anagrams | Medium | 65.5 | Hashing / arrays |
| 10 | 42 | Trapping Rain Water | Hard | 65.0 | Stack / monotonic stack |
| 11 | 14 | Longest Common Prefix | Easy | 63.9 | Hashing / arrays |
| 12 | 347 | Top K Frequent Elements | Medium | 63.8 | Hashing / arrays |
| 13 | 4 | Median of Two Sorted Arrays | Hard | 62.9 | Binary search (incl. on answer) |
| 14 | 560 | Subarray Sum Equals K | Medium | 62.5 | Prefix sum + hashmap |
| 15 | 70 | Climbing Stairs | Easy | 61.2 | DP 1-D |

Pattern mix in this company's scored list (6-month, top 150, n=150): Hashing / arrays 21, Binary search (incl. on answer) 17, Two pointers 14, Stack / monotonic stack 12, Sliding window 11

#### Amazon — window: 6-month list; rows in all-time list: 2020

| # | LC # | Problem | Diff | Freq (per-company, 0–100) | Pattern |
|---|---|---|---|---|---|
| 1 | 3413 | Maximum Coins From K Consecutive Bags | Medium | 100.0 | Sliding window |
| 2 | 1 | Two Sum | Easy | 95.1 | Hashing / arrays |
| 3 | 146 | LRU Cache | Medium | 89.4 | Design (data-structure) |
| 4 | 994 | Rotting Oranges | Medium | 85.7 | Graph BFS/DFS (grid & adjacency) |
| 5 | 49 | Group Anagrams | Medium | 84.4 | Hashing / arrays |
| 6 | 42 | Trapping Rain Water | Hard | 83.2 | Stack / monotonic stack |
| 7 | 56 | Merge Intervals | Medium | 82.7 | Intervals / sweep line |
| 8 | 200 | Number of Islands | Medium | 81.2 | Graph BFS/DFS (grid & adjacency) |
| 9 | 347 | Top K Frequent Elements | Medium | 80.5 | Hashing / arrays |
| 10 | 560 | Subarray Sum Equals K | Medium | 79.7 | Prefix sum + hashmap |
| 11 | 3 | Longest Substring Without Repeating Characters | Medium | 79.2 | Sliding window |
| 12 | 767 | Reorganize String | Medium | 78.9 | Heap / Top-K |
| 13 | 121 | Best Time to Buy and Sell Stock | Easy | 76.6 | Sliding window |
| 14 | 875 | Koko Eating Bananas | Medium | 75.9 | Binary search (incl. on answer) |
| 15 | 207 | Course Schedule | Medium | 75.8 | Graph: topological sort |

Pattern mix in this company's scored list (6-month, top 150, n=150): Hashing / arrays 21, Stack / monotonic stack 15, Two pointers 15, Binary search (incl. on answer) 13, Sliding window 12

#### Microsoft — window: 6-month list; rows in all-time list: 1345

| # | LC # | Problem | Diff | Freq (per-company, 0–100) | Pattern |
|---|---|---|---|---|---|
| 1 | 1 | Two Sum | Easy | 100.0 | Hashing / arrays |
| 2 | 560 | Subarray Sum Equals K | Medium | 90.4 | Prefix sum + hashmap |
| 3 | 20 | Valid Parentheses | Easy | 88.0 | Stack / monotonic stack |
| 4 | 200 | Number of Islands | Medium | 87.4 | Graph BFS/DFS (grid & adjacency) |
| 5 | 2 | Add Two Numbers | Medium | 87.3 | Linked list |
| 6 | 146 | LRU Cache | Medium | 86.0 | Design (data-structure) |
| 7 | 1335 | Minimum Difficulty of a Job Schedule | Hard | 85.0 | DP 1-D |
| 8 | 42 | Trapping Rain Water | Hard | 82.6 | Stack / monotonic stack |
| 9 | 3 | Longest Substring Without Repeating Characters | Medium | 82.5 | Sliding window |
| 10 | 56 | Merge Intervals | Medium | 81.5 | Intervals / sweep line |
| 11 | 4 | Median of Two Sorted Arrays | Hard | 81.0 | Binary search (incl. on answer) |
| 12 | 76 | Minimum Window Substring | Hard | 80.4 | Sliding window |
| 13 | 239 | Sliding Window Maximum | Hard | 79.2 | Sliding window |
| 14 | 121 | Best Time to Buy and Sell Stock | Easy | 78.6 | Sliding window |
| 15 | 829 | Consecutive Numbers Sum | Hard | 77.6 | Matrix / math simulation |

Pattern mix in this company's scored list (6-month, top 150, n=150): Hashing / arrays 26, Stack / monotonic stack 13, Two pointers 13, DP 1-D 12, Linked list 11

#### Uber — window: 6-month list; rows in all-time list: 326

| # | LC # | Problem | Diff | Freq (per-company, 0–100) | Pattern |
|---|---|---|---|---|---|
| 1 | 1429 | First Unique Number † | Medium | 100.0 | Design (data-structure) |
| 2 | 210 | Course Schedule II | Medium | 95.2 | Graph: topological sort |
| 3 | 305 | Number of Islands II † | Hard | 92.0 | Union-Find |
| 4 | 2812 | Find the Safest Path in a Grid | Medium | 89.0 | Binary search (incl. on answer) |
| 5 | 1101 | The Earliest Moment When Everyone Become Friends † | Medium | 85.8 | Union-Find |
| 6 | 269 | Alien Dictionary † | Hard | 85.4 | Graph: topological sort |
| 7 |  | Maximize Sum of Weights after Edge Removals | Hard | 82.4 | Trees (DFS/BFS) |
| 8 | 2858 | Minimum Edge Reversals So Every Node Is Reachable | Hard | 81.3 | Graph BFS/DFS (grid & adjacency) |
| 9 | 827 | Making A Large Island | Hard | 81.0 | Graph BFS/DFS (grid & adjacency) |
| 10 | 2571 | Minimum Operations to Reduce an Integer to 0 | Medium | 76.2 | DP 1-D |
| 11 | 79 | Word Search | Medium | 75.6 | Backtracking |
| 12 | 427 | Construct Quad Tree | Medium | 72.7 | Trees (DFS/BFS) |
| 13 | 729 | My Calendar I | Medium | 72.0 | Design (data-structure) |
| 14 | 295 | Find Median from Data Stream | Hard | 71.9 | Heap / Top-K |
| 15 | 871 | Minimum Number of Refueling Stops | Hard | 69.8 | Heap / Top-K |

Pattern mix in this company's scored list (6-month, n=20): Graph BFS/DFS (grid & adjacency) 4, Heap / Top-K 4, Design (data-structure) 2, Graph: topological sort 2, Union-Find 2

#### Atlassian — window: all-time list (6-month list has only 12 rows); rows in all-time list: 60

| # | LC # | Problem | Diff | Freq (per-company, 0–100) | Pattern |
|---|---|---|---|---|---|
| 1 | 2034 | Stock Price Fluctuation | Medium | 100.0 | Design (data-structure) |
| 2 | 432 | All O`one Data Structure | Hard | 99.5 | Design (data-structure) |
| 3 | 1366 | Rank Teams by Votes | Medium | 93.7 | Hashing / arrays |
| 4 | 56 | Merge Intervals | Medium | 93.3 | Intervals / sweep line |
| 5 | 2933 | High-Access Employees | Medium | 86.4 | Hashing / arrays |
| 6 | 2959 | Number of Possible Sets of Closing Branches | Hard | 84.0 | Shortest path / advanced graph |
| 7 | 2948 | Make Lexicographically Smallest Array by Swapping Elements | Medium | 83.1 | Union-Find |
| 8 | 2976 | Minimum Cost to Convert String I | Medium | 83.1 | Shortest path / advanced graph |
| 9 | 2977 | Minimum Cost to Convert String II | Hard | 83.1 | Shortest path / advanced graph |
| 10 | 3026 | Maximum Good Subarray Sum | Medium | 83.1 | Prefix sum + hashmap |
| 11 | 1307 | Verbal Arithmetic Puzzle | Hard | 83.1 | Backtracking |
| 12 | 2598 | Smallest Missing Non-negative Integer After Operations | Medium | 83.1 | Greedy |
| 13 | 2577 | Minimum Time to Visit a Cell In a Grid | Hard | 83.1 | Shortest path / advanced graph |
| 14 | 353 | Design Snake Game † | Medium | 80.8 | Design (data-structure) |
| 15 | 236 | Lowest Common Ancestor of a Binary Tree | Medium | 79.9 | Trees (DFS/BFS) |

Pattern mix in this company's scored list (all-time, n=60): Hashing / arrays 11, Design (data-structure) 8, Trees (DFS/BFS) 6, Shortest path / advanced graph 4, Binary search (incl. on answer) 4

#### Flipkart — window: all-time list (6-month list has only 10 rows); rows in all-time list: 86

| # | LC # | Problem | Diff | Freq (per-company, 0–100) | Pattern |
|---|---|---|---|---|---|
| 1 | 749 | Contain Virus | Hard | 100.0 | Graph BFS/DFS (grid & adjacency) |
| 2 | 1423 | Maximum Points You Can Obtain from Cards | Medium | 96.1 | Sliding window |
| 3 | 2952 | Minimum Number of Coins to be Added | Medium | 89.8 | Greedy |
| 4 | 1912 | Design Movie Rental System | Hard | 88.6 | Design (data-structure) |
| 5 | 2019 | The Score of Students Solving Math Expression | Hard | 87.7 | DP 2-D / strings |
| 6 | 2093 | Minimum Cost to Reach City With Discounts † | Medium | 87.7 | Shortest path / advanced graph |
| 7 | 967 | Numbers With Same Consecutive Differences | Medium | 87.7 | Backtracking |
| 8 | 982 | Triples with Bitwise AND Equal To Zero | Hard | 87.7 | Bit manipulation |
| 9 | 1760 | Minimum Limit of Balls in a Bag | Medium | 87.7 | Binary search (incl. on answer) |
| 10 | 3663 | Find The Least Frequent Digit | Easy | 87.7 | Matrix / math simulation |
| 11 |  | Sum of Decoded Numbers | Medium | 87.7 | Matrix / math simulation |
| 12 | 3576 | Transform Array to All Equal Elements | Medium | 70.5 | Greedy |
| 13 | 994 | Rotting Oranges | Medium | 65.6 | Graph BFS/DFS (grid & adjacency) |
| 14 | 787 | Cheapest Flights Within K Stops | Medium | 60.8 | Shortest path / advanced graph |
| 15 | 496 | Next Greater Element I | Easy | 58.6 | Stack / monotonic stack |

Pattern mix in this company's scored list (all-time, n=86): Stack / monotonic stack 11, Binary search (incl. on answer) 9, Graph BFS/DFS (grid & adjacency) 8, Trees (DFS/BFS) 7, Greedy 5

#### PhonePe — window: all-time list (6-month list has only 10 rows); rows in all-time list: 81

| # | LC # | Problem | Diff | Freq (per-company, 0–100) | Pattern |
|---|---|---|---|---|---|
| 1 | 2517 | Maximum Tastiness of Candy Basket | Medium | 100.0 | Binary search (incl. on answer) |
| 2 | 2543 | Check if Point Is Reachable | Hard | 100.0 | Matrix / math simulation |
| 3 | 2043 | Simple Bank System | Medium | 100.0 | Design (data-structure) |
| 4 | 1202 | Smallest String With Swaps | Medium | 100.0 | Union-Find |
| 5 | 1482 | Minimum Number of Days to Make m Bouquets | Medium | 88.9 | Binary search (incl. on answer) |
| 6 | 947 | Most Stones Removed with Same Row or Column | Medium | 87.6 | Union-Find |
| 7 | 3435 | Frequencies of Shortest Supersequences | Hard | 70.3 | Graph: topological sort |
| 8 | 3418 | Maximum Amount of Money Robot Can Earn | Medium | 69.7 | DP 2-D / strings |
| 9 | 1235 | Maximum Profit in Job Scheduling | Hard | 69.4 | Binary search (incl. on answer) |
| 10 | 3405 | Count the Number of Arrays with K Matching Adjacent Elements | Hard | 69.2 | Matrix / math simulation |
| 11 | 1438 | Longest Continuous Subarray With Absolute Diff Less Than or Equal to Limit | Medium | 65.2 | Stack / monotonic stack |
| 12 | 2101 | Detonate the Maximum Bombs | Medium | 65.0 | Graph BFS/DFS (grid & adjacency) |
| 13 | 399 | Evaluate Division | Medium | 64.4 | Union-Find |
| 14 | 2444 | Count Subarrays With Fixed Bounds | Hard | 64.4 | Stack / monotonic stack |
| 15 | 1928 | Minimum Cost to Reach Destination in Time | Hard | 63.5 | Shortest path / advanced graph |

Pattern mix in this company's scored list (all-time, n=81): Stack / monotonic stack 10, Graph BFS/DFS (grid & adjacency) 9, DP 1-D 8, Union-Find 7, Binary search (incl. on answer) 6

**Companies with too few rows to rank reliably.** These are their all-time lists, first 10 shown:

**Swiggy** (all-time n=28): 2943 Maximize Area of Square Hole in Grid; 1413 Minimum Value to Get Positive Step by Step Sum; 115 Distinct Subsequences; 96 Unique Binary Search Trees; 1711 Count Good Meals; 121 Best Time to Buy and Sell Stock; 875 Koko Eating Bananas; 72 Edit Distance; 3 Longest Substring Without Repeating Characters; 735 Asteroid Collision

**Razorpay** (all-time n=11):  Minimum Total Cost to Make Arrays Unequal; 2054 Two Best Non-Overlapping Events; 2070 Most Beautiful Item for Each Query; 1574 Shortest Subarray to be Removed to Make Array Sorted; 146 LRU Cache; 483 Smallest Good Base; 394 Decode String; 387 First Unique Character in a String; 56 Merge Intervals; 62 Unique Paths

**Zomato** (all-time n=33): 2931 Maximum Spending After Buying Items;  Split the Array to Make Coprime Products;  Bitwise OR of All Subsequence Sums; 2608 Shortest Cycle in a Graph; 2147 Number of Ways to Divide a Long Corridor; 924 Minimize Malware Spread; 626 Exchange Seats; 1048 Longest String Chain; 218 The Skyline Problem; 1345 Jump Game IV

**Meesho** (all-time n=34):  Number of Strings Which Can Be Rearranged to Contain Substring; 2959 Number of Possible Sets of Closing Branches;  Count Complete Substrings;  Design Exam Scores Tracker; 3715 Sum of Perfect Square Ancestors;  Number of Unique XOR Triplets II;  Number of Unique XOR Triplets I; 197 Rising Temperature; 122 Best Time to Buy and Sell Stock II; 754 Reach a Number

CRED (2 rows) and Zepto (4 rows) have too little data. Prepare them with the general Top 100 plus machine coding.

---

## 4. LLD / machine-coding pool

**Format reality.**
- **Flipkart:** about 90 min of coding plus a 30-min review. One 2024 GFG report puts the whole round at 2.5 h: 30 min explanation, 1.5 h coding, 30 min walkthrough (systemdesignsim summary of GFG/Medium reports).
- **Swiggy:** 120 min (2022 report). **PhonePe:** 90 min. **Razorpay:** 90 min, in your own editor. **Meesho:** 60 min. **Uber:** 60–90 min, code must be demoable; one report used CodeSignal (DesignGurus compilation; search snippets).
- **Amazon and Microsoft SDE-2:** an LLD round with class diagrams plus code for core methods. Microsoft often blends LLD into an "HLD" round (search snippets of 2025–26 LeetCode reports).

| Problem | Companies (source, year) | Key concepts to show | Diff (SDE level) |
|---|---|---|---|
| Parking lot | Razorpay (GFG, SUV/hatchback, ~mid-2025 per snippet "515 days old"); Microsoft SDE-2 (LeetCode, 2026, snippet); Uber (Glassdoor, May 2025, snippet); Swiggy, Amazon (DesignGurus/prep lists) | Entities (Lot, Floor, Slot, Vehicle, Ticket); Strategy (slot allocation, pricing); Factory; Singleton; thread-safe slot assignment | Easy–Med (SDE-1/2) |
| Splitwise / expense sharing | Swiggy (2-h MC, SDE-2, 2022); Flipkart (practice lists); workat.tech (SDE I/II) | Split strategies (equal/exact/percent) via Strategy; balance ledger; simplify debts (greedy over heaps); input-command parser | Med (SDE-1/2) |
| Snake & Ladder | Microsoft L61 (Nov 2025, snippet); Flipkart, Swiggy (prep lists); workat.tech (SDE I) | Configurable board; Dice interface; multi-player queue; snake/ladder edge cases; game loop | Easy (SDE-1) |
| LRU / LFU / multi-level cache with pluggable eviction | PhonePe (GFG, Jul 2025: multilevel KV cache + LFU); Microsoft SDE-2 (Dec 2025 pluggable eviction; 2025 distributed LRU; snippets); LC 146 tagged by 8 of 9 target cos; LC 460 by Google/Amazon/Microsoft/Uber | Doubly-linked list + hashmap; Strategy for eviction; generics; O(1) operations; thread safety (lock) | Med (SDE-1/2) |
| In-memory KV store / in-memory SQL DB with indexes | Razorpay (most-reported Razorpay MC; snippet); workat.tech (SDE II/III) | Table/column/index model; CRUD + filters; secondary indexes; constraints; extensibility when a mid-round requirement is added | Med–Hard (SDE-2) |
| Food ordering / delivery | Flipkart MC (GFG 2021: restaurant, area, rating averages); Swiggy LLD (top-K restaurant discovery, 2026) | Restaurant selection Strategy; order state machine; rating aggregation; filter/sort chains | Med (SDE-1/2) |
| Movie / event booking (BookMyShow) | Amazon SDE-2 (LLD booking, LPs+HLD event booking; snippets); Salesforce (one report); Flipkart (LLD→HLD 2021) | Show/Screen/Seat model; seat locking with TTL; concurrency (optimistic lock); payment timeout | Med (SDE-2) |
| Cab booking / ride sharing / carpool | Swiggy SDE-2 (LeetCode 2025, via systemdesignsim); Flipkart (practice list); Meesho carpooling (60 min) | Rider/Driver/Trip; matching Strategy (nearest); ride state machine; fare calculator | Med (SDE-1/2) |
| Digital wallet / bank system | Flipkart (Medium 2024: 90 min + 30 min review); LC 2043 Simple Bank System tagged by PhonePe | Account, Transaction, idempotent transfer; validation; transaction history; concurrency on balance | Med (SDE-1/2) |
| Investing / stock-trading app | Flipkart MC (Medium 2025) | User, Stock, Portfolio; buy/sell; admin price updates; observer for price change | Med |
| Meeting / conference-room booking | Flipkart (candidate report); Uber (meeting scheduler, snippet); LC 253 / 729 | Interval overlap; room allocation Strategy; calendar API | Med |
| Train-platform management | Uber SE-2 (2025, snippet) | Assignment by time; interval queries; sorted structures | Med |
| File system (mkdir / ls / cd / pwd) | Uber (DesignGurus; LeetCode 2025 snippet); LC 588 / 1166 | Trie/tree of nodes; path parsing; Composite pattern | Med |
| Job / task scheduler | Uber (DesignGurus compilation) | Priority queue; worker pool; threading; cron-like recurrence | Med–Hard |
| Rate limiter (LLD) | Atlassian (prep sites, via DesignGurus); LC 359 Logger Rate Limiter † (Atlassian tag) | Token bucket vs sliding-window log vs fixed window; per-key state; thread safety | Med |
| Logger / log aggregation | Atlassian (LC 359 †); Microsoft HLD "logging system" (snippet) | Levels; sinks via Strategy/Chain of Responsibility; async buffering | Easy–Med |
| Snake game | Atlassian (LC 353 †, prep sites) | Deque body; collision; food spawn | Easy–Med |
| Rating / voting / leaderboard | Atlassian LC 1366 Rank Teams by Votes, LC 2034 Stock Price Fluctuation; LC 1244 Design a Leaderboard [E] | Aggregation; ordered structures / heaps with lazy deletion | Med |
| Tic-tac-toe | Amazon SDE-2 Hyderabad (2025, class diagram + win-check; snippet); workat.tech (SDE I); LC 348 † | O(1) win check with row/col/diag counters; Player and Board abstractions | Easy |
| Vending machine | Microsoft SDE-2 (2026, State/Strategy, SOLID; snippet) | State pattern; inventory; coin/change handling | Easy–Med |
| Elevator | Microsoft (prep-site examples) [E: frequency] | Scheduling (SCAN/LOOK); State; request queues | Med |
| Library management | workat.tech (SDE II) | Book/Copy/Member; borrow/return rules; fines | Easy–Med |
| Chess validator / 2048 | workat.tech (SDE I/II) | Piece polymorphism; move validation; board representation | Med |
| Trello / task board | Flipkart (prep list); workat.tech (SDE II) | Board/List/Card; user assignment; ordering | Med |
| To-do list | PhonePe (90 min; one report) | CRUD, filters, history/undo | Easy |
| Coffee machine | Flipkart (practice list) | Concurrency of outlets; ingredient inventory; thread pool | Med |
| Distributed queue / pub-sub (Kafka-like) | workat.tech (SDE II/III) | Topics, partitions, consumer groups, offsets; producer/consumer threads | Hard (SDE-2/3) |
| Delivery-partner assignment | Amazon SDE-2 (snippet) | Matching Strategy; state; extensibility | Med |
| **Agentic chatbot (LLD)** | Amazon SDE-2 (snippet) | Tool interface; planner/executor; memory; retries; guardrails. Relevant to AI-engineer positioning | Med–Hard |
| Music-streaming CRUD with top-10 trending (take-home) | Swiggy SDE-3 (GFG): judged on DB design, correctness and unit-test coverage | Schema; APIs; counting/top-K; unit tests | Med |

**Suggested drill order (12 problems cover most of the pool) [E]:** parking lot → Splitwise → snake & ladder → LRU/LFU cache with pluggable eviction → in-memory KV/SQL DB → food ordering → BookMyShow → cab booking → digital wallet → rate limiter → file system → task scheduler (with threads).

---

## 5. Machine-coding rubric

**What evaluators check.** Sources: candidate reports, the workat.tech feedback doc, and systemdesignsim's Flipkart summary.
1. **Working, demoable code.** It meets every basic requirement and runs through a driver/main. Flipkart-style evaluators run your code against their own test inputs. One candidate stated that interviewers prioritise correct running code over neat code with SOLID/patterns.
2. **Functional correctness and edge cases.**
3. **Entity modelling.** Right classes, relationships and normalised data.
4. **Modularity and extensibility.** Can a new requirement (new split type, new eviction policy, new vehicle type) be added without editing existing classes? Razorpay interviewers reportedly add a requirement mid-session (search snippet).
5. **Separation of concerns and abstractions.** Interfaces, service/repository layers, no god-class.
6. **Readability.** Naming, small methods. The review round checks patterns, naming and modularity.
7. **Follow-up probes** (third-party description, treat with caution): thread safety, concurrency, and live-coding 1–5 surprise extensions. Uber reports specifically mention concurrency and multithreading.

**Self-scoring rubric for mock rounds [E]**

| Weight | Criterion | "Hire" bar |
|---|---|---|
| 30% | Runs end-to-end and covers all mandatory features | Demo works first try; optional features attempted |
| 20% | Extensibility | A new strategy/type is added in under 10 lines and touches no existing class |
| 15% | Entity modelling and abstractions | Interfaces/ABCs for variability points; enums for states |
| 10% | Edge cases and validation | Invalid inputs handled, custom exceptions |
| 10% | Concurrency awareness | Locks around shared state; can explain race conditions |
| 10% | Readability and structure | Package layout (models/services/strategies/main) |
| 5% | Tests | A few unit tests or a scripted driver with asserts |

**Python vs Java acceptance**
- **Verified:** Atlassian officially lets you choose your language for its coding and code-design interviews (atlassian.com engineering interview guide).
- **Not verified for Flipkart, Swiggy, PhonePe, Razorpay or Uber machine coding.** No source found stating either "Python allowed" or "Java required". See Gaps.
- **[E]** These rounds are usually "any mainstream language" on HackerRank/CodeSignal/own IDE. The risk with Python is perception: evaluators look for interfaces, typing and concurrency. Mitigate with:
  - `abc.ABC` / `typing.Protocol` for interfaces;
  - `@dataclass` and `Enum` for entities and states;
  - full type hints;
  - `threading.Lock` around shared state;
  - a `models/ services/ strategies/ main.py` layout.

  **Ask the recruiter which languages are allowed at the scheduling stage.**

---

## 6. HLD prompt bank

**Answer framework (45–60 min).** Atlassian's official guide says it evaluates how you explore the problem, the questions you ask, and how you reason about reliability and cost. Its follow-ups "ladder" in difficulty.
1. **Clarify functional requirements (3–5 min).** Then non-functional ones: scale, latency, availability vs consistency, durability.
2. **Back-of-envelope estimates (3 min):** QPS, storage, bandwidth.
3. **API design (5 min):** REST/gRPC, idempotency keys, pagination.
4. **Data model and storage choice (5–8 min):** SQL vs NoSQL, partition key, indexes.
5. **High-level diagram (10 min):** clients → LB/API gateway → services → cache → DB → queue → workers.
6. **Deep dives (15 min):** the 1–2 hardest parts (e.g. seat locking, fan-out, geo-matching, exactly-once payments).
7. **Bottlenecks and trade-offs (5 min):** hot keys, failure modes, retries/backoff, monitoring, cost.

| Prompt | Companies (source, year) | Key components to cover |
|---|---|---|
| URL shortener | Swiggy SDE-2 (LeetCode 2021); Microsoft SDE-II Bengaluru (snippet) | Base62/ID generator (Snowflake/ranges), KV store, cache, 301 vs 302, analytics pipeline |
| Notification service (push/SMS/email, promos) | Amazon SDE-2 Bengaluru (snippet); Swiggy SDE-3 (2025) | Queue/topic per channel, templating, user preferences, rate limiting, retries + DLQ, dedup |
| Rate limiter (distributed) | Generic top-5 prompt [E]; Atlassian LLD variant | Token bucket in Redis (Lua), sliding window, per-user/IP keys, gateway placement |
| Food delivery (Zomato/Swiggy) | Amazon SDE-2 (snippet); Swiggy (prep sites) | Restaurant search (geo-index), cart/order service, order state machine, rider dispatch, payments, ETA |
| Live order tracking | Swiggy SDE-2 (2025) | Rider location ingestion, WebSockets vs polling, pub/sub, geo store |
| Order splitting (pharmacy + grocery → child orders) | Swiggy SDE-2 (Medium 2026) | Parent/child order model, saga/orchestration, partial failures, refunds |
| Top-K / proximity restaurant discovery | Swiggy SDE-2 (2026) | Geohash/quad-tree, precomputed rankings, filters, caching |
| Movie / event booking (BookMyShow) | Amazon SDE-2 (snippet); Flipkart (GFG 2021) | Seat inventory, temporary holds with TTL, distributed lock / optimistic concurrency, payment, idempotency |
| Flash sale | Flipkart SDE-2 (interviewexperiences.in) | Inventory reservation, queueing/virtual waiting room, Redis atomic decrement, oversell prevention |
| Buy Now Pay Later | Flipkart SDE-2 (interviewexperiences.in) | Credit limit ledger, repayment schedules, double-entry accounting, idempotency |
| Spotify / Jukebox | Flipkart SDE-2 (Medium 2024/2025) | Catalog search (artists/songs/albums), streaming CDN, playlists, indexing |
| Flight aggregator | PhonePe (GFG, Jul 2025) | Fan-out to supplier APIs, timeouts, caching fares, result merge/rank |
| Book search | Swiggy SDE-2 full stack (2025) | Inverted index (Elasticsearch), ranking, autocomplete |
| Logging system and password manager | Microsoft SDE-II (snippet) | Log ingestion pipeline (Kafka → storage → query); secrets encryption, KMS |
| Distributed LRU cache | Microsoft SDE-2 (2025, snippet) | Consistent hashing, replication, eviction, cache invalidation |
| Quick-commerce dark-store inventory (Zepto/Blinkit-style) | Instacart onsite question (PracHub) as analogue; no verified Zepto/Blinkit report | RDBMS source of truth, reservations, retries, reconciliation, per-store stock, 10-min SLA dispatch |
| Ride hailing (Uber) | Generic [E]; "Uber payment module" listed in one prep list | Geo-index of drivers, matching, trip state machine, surge, payments |
| Payments / payment gateway / UPI-style | [E]: likely at Razorpay/PhonePe/Flipkart fintech; no specific report fetched | Idempotency keys, ledger (double-entry), state machine, reconciliation, webhooks with retries |
| Chat (WhatsApp) / news feed | Generic classics [E] | WebSockets, message store, delivery receipts; fan-out on write vs read, ranking |
| Amazon warehouse system | Amazon (prep list) | Inventory, slotting, order picking, events |

**AI-system design prompts (for AI startups / AI-engineer roles)**

| Prompt | Where seen | Key components |
|---|---|---|
| Design a RAG platform / enterprise doc Q&A | Educative FDE course "the RAG system"; DataCamp/KDnuggets AI-SD guides (2025–26) | Ingestion → chunking → embeddings → vector + BM25 hybrid retrieval → re-ranker → prompt assembly with citations; ACL-aware retrieval; eval (faithfulness, relevance); caching; cost |
| Design an LLM gateway | GenAI system-design notes (spawn08 GitHub; datatalks.club) | Multi-provider routing, fallback, semantic caching, rate limiting, per-tenant cost tracking, PII redaction, observability/tracing |
| Design ChatGPT / customer-support AI / AI code reviewer / Copilot | AI-SD guides (2025–26) | Streaming, conversation memory, tool calling, guardrails, human fallback, eval and feedback loop |
| Agentic chatbot (LLD) | Amazon SDE-2 (snippet) | Tool registry, planner, retries, state, safety limits |

---

## 7. CS fundamentals and SQL

**Who asks.**
- **Oracle:** one candidate reported only CS fundamentals in all 3 rounds.
- **Microsoft, Adobe, Goldman Sachs, Walmart, Paytm:** occasional OS/DBMS/OOP questions [E: no source found for Adobe or Goldman].
- **Amazon, Microsoft, Flipkart, Paytm:** GFG's "most asked CS subjects" page targets these (updated 12 Jul 2025).
- **Startups and AI startups:** rarely ask pure theory. They probe DB indexing, transactions and HTTP in design discussions instead.
- **Networks:** GFG notes they are "not asked that much" in SDE interviews.

**Top 20 CS-fundamentals questions** (topics from GFG and prep guides; selection [E])
1. Process vs thread; what is shared, and the cost of a context switch.
2. Deadlock: the four Coffman conditions, prevention vs avoidance (Banker's), detection.
3. Mutex vs semaphore vs monitor; producer–consumer problem; race conditions.
4. Virtual memory, paging vs segmentation, page faults, thrashing.
5. Page replacement: LRU, FIFO, Optimal (and how to implement LRU, linking to LC 146).
6. CPU scheduling: FCFS, SJF, Round Robin, priority; starvation and aging.
7. **Python-specific:** the GIL; threading vs multiprocessing vs asyncio, and when to use each [E: high relevance for a Python candidate].
8. ACID properties, with an example of each.
9. Isolation levels (read uncommitted → serializable) and the anomalies each allows (dirty read, non-repeatable read, phantom).
10. Indexing: B+ tree vs hash index, clustered vs non-clustered, composite index and left-prefix rule, when an index hurts.
11. Normalisation (1NF–3NF/BCNF) and when to denormalise.
12. SQL vs NoSQL; CAP theorem; eventual consistency.
13. Joins (inner/left/right/full/self) and how a join is executed (nested loop / hash / merge) [E].
14. Transactions and locking: optimistic vs pessimistic, deadlocks in DBs.
15. OSI vs TCP/IP model; TCP vs UDP; 3-way handshake.
16. What happens when you type a URL (DNS → TCP → TLS → HTTP → render).
17. HTTP vs HTTPS (TLS handshake), HTTP/1.1 vs 2 vs 3, REST status codes, idempotent methods.
18. Load balancing (L4 vs L7, algorithms), caching layers, CDN.
19. The four OOP pillars; abstract class vs interface; composition over inheritance.
20. SOLID principles, plus 5 design patterns with use-cases: Singleton, Factory, Strategy, Observer, State.

**SQL: most-asked queries** (blogs consistently name "second highest salary" India's #1 SQL question; LeetCode numbers verified against the doocs index)

| # | Problem | LC # | Concept |
|---|---|---|---|
| 1 | Second Highest Salary | 176 | Subquery with MAX / `DENSE_RANK`, handling NULL when no 2nd row |
| 2 | Nth Highest Salary | 177 | `DENSE_RANK`, `LIMIT/OFFSET` |
| 3 | Department Highest Salary | 184 | JOIN + GROUP BY or window function |
| 4 | Department Top Three Salaries | 185 | `DENSE_RANK() OVER (PARTITION BY …)` in a CTE |
| 5 | Rank Scores | 178 | RANK vs DENSE_RANK vs ROW_NUMBER |
| 6 | Employees Earning More Than Their Managers | 181 | Self-join |
| 7 | Duplicate Emails | 182 | GROUP BY … HAVING COUNT > 1 |
| 8 | Delete Duplicate Emails | 196 | DELETE with self-join / ROW_NUMBER |
| 9 | Customers Who Never Order | 183 | LEFT JOIN … IS NULL / NOT EXISTS |
| 10 | Consecutive Numbers | 180 | LAG/LEAD or self-join |
| 11 | Rising Temperature | 197 | Date arithmetic, self-join / LAG |
| 12 | Managers with at Least 5 Direct Reports | 570 | GROUP BY + HAVING + join |
| 13 | Exchange Seats | 626 | CASE + MOD (Zomato tag in liquidslr) |
| 14 | Game Play Analysis IV | 550 | Retention: MIN date, self-join, ratio |
| 15 | Trips and Users | 262 | Multi-join + conditional aggregation |
| 16 | Restaurant Growth | 1321 | Moving average with window frame `ROWS BETWEEN 6 PRECEDING` |
| 17 | Monthly Transactions I | 1193 | Conditional aggregation by month |
| 18 | Confirmation Rate | 1934 | LEFT JOIN + AVG(CASE …) |

**Also know:**
- running totals with `SUM() OVER (ORDER BY …)`;
- finding and deleting duplicates;
- `WHERE` vs `HAVING`;
- `UNION` vs `UNION ALL`;
- why window functions can't be filtered in `WHERE`;
- `EXPLAIN` and index use.

---

## 8. Behavioural

### 8a. Amazon Leadership Principles: 15 most-reported questions
Source: dglearning Substack, 6 May 2026. Synthesised from 2024–26 Glassdoor, Blind, levels.fyi and r/csMajors reports, not internal data. Tier 1 = reported in 70%+ of loops.

| Rank | Question | LPs | Tier |
|---|---|---|---|
| 1 | A decision you made with limited information | Bias for Action, Are Right A Lot | 1 |
| 2 | A time you pushed back on your manager | Have Backbone; Disagree & Commit | 1 |
| 3 | Handling a conflict within your team | Earn Trust, Have Backbone | 1 |
| 4 | Taking on significant work outside your role | Ownership, Bias for Action | 1 |
| 5 | A failure and what you learned | Are Right A Lot, Earn Trust | 1 |
| 6 | A missed deadline | Deliver Results, Are Right A Lot | 2 |
| 7 | The most innovative thing you've built | Invent and Simplify, Think Big | 2 |
| 8 | Influencing without authority | Earn Trust, Have Backbone | 2 |
| 9 | Exceeding customer expectations | Customer Obsession | 2 |
| 10 | Simplifying a complex process | Invent and Simplify | 2 |
| 11 | Giving difficult feedback | Earn Trust, Have Backbone | 3 |
| 12 | Using data to drive a decision | Dive Deep, Are Right A Lot | 3 |
| 13 | Learning something entirely new on the job | Learn and Be Curious | 3 |
| 14 | A speed-vs-quality trade-off | Bias for Action, Insist on Highest Standards | 3 |
| 15 | Handling a high-pressure situation | Bias for Action, Deliver Results | 3 |

Amazon SDE-2 India reports say LPs are probed in **every** round, including after coding and design (search snippets). Customer Obsession and Ownership are the most-emphasised LPs across guides.

### 8b. Google: Googleyness & Leadership (45 min)
Prepfully guide (updated 16 Aug 2026) lists 5 attributes: intellectual humility, conscientious commitment, navigating ambiguity, playfulness/energy, and being "interesting". Typical questions:
1. A time you realised you were wrong, and what you did.
2. A goal you failed to achieve (from a search snippet of a prep guide, not Prepfully).
3. Working with incomplete information or ambiguity.
4. A situation with no clear path forward.
5. A project you meticulously planned and executed.
6. A calculated risk that paid off.
7. Collaborating with a diverse team toward a common goal.
8. Making the team environment inclusive.
9. Handling a team conflict / a disagreement with a teammate [E].
10. Emergent leadership without a title [E].

Expect hypothetical "what would you do if…" follow-ups.

### 8c. Atlassian: values interview
Values per atlassian.com/company/values (confirmed via search, page not fully fetched):
- **Open company, no bullshit**
- **Build with heart and balance**
- **Don't #@!% the customer**
- **Play, as a team**
- **Be the change you seek**

The round is usually run by an interviewer from outside the team, sometimes from Sales, HR or Support. India candidates report it as harder than the technical rounds, and that failing it is an automatic no-hire (search snippets).

Likely questions [E, modelled on Atlassian's guide and reports]:
1. A time your team missed the mark: how you reacted and what you fixed.
2. Which value resonates most with you, and why?
3. A time you shared bad news or information openly.
4. A time you put the customer first at a cost to yourself or the team.
5. A time you changed a process or tool nobody asked you to.
6. How you balanced quality, deadlines and well-being.

### 8d. One story bank for all three [E]
Prepare 8–10 STAR stories from your ~2 YOE, each with metrics:
1. Shipped under ambiguity.
2. Disagreement with a senior or manager.
3. Failure / bug in production.
4. Ownership beyond scope.
5. Customer-impact win.
6. Simplification / automation.
7. Learned a new stack fast (e.g. LLM/RAG).
8. Data-driven decision.
9. Conflict in a team.
10. Delivered under a tight deadline.

Tag each story with the Amazon LPs, Google attributes and Atlassian values it covers.

---

## 9. Six-month allocation implied by this bank [E] (extra, not requested; a suggestion only)
*(**Superseded** by the week-by-week schedule in `reports/Interview-first 6-month lock-in plan (Jan-Jun 2027).md` §6. Kept for reference.)*

| Month | DSA | LLD / MC | HLD | CS / SQL / behavioural |
|---|---|---|---|---|
| Jan | Top 100 rows 1–40 (patterns 1–6) | Parking lot, Splitwise, Snake & Ladder in Python | — | SQL 1–9 |
| Feb | Rows 41–85 | LRU/LFU pluggable cache, KV store, food ordering | Framework + URL shortener, rate limiter | OS/DBMS Q1–14 |
| Mar | Rows 86–100 + 25 coverage set | BookMyShow, cab booking, wallet (timed 90 min) | Notification, food delivery, BookMyShow | Story bank v1 |
| Apr | Company lists for live targets; timed mocks | Timed mocks with an extension twist; threading | Flash sale, payments, chat/feed | Amazon LP drill |
| May | Re-solve misses; Google/Uber graph depth | 2 mocks/week | RAG platform, LLM gateway | Googleyness / Atlassian values |
| Jun | Maintenance, 3–4 problems/day | Mock reviews | Mock HLD | Final polish |

---

## 10. Sources (accessed 21 Dec 2026 unless noted)

**Primary data (fetched / downloaded)**
- liquidslr/leetcode-company-wise-problems: company CSVs (30 days / 3 months / 6 months / >6 months / all) with LeetCode frequency and topics. GitHub API `pushed_at` **2026-12-21T01:37Z**, ~37.3k stars. https://github.com/liquidslr/leetcode-company-wise-problems
- snehasishroy/leetcode-companywise-interview-questions: CSVs with LeetCode IDs, used only for slug→number mapping. `pushed_at` **2026-08-21**. https://github.com/snehasishroy/leetcode-companywise-interview-questions
- krishnadey30/LeetCode-Questions-CompanyWise: checked; last pushed **2024-06-23**, so stale and not used for ranking. https://github.com/krishnadey30/LeetCode-Questions-CompanyWise
- NeetCode problem metadata (NeetCode 150 / Blind 75 membership, patterns, premium flag): https://github.com/neetcode-gh/leetcode/blob/main/.problemSiteData.json
- doocs/leetcode SQL index (SQL problem numbers): https://github.com/doocs/leetcode/blob/main/solution/DATABASE_README_EN.md
- workat.tech machine-coding practice list (10 problems with SDE levels): https://workat.tech/machine-coding/practice/
- DesignGurus, "The round at different companies" (LLD round per company; mostly candidate-report based): https://www.designgurus.io/course-play/grokking-the-low-level-design-interview/doc/the-round-at-different-companies
- systemdesignsim.com, Swiggy and Flipkart SDE-2 pages (compilations of 2021–2026 GFG/Medium/LeetCode reports): https://systemdesignsim.com/interview/swiggy-system-design-interview · https://systemdesignsim.com/interview/flipkart-system-design-interview
- Atlassian engineering interview guide (language choice, system design rubric, values round): https://www.atlassian.com/company/careers/resources/interviewing/engineering
- dglearning Substack, "15 Amazon Behavioral Questions Ranked" (6 May 2026): https://dglearning.substack.com/p/15-amazon-behavioral-questions-ranked
- Prepfully Googleyness guide (updated 16 Aug 2026): https://prepfully.com/interview-guides/googles-googleyness-interview.md
- GFG, Most asked CS subjects in Amazon/Microsoft/Flipkart (updated 12 Jul 2025): https://www.geeksforgeeks.org/most-asked-computer-science-subjects-interview-questions-in-amazon-microsoft-flipkart/

**Search-snippet only (pages not fetched; many LeetCode/Glassdoor pages return 403)**
- workat.tech feedback doc and Flipkart MC criteria: https://workattech.github.io/machine-coding-feedback · https://github.com/workattech/flipkart-machine-coding-round · https://leetcode.com/discuss/post/6874431/
- Flipkart SDE-2 reports, Apr 2025 and Jan 2026: https://leetcode.com/discuss/post/6683793/ · https://leetcode.com/discuss/post/8455829/ (403 on fetch)
- GFG Razorpay PDE (parking system), PhonePe SDE 2–5 yrs (multilevel cache + LFU; flight aggregator; Jul 2025), Swiggy SDE-3: https://www.geeksforgeeks.org/interview-experiences/razorpay-product-development-engineer-interview/ · https://www.geeksforgeeks.org/interview-experiences/phonepe-interview-experience-for-sde-2-5-years-experienced/ · https://www.geeksforgeeks.org/interview-experiences/swiggy-interview-experience-for-sde-3/
- Amazon SDE-2 India reports (LLD/HLD/LPs), 2025–26: https://leetcode.com/discuss/post/7027366/ · https://leetcode.com/discuss/post/8624935 · https://leetcode.com/discuss/post/8312943/
- Uber SDE-2 Bangalore reports, 2024–26: https://leetcode.com/discuss/post/7300207/ · https://leetcode.com/discuss/post/7182332/ · https://roundz.substack.com/p/interview-experience-169-uber-sde2
- Microsoft SDE-2 India reports, Nov 2025 – Mar 2026: https://leetcode.com/discuss/post/7357425/ · https://leetcode.com/discuss/interview-experience/7433909 · https://leetcode.com/discuss/post/7769548/
- Flipkart flash sale / BNPL: https://interviewexperiences.in/company/flipkart/sde-2
- Atlassian values: https://www.atlassian.com/company/values · India values-round reports: https://leetcode.com/discuss/post/2495755/ (2022)
- Instacart dark-store inventory question: https://prachub.com/interview-questions/design-and-release-a-consistent-dark-store-inventory-system
- SQL "second highest salary" claims: https://www.weekday.works/post/sql-interview-questions · https://goodspace.ai/interview-questions/sql-queries
- AI system design: https://www.educative.io/courses/forward-deployed-engineer/fde-interview-questions-the-rag-system · https://spawn08.github.io/system-design-interview/genai_ml_system_design · https://datatalks.club/wiki/llm-system-design-interview · https://www.kdnuggets.com/how-to-answer-ai-system-design-interview-questions
- Oracle CS-fundamentals anecdote: https://leetcode.com/discuss/post/7338371/

---

## 11. Gaps and caveats
1. **LeetCode company tags are global, not India-specific.** They are self-reported by LeetCode users and include online-assessment questions. Google/Amazon/Microsoft tags mix US and India loops. Frequency is normalised per company, so it is not comparable across companies.
2. **Small samples.** Atlassian (60 all-time rows; 12 in 6 months), Flipkart (86/10), PhonePe (81/10), Swiggy (28), Razorpay (11), CRED (2) and Zepto (4) are thin. Tie blocks (e.g. Flipkart at 87.7, Atlassian at 83.1) are probably single reports.
3. **Snapshot dates.** liquidslr was pushed 2026-12-21. The snehasishroy ID map is dated 2026-08-21; problems added after that have blank numbers (e.g. "Maximize Sum of Weights after Edge Removals" in Uber's list).
4. **Premium-locked problems.** Several top entries are premium (253, 269, 359, 362, 1429, 305, 1101, 1676, 353, 348 †). Budget for LeetCode Premium for 1–2 months before Big Tech loops [E], or use free mirrors (LintCode / NeetCode explanations).
5. **Python acceptance in machine-coding rounds** at Flipkart, Swiggy, PhonePe, Razorpay and Uber is **unverified**. Only Atlassian officially confirms language choice. Ask recruiters.
6. **LLD/HLD company mappings come from candidate reports**, many seen only as search snippets because LeetCode Discuss and Glassdoor return 403. Several are 2021–2022, and none is an official company rubric. No verified Zepto/Blinkit, Razorpay-HLD or Uber-HLD question reports were found.
7. **Behavioural.** The Amazon ranking is a third-party synthesis, not Amazon data. The Googleyness questions come from one prep guide. The Atlassian question list is [E].
8. **Not fetched this session:**
   - the GFG "Must Do Coding Questions company-wise" page;
   - Striver SDE/A2Z sheet contents (sizes quoted from memory);
   - NeetCode 250;
   - LinkedIn and Indeed job descriptions (outside this file's scope; see the tech-stack research notes).
9. **AI-startup DSA expectations** (often lighter DSA, more practical/take-home coding) are not quantified here. See the AI-startup research notes.
