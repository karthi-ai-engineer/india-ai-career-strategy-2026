# Big Tech / MNC interview dossiers: India, written for an AI Engineer at ~2 YOE (≈2.5 YOE when interviewing in 2027)

> **Correction (21 Dec 2026, after brief):** this file was briefed for 1–1.5 YOE. The candidate has ~2 YOE now and will interview at ~2–2.5 YOE. Read the SDE-2/L4-level data as the **actual target bar**, not a ceiling.

Compiled 21 Dec 2026 for Jan–Jun 2027 interviews.

**How to read the labels**
- **[V]** means a page I actually fetched says it. That page is cited.
- **[V-snip]** means the claim comes from a search-result snippet or summary only. I did not open the page.
- **[E]** is my own inference.
- **LeetCode (LC) numbers** are the closest match [E] unless marked "asked directly". The aggregator pages say outright that their LC numbers are suggested practice matches, not confirmed questions.

**Source access notes**
- **LeetCode Discuss** returned HTTP 403 to the fetcher. It then got stuck on a Cloudflare bot check in the browser, which I did not try to get past. LeetCode post IDs listed below are the *underlying* reports. They were read only through aggregators or snippets.
- **Bare post IDs resolve to** `https://leetcode.com/discuss/post/<ID>/`.
- **Main aggregators used:** dsa.shootingspeed.com (Dec 12, 2026 digests of LeetCode posts), fastprep.io, interviewexperiences.in and codingkaro.in.
- **Medium** returned 403 and **jointaro** returned 429. AmbitionBox pages never came up in results. r/developersIndia came up empty in one search.
- **fastprep company "question banks"** show no location or level. Treat them as global and mixed-level, not India or experienced-hire specific.
- **GFG "Last Updated" dates are not interview dates.**

---

## 1. Summary table

| Company | Typical loop (experienced, India) | DSA level | LLD? | HLD? | AI round? | # sources (pages fetched / underlying reports) | Confidence |
|---|---|---|---|---|---|---|---|
| **Google** (L3/L4) | Coding screen + Googleyness screen (both eliminatory) → 2–3 onsite coding → team match → HC | Medium-hard; graphs/DP with follow-ups | No | No at L3/L4 | FDE/Cloud AI only: agentic system design / RRK | 3 pages / ~18 underlying (11 LC, mostly India; 6 FDE, 1 India) | High (SWE), Low-Med (FDE India) |
| **Microsoft** (L59–L62) | OA (Codility *or* HackerRank, 2 Qs) → 3 technical (DSA, DSA+LLD, HLD at 61+) → AA (As Appropriate) round | Medium, some med-hard | Usually at 61+; sometimes at 60 | Standard at 61/62, rare at 59/60 | One AI-assisted LLD (Windows team); AI-use behavioural Qs | 3 / ~15 (12 LC + compiled guide); only 1 at L59, and that is campus 2022 | Med-High for L61; **Low for L59/60** |
| **Amazon** (SDE-1/2) | OA (DSA + work style; 2026: codebase tasks, AI-assisted section) → 3–4 rounds (DSA, LLD, HLD for SDE-2) + Bar Raiser, all with LPs | Medium; 9/13 had a graph problem | Yes (SDE-2, some SDE-1) | SDE-2 | GenAI round reported; AI-tool-use Qs in 6/13 loops | 1 / 13 | High |
| **Uber** (SDE-2 L4; little SDE-1) | OA (HackerRank/CodeSignal) → BPS screen → 1–2 DSA → LLD/machine coding → HLD ("bar raiser") → HM | Medium-hard; union-find, topo sort, heaps, DP | Yes, runnable code in 45–60 min | Yes (can decide alone) | No; HM asks about AI tool use | 1 / 13 (+4 snippets) | High (SDE-2), Low (SDE-1) |
| **Salesforce** (AMTS/MTS/SMTS) | HackerRank OA (2 med, 75–90 min, sometimes 6 MCQs) → screen (2 DSA, eliminatory) → 2 DSA (± LLD) → HM | Medium (64%), hard 26% | **Conflicting** for MTS | SMTS+ | Agent system design appears in global bank only | 3 / ~25 named (+71-listing stats) | Medium |
| **Adobe** (MTS-1/2) | (OA sometimes) → R1 coding (2 problems) + résumé → R2 LLD/DSA → HM → Director | Medium, often hard in R1 | Yes (rate limiter, file system, food court) | Light (HM/Director) | Director asked about "AI internals"; ML content-filter design | 4 / ~35 | Med-High |
| **Cisco** (SWE I/II) | HackerRank OA (90 min, 2–5 Qs) → 2 technical → managerial → HR | Easy-medium | Rare | Rare | AI-assisted coding round in 1 snippet | 3 / ~8 usable | Low-Med |
| **ServiceNow** (IC2/IC3) | Recruiter → DSA+projects → DSA+LLD (or HLD+DB design) → HM; IC2 loop can finish in 4 days | Medium (67%), hard 24% | Yes | Yes (sometimes even IC2) | None seen | 3 / ~10 usable (+40-listing stats) | Medium |
| **Walmart Global Tech** (SDE-2/SDE-3) | (OA) → DSA → LLD + backend (Java/Spring) → HM; SDE-3 sometimes adds HLD | Medium (LC/NeetCode 150 level) | Yes | SDE-3 sometimes | "Agent-assisted search" SD in global bank; HM asks about AI/ML interests | 3 / ~10 usable | Medium |
| **Atlassian** (P40; no P30 data) | Karat (or new in-house screen) → code design → DSA → system design → management → values; AI-enabled coding for some roles | Medium, product-framed | Yes (agent ratings etc.) | Yes (tagging system 7/13) | AI-enabled coding round; FDE applied-AI design | 1 / 13 | Med-High (P40) |

**Which level to target at ~2–2.5 YOE (corrected) [E]:** Google L4 (L3 as fallback) · Microsoft **L60** (L61 as stretch; most SWE II JDs say 4 yrs) · Amazon SDE-2 (3+ stated; SDE-1 fallback, and watch for down-levelling) · Uber SDE-2/L4 · Salesforce MTS · Adobe MTS-2 · Cisco SWE II · ServiceNow IC2/IC3 · Walmart SE III (2–4 yrs) · Atlassian P40 (P30 fallback). Ask the recruiter which level the loop is for **before** the loop.

Most of the data is for one level above that. Treat it as a ceiling to prepare against, not the bar you will face.

---

## 2. Google (SWE II L3 / SWE III L4; Cloud FDE)

**Sources**
- A. dsa.shootingspeed.com/articles/google-interview-experience. Dec 12, 2026 digest of 11 LeetCode posts from 2025–26, mostly India; one post is Bangalore, one is USA. Underlying IDs: 8543506 (India L3 offer), 8527382 (India L3 2026), 8630002 (India L4 2026), 8614163 (India 3 YOE), 8611299, 8522716, 8522064, 8525084 (Aug 2026), 8564735 (Oct 2026), 8583957 (Cloud AI engineer), 8572982 (USA).
- B. https://www.fastprep.io/experience/google-fde-and-cloud-ai-experienced-6-experiences-part-4-of-4-2etmlzibyd (6 reports, May–Sep 2026).
- C. https://prachub.com/interview-experiences/google-forward-deployed-engineer-interview-experience-agentic-system-design-and-a-coding-round-that-turned-into-2d-dp (Jul 2026).

**Loop**
- Coding screen and Googleyness screen. Both are eliminatory [V A].
- Then 2 onsite coding rounds; a 3-YOE candidate had 3. Then team matching → hiring committee → offer [V A].
- Some candidates also took the Google Hiring Assessment (GHA), a work-style questionnaire [V A].
- **No L3/L4 candidate reported a system design round** [V A].
- Timeline: recruiter call 2 days after the last round → team match within 2 business days → offer a few days later [V A].
- A Bangalore L4 candidate was rejected on lean-hire onsites and told to wait 1 year before reapplying [V A].

**Questions reported** [V A; LC = closest match]
1. Count enclosed lakes inside a chosen island, ignoring ocean-connected water (2 L4s). LC 200 / 1254.
2. Path maximising the minimum distance from a cat. LC 2812.
3. Most reliable path, edge probabilities 0–1. LC 1514.
4. Minimum security threshold to travel between two nodes. LC 1631 / 778.
5. Shortest path → all nodes on any shortest path → can a chaser intercept? LC 1091.
6. Earliest time a friendship log connects everyone, with an unfriend follow-up. LC 1101.
7. Pick a root that turns a max-degree-3 tree into a binary tree; then alternate colours per level. LC 310.
8. Minimum edge-cut weight so no leaf stays connected to the root; then N-ary and negative weights. LC 337-like.
9. Weighted job scheduling (2 candidates; the expected solution was O(N log N)). LC 1235.
10. Longest subsequence with step exactly 1, then steps 1..d. LC 1218.
11. Russian dolls, with a rotation follow-up. LC 354.
12. Two-constraint knapsack. LC 474.
13. Suppress duplicate logs within 10 s, then bound memory on an infinite stream (2 candidates). LC 359.
14. Grid paths with right/diagonal moves plus mandatory checkpoints. LC 62.
15. Range-distinct queries. LC 3-like.
16. Dice A vs B win counts, then the strongest of many dice.
17. Find a conflicting test pair with a range oracle. LC 278-like.
18. Largest rectangle from points, not axis-aligned. LC 963.

**DSA profile:** graphs (BFS/Dijkstra/union-find) > DP > hashing/streams. Follow-ups always came: memory limits, N-ary, negative weights, deletions [V A].

**Googleyness questions** [V A]
- Conflict with a teammate or manager.
- A colleague taking credit for your work (2 candidates).
- Missed deadlines and ambiguous goals; juggling priorities.
- Giving critical feedback; helping a weaker teammate.
- Reasonable vs unreasonable manager demands.
- **How you use AI in daily work.**
- What you would change at your workplace.

**Cloud FDE / Cloud AI**
- **Format:** usually 1 coding round + 1 GenAI design or RRK (role-related knowledge) round [V B].
- **Coding:** LC medium framed as a business scenario; **no AI tools allowed**. That comes from one report (FDE L4, Jul 2026) [V B]. Other coding prompts:
  - Meeting-room/parking-lot variant, then a follow-up: maximum number of overlapping squares at any point (author mapped it to LC 2536) [V C].
  - Prefix-expression evaluation (May 2026) [V B].
- **GenAI design topics:**
  - Agentic system design: how to scale the agent, keep it safe, and stop agent infinite loops [V C].
  - 60-min CTO role-play, "design an enterprise AI agent over multiple data sources": architecture, security, evaluation, deployment, discovery [V B].
  - Candidates could choose the agent/workflow track over image/video/audio tracks [V B].
  - An L5 assessment used situational scenarios about agentic workflows, then a director review with no HM round [V B].
- **India FDE (May 2026, rejected):** coding (LC med-hard) plus a **statistics RRK** — find the sample size N that keeps a confidence-interval half-width under 2% (CLT/binomial) [V B]. This is the only India FDE report.
- **Cloud AI engineer:** knowledge round on prompt injection and system instructions; Kadane-style coding; rejected for bugs [V A].

**AI policy**
- Already known: AI is prohibited in online rounds.
- **Conflict:** a secondary blog cites Business Insider saying Google will pilot its own AI assistant in a *code comprehension* interview from H2 2026, for select **US** teams only [V-snip, https://medium.com/@emilyhustlenyc/can-you-use-ai-in-a-coding-interview-google-says-yes-amazon-says-youre-disqualified-88e7dd5abda9]. Assume no AI in India loops [E].

**Rejection reasons** [V A]
- Stuck on O(N³) brute force.
- Spent 30–35 minutes discussing before coding.
- Didn't justify why DFS/BFS fail before using Dijkstra.
- No clarifying questions.
- Ran out of time to test.
- Rambling Googleyness answers.

---

## 3. Microsoft (SWE L59–L62; Applied AI)

**Sources**
- A. https://dsa.shootingspeed.com/articles/microsoft-interview-experience. Dec 12, 2026 digest of 12 LeetCode posts (2025–26): mostly SDE-2 L61/62, Hyderabad, Ireland, Windows, Azure Storage. IDs 8551527, 8426715, 8572881, 8462091, 8526095 (campus intern), 8453723 (Ireland), 7636712, 7545165, 7541629 (Hyderabad L61, Oct–Nov 2025), 8300781 (L63/64), 8099724, 7384653.
- B. https://www.intervue.io/blog/microsoft-interview-experience-india (Nov 6, 2026 compilation, Bengaluru/Hyderabad/Noida 2025–26). **Its per-level "sample questions" are practice items, not reported questions.**
- C. https://roundz.substack.com/p/interview-experience-163-microsoft-sde-l59 (L59 Hyderabad, *campus 2022*, posted Aug 2025).
- Snippets: LC 7769548 (L61/62 Bengaluru 2026, offer); LC 4844161 (L61); LC 7524808; Glassdoor India.

**Levels** [V B]
- 59 = 0–1 YOE; **60 = 1–3 YOE (the candidate's realistic band at ~2–2.5 YOE)**; 61 = 3–5 (stretch); 62 = 4–7. The SWE II JDs read on 21 Dec 2026 mostly say 4+ yrs.
- A 62 loop with mixed design feedback may end in a 61 offer.
- One candidate interviewed at L60 and was up-levelled to L61 [V-snip].

**Loop by level** [V B]
- **59/60:** online test (usual) → 2–3 DSA rounds → LLD sometimes → HLD rare → AA round.
- **61/62:** online test (sometimes) → 1–2 DSA → LLD usually → HLD standard → AA.
- Loops are usually 3–4 rounds back to back in one day, with a result within about a day.
- The **AA ("As Appropriate") round** is run by a senior manager or director outside the panel and carries heavy weight. It can be behavioural, design or coding, with growth-mindset framing [V B].
- **Example L61 loop (Hyderabad, Oct–Nov 2025):** OA → 3 technical rounds of ~1 h (R1 DSA+LLD, R2 DSA) → AA of ~30 min [V-snip LC 7541629].

**OA platform conflict**
- **Codility** [V B; V C; V-snip LC 7769548: "Codility OA, two medium problems, Arrays and Strings"].
- "Often HackerRank" [V A]. Prepare for both.
- OA topic pairs: binary search + DP, graph + greedy, DP + bitmask, greedy bitwise + DFS [V A].
- Codility allows one submission only [V C].

**DSA questions reported** [V A unless noted; LC = closest]
1. LRU Cache (LC 146): 3 posts, with TTL, concurrency or dependency-tracking follow-ups.
2. Min Stack (LC 155): 2 loops.
3. Max Consecutive Ones III (LC 1004).
4. Longest Repeating Character Replacement (LC 424).
5. Longest Substring Without Repeating Characters (LC 3); also the L59 campus loop [V C].
6. Logger Rate Limiter (LC 359).
7. Top K Frequent Words (LC 692), framed as top error codes.
8. Basic Calculator I/II (LC 224/227).
9. Asteroid Collision (LC 735), in an OA.
10. Reverse Nodes in k-Group (LC 25).
11. Find the Duplicate Number in O(1) space (LC 287).
12. Meeting Rooms II (LC 253), with a follow-up.
13. Search in Rotated Sorted Array (LC 33).
14. Amount of Time for Binary Tree to Be Infected (LC 2385).
15. Word Search (LC 79): asked twice.
16. Course Schedule II (LC 210).
17. Multi-language trie with prefix counts (LC 1804).
18. A CSS-selector matcher (LC 211-like).
19. Graph: number of other nodes reachable from a node [V-snip LC 7524808].
20. 3Sum follow-up [V-snip].
21. L59 campus: 0/1-knapsack variant; OA had multi-source BFS and Minimum Cost to Connect Sticks (LC 1167) [V C].
22. Bitset data-structure design, plus **debug a multithreaded C++ program** and OS questions [V-snip LC 4844161].

**LLD prompts** [V A]
- Spotify-style music player (2 loops).
- Library management.
- Job scheduler.
- Windows notification system.
- Runtime-switchable data access layer.
- Multi-threaded logging framework.
- Also reported: vending machine / parking lot with SOLID and State/Strategy patterns [V-snip LC 7769548]; notification system; distributed cache → LRU/LFU [V-snip].

**HLD prompts** [V A]
- Configuration management service (2 loops).
- Restaurants within 10 km.
- E-commerce at given QPS.
- Multi-region URL shortener with ID generation.
- Notification system.
- License-ordering service.
- Distributed KV store (Bengaluru 2026) [V-snip].
- Theory topics: sharding, processes vs threads, race conditions, stack vs heap, gRPC vs REST, event-driven architecture.

**Behavioural / AA questions** [V A]
- Conflict with a lead or peer.
- Owning a feature end to end.
- Stopping bad code from reaching production.
- **Using AI tools and checking their output.**
- Why Microsoft; where you will be in 3–5 years.

**AI-specific content**
- One Windows-team candidate had an **AI-assisted LLD round**, scored on how they framed prompts and evaluated the AI's output [V A].
- **"Design an Agentic Workflow"** was asked in an SDE2 L62 loop (Dec 4, 2025, offer accepted). Another loop had "Design a cache service with pluggable eviction strategies" (India SDE-2, Dec 23, 2025, rejected) [V codingkaro: https://www.codingkaro.in/jobs-internships/leetcode-interview-experience/Microsoft].
- **Microsoft Applied AI India:** no first-hand report found. Third-party guides list "Design a RAG system with agentic tools", RAG vs fine-tuning, and LLM eval/hallucination questions [V-snip https://trueinterview.io/study/microsoft-ai-engineer-interview-process ; https://www.linkjob.ai/interview-questions/microsoft-ai-engineer-interview/]. These are *not* verified reports.

**More India SDE-2 questions, Dec 2025** [V codingkaro, same URL]
- Permutation in String (LC 567); Sort Colors (LC 75); bishop moves.
- Minimum Window Substring (LC 76); proximity service; alert system; payment service; Tic Tac Toe; C++ set/map internals; OS questions.
- Two Sum in BST (LC 653); LC 424; plus a fundamentals barrage: TCP vs UDP, virtual memory, process vs thread, async, OAuth/JWT, Docker/sidecar.
- L62 offer loop: LRU; URL shortener; telemetry system; car parking.
- No L59/L60 entries were visible.

**AI policy:** officially, no outside assistance unless explicitly permitted per round [V-snip https://prachub.com/resources/microsoft-ai-assisted-coding-interview-guide-2026-tools-rules-and-scoring].

**Rejection reasons**
- Theory-only system design without large-scale experience [V A].
- Hiring manager grilled on idempotency and checkout lifecycle [V A].
- Lost to an internal hire [V A].
- Missed the optimal sliding window; weak on OS and system design (Dec 2025 Hyderabad) [V-snip].

**JD tech stack**
- Indeed, Microsoft Copilot "Senior Software Engineer – Agentic AI", Hyderabad, posted Dec 2, 2026 [V].
- Languages: C++/C#/Java/JS/TS/**Python**.
- Areas: LLMs, **RAG**, agents, retrieval/ranking/grounding, **offline/online evaluation**, telemetry, Azure, distributed systems and microservices, latency/cost.
- **Senior role (4+ / 8+ years)**, so it shows the skills wanted, not your level.

---

## 4. Amazon (SDE-1 / SDE-2): new findings only

**Source:** A. https://dsa.shootingspeed.com/articles/amazon-interview-experience. Dec 12, 2026 digest of 13 LeetCode posts (Aug–Dec 2026): 5 SDE-1, 7 SDE-2/L5, 1 intern; Bangalore, Hyderabad, Seattle. IDs 8618120, 8573198, 8546875, 8542365, 8580673, 8457154, 8601845, 8584198, 8471051, 8591208, 8585902, 8631352, 8525216.

**New on the loop** [V A]
- **SDE-1:** OA → 3 technical rounds → Bar Raiser/LP, often in person in India with 2–3 rounds in one day.
- **2026 OA changes:** "codebase" tasks (fix bugs or fill in code until tests pass) for 2 candidates, and an **AI-assisted section** for 1 SDE-1.
- Timeline ranged from 1 to 8 months. Bar Raiser scheduling was the main delay. Offers came 1–2 weeks after the final round.

**DSA** [V A; LC = closest]. 9 of 13 loops had a graph problem.
1. Rotting Oranges (LC 994): 3 loops.
2. Number of Islands (LC 200).
3. Number of Operations to Make Network Connected (LC 1319).
4. URL reachability (LC 1971).
5. Currency conversion queries (LC 399).
6. Minimum Knight Moves (LC 1197).
7. Shortest Path with K Obstacle Removals (LC 1293).
8. Parallel Courses II (LC 1494) / Course Schedule II (LC 210).
9. LRU with TTL (LC 146).
10. First unique character on a stream (LC 387).
11. Top-K songs (LC 347).
12. Task Scheduler (LC 621).
13. Optimal Account Balancing (LC 465).
14. Decode String (LC 394) / Parse Lisp Expression (LC 736).
15. Next Greater Element (LC 496).
16. LC 33; LC 2024.
17. House Robber (LC 198); stock with ≤2 transactions (LC 123/188).
18. Subarray Sum Equals K (LC 560).
19. K-th Symbol in Grammar (LC 779).

**LLD** [V A]
- Multi-channel notification system (factory/strategy/singleton).
- Parking ticket system (one candidate missed peak pricing).
- Cart.
- **Agentic chatbot.**
- Linux `find` (2 loops).
- Pizza ordering.
- Audio-buffer pipeline.

**HLD (SDE-2)** [V A]
- Real-time game stats.
- Alexa notifications to offline devices.
- Limited-seat event booking.
- Job scheduler.
- Smart-meter dashboard.
- Short-video platform.
- Review system.

**LP questions** [V A]
- Tight deadline or changing requirements.
- Owned end to end.
- Disagreed with manager.
- A sacrifice you made.
- Most complex problem.
- Critical feedback.
- Recent learning.
- Prepare 6–7 STAR stories.

**AI content** [V A]
- 6 of 13 loops (4 SDE-1, 2 SDE-2) asked how you use AI tools, when you trust them, and how you verify their output.
- One loop was labelled a "GenAI round" but still contained a hard DSA problem.

**AI policy:** unauthorised AI is prohibited and leads to disqualification [V-snip, secondary blog].

**Rejection reasons** [V A]
- All 3 SDE-2 rejections that gave a reason pointed to **design** depth.
- Ran out of time (unfinished LLD code).
- Thought aloud and the interviewer took a half-formed idea as the final answer.

---

## 5. Uber (SDE-2 L4; SDE-1 thin)

**Sources**
- A. https://dsa.shootingspeed.com/articles/uber-interview-experience. Dec 12, 2026 digest of 13 LeetCode posts (Nov 2025–May 2026), Bengaluru; 5 offers, 6 rejections. IDs 8476675, 8423796, 7706639 (L4 backend offer), 8243609, 8018831, 7896720, 8302340 (L5a), 8244779, 7672800 (Nov 2025), 7682158 (offer), **7647484 (SDE-1, Feb 2026)**, 7506720 (full-stack), 8110219.
- Snippets: LC 7300207 (SE-2 Bangalore), 7182332 (L4 Bangalore), 8509983 (backend, Jun 2026, reject), 6958450 (Mar 2025 offer).

**Loop** [V A]
- **SDE-2 (5–6 rounds):** OA (sometimes) → **BPS screen** (~15 min design talk + 1 coding question [V-snip]) → 1–2 DSA → LLD/machine coding → HLD (called the bar raiser in 3 posts) → HM. HM and HLD order varied.
- **SDE-1:** 3 rounds.
- OA: 2 med-hard problems on HackerRank or CodeSignal [V A]. One Bangalore OA had 4 questions: 1 easy, 2 medium, 1 hard [V-snip].
- Timeline about 2 months. Cool-off 3–6 months.

**DSA** [V A; LC = closest unless noted]
1. Earliest time all riders are linked through trips, plus link cancellation (2 posts). LC 1101.
2. Number of Islands II (LC 305).
3. Islands in 2D → 3D → implement DSU (LC 200).
4. DFS that grows into Dijkstra (LC 743).
5. Grid robot with charging cells, 3-criteria optimisation.
6. Alien Dictionary (LC 269).
7. Service start order / Course Schedule II (LC 210).
8. Find Median from Data Stream (LC 295).
9. Minimum Refuelling Stops (LC 871).
10. Sliding Window Maximum (LC 239).
11. **LC 1438, Longest Subarray with Abs Diff ≤ Limit: asked directly.**
12. Dungeon Game (LC 174).
13. Predict the Winner (LC 486).
14. Optimal BST over sorted keys, interval DP (2 posts).
15. Insert Delete GetRandom O(1) (LC 380), then made generic.
16. Employee-manager APIs with O(1) operations.
17. Sort by absolute value in O(1) extra space; "maximum window of k" in the BPS round [V-snip].

**More questions, Nov–Dec 2025** [V codingkaro: https://www.codingkaro.in/jobs-internships/leetcode-interview-experience/Uber; no locations given]
- **SDE-1:** "Kth smallest square in a sorted array" (LC 977-like). This is the only SDE-1 data point.
- **L4 offer (5.5 YOE):** Find the Closest Palindrome (LC 564); thief and police in a grid (Manhattan distance); TTL data structure; homepage recommendation HLD.
- **Others:** Alien Dictionary; order processing with top-K items HLD; line sweep; meeting scheduler API.

**LLD / machine coding** [V A]
- Prompts: ride hailing; premium cab; Uber Eats pricing; **circuit breaker** (trips on request count); parking lot (2 posts); Splitwise; Connect Four; **in-memory file system with wildcard paths** (3 posts).
- Concurrency follow-ups in at least 3 of these.
- **A runnable program is expected in 45–60 min.**

**HLD** [V A]
- **Stock price alert system (5 candidates):** push vs pull, Kafka, keep the DB off the hot path, sharding, dead-letter queues (DLQ), idempotency keys.
- Trending items for an e-commerce page (2 posts).
- Splitwise with transaction minimisation.
- Real-time monitoring; driver-density dashboard; in-memory cache.

**HM questions** [V A]
- Conflict; cross-team work; feedback; ownership; deadlines.
- Sketch the HLD of your most complex project.
- How you debug; **how you use AI tools.**

**Rejection reasons** [V A]
- Optimal but slow gets "Lean Hire".
- HLD alone sank an otherwise Hire/Strong Hire loop.
- Missed the O(1) constraint.
- Brought CAP theorem into a single-node question.
- Redis pub/sub probed deeply.
- **Follow-ups separate Hire from Strong Hire.**

---

## 6. Salesforce (AMTS / MTS / SMTS)

**Sources**
- A. https://interviewexperiences.in/company/salesforce/mts. 71 write-ups; the 15 shown are Jun–Dec 2026; median 3.7 YOE; Bangalore 11, Hyderabad 9.
- B. https://www.codingkaro.in/jobs-internships/leetcode-interview-experience/Salesforce (10 of 57 shown, Nov–Dec 2025).
- C. https://www.fastprep.io/salesforce-interview: global bank, **no location or level**.
- D. fastprep AMTS 2026 Hyderabad report, via snippet (https://www.fastprep.io/experience/salesforce-interviews-2026-gum0ff26cj).
- Snippets: LC 8617143 (MTS, 2 YOE, Hyderabad), 8373008 (selected), 7561138 (2026), 8508596 (India, Aug 2026), 7350401 (3 YOE Bangalore), 7785889, 7636388 (Bengaluru); Glassdoor Nov 2025 Bangalore and Hyderabad.
- GFG Salesforce MTS posts are years old and were ignored.

**Loop**
- HackerRank OA: 2 medium DSA in 75 min (15 May 2026) or 90 min; one report had 6 MCQs + 2 coding [V-snip LC posts; V B].
- → Virtual screen with 2 DSA, eliminatory [V-snip].
- → Onsite with 2 DSA rounds (± LLD) → HM of 30–40 min, no coding, project and behavioural [V-snip].
- Glassdoor, Bangalore, Nov 2025: 2 DSA + 1 design + 1 managerial, all on the same day [V-snip].
- **AMTS 2026 Hyderabad** [V-snip D]: 120-min OA → HR → virtual technical (CS basics, OOP, LLD, 2–3 easy-medium problems) → in-person **paper coding** (graphs; DB transactions, crash recovery, SQL) → HM with 4 situational questions:
  - explain tech to non-engineers;
  - tight deadline in an unfamiliar stack;
  - unresponsive teammates;
  - failed live demo.

**LLD for MTS: conflicting reports**
- "No LLD/HLD for MTS; design is for SMTS+" (3 YOE Bangalore) [V-snip].
- An Aug 2026 India MTS candidate was told no LLD, got one anyway, and advises preparing LLD [V-snip LC 8508596].
- interviewexperiences.in lists MTS loops of "DSA, LLD, HLD" and "DSA, LLD, HM" [V A].
- **Prepare LLD.**

**Questions reported**
- **Most repeated across 71 write-ups** [V A]: Longest Substring Without Repeating Characters (×5, LC 3); Meeting Rooms II (×4, LC 253); Number of Islands (×3, LC 200); Why Salesforce? (×3); Design Uber (×2); Rotting Oranges (×2, LC 994); Merge Intervals (×2, LC 56); LRU Cache (×2, LC 146); Maximal Square (×2, LC 221); LIS (×2, LC 300); Product of Array Except Self (×2, LC 238).
- **India MTS, Dec 2025, offer** [V B]: Rotting Oranges; Search in Rotated Sorted Array (LC 33); Path with Maximum Gold (LC 1219, hard).
- **SMTS, Dec 2025** [V B]:
  - Pairs of Songs Divisible by 60 (LC 1010); Asteroid Collision (LC 735).
  - LLD Elevator; API Rate Limiter.
  - Zigzag Conversion (LC 6); Letter Combinations (LC 17); LFU (LC 460).
  - LLD Cab Booking (requests, accept, cancel, fare).
- **MTS I, 3 YOE, OA** [V B]: Maximum Even Subset Sum; Minimum Moves to Make Arrays Identical; arithmetic without operators; minimum transactions for settlement (LC 465-like).
- **Other reported design and DSA prompts** [V-snip]:
  - LLD: log the state transitions of workflow steps.
  - DSA: task scheduling with per-type parallelism and memory limits.
  - Max sum subarray of size k, then ride-sharing design.
  - LFU and LRU from scratch (Hyderabad).
  - Graph problem + BookMyShow LLD, then an Excel-sheet LLD.
- **Global bank** [V C]:
  - LRU (5 reports), Meeting Rooms II (5), LFU (4), Rotting Oranges (3), House Robber.
  - SD (Dec 2026): metrics/alerting platform; payments; **"Goal-Driven Tool-Using Agent"**; distributed rate limiter; event-driven notifications; ride-hailing.
  - LLD: elevator; thread-safe delayed task runner; expense splitting.

**Difficulty / topics** [V A]: DSA 61%, system design 20%, behavioural 12%. Medium 64%, hard 26%. Self-reported offer rate 44%.

**Rejections and risks**
- Role closed or no hire after all rounds (Sep 2026) [V A].
- MTS I rejected after the DSA round with 2 medium problems (Jul 2026) [V A].
- Hyderabad role closed and the candidate was moved to a Bangalore drive [V-snip].
- Some interviewers want only the approach, not code [V-snip].
- Expect follow-ups that challenge your design choices [V-snip].
- Ignore what HR says about the format and prepare LLD anyway [V-snip LC 8508596].

**Tech stack seen in HM talk:** microservices, Redis, MongoDB (Hyderabad, 3.5 YOE) [V-snip]. Agentforce AI-engineer guides stress RAG metrics, hallucination and PEFT trade-offs, but **no first-hand India AI-role report was found** [V-snip, vendor guides].

---

## 7. Adobe (MTS-1 / MTS-2)

**Sources**
- A. https://roundz.substack.com/p/interview-experience-109-adobe-mts2-l2 (Noida MTS-2, offer, posted Jun 23, 2025).
- B. https://www.fastprep.io/experience/adobe-mts-2-round-1-questions-8-experiences-part-2-of-12-4dfmzxyhcu (8 MTS-2 reports, Jun 2025–Sep 2026).
- C. https://www.fastprep.io/experience/nov-2024-nov-2026-adobe-experienced-hire-first-technical-round-69-experiences-pa-4pfru8pohx (overview of 69 experienced first rounds, mostly Noida/Bengaluru).
- D. https://interviewexperiences.in/company/adobe/mts (26 write-ups, median 2.83 YOE, Noida).

**Loop**
- 4–6 rounds: R1 coding (2+ problems in 27/42 reports, plus a résumé deep dive) → R2 LLD or DSA → HM → **Director** [V B, C].
- Some loops are same-day (11 reports); some open with an OA [V C].
- R1 can run on **HackerRank with custom tests** [V B-02].
- **Level movement:** a CS-1 applicant was offered MTS-2 because of an experience gap; an MTS-2 applicant was offered CS-1 [V C, D].

**DSA questions** [V A/B/C]
1. Count occurrences in a sorted array via first/last binary search (LC 34).
2. Word Break (LC 139).
3. BST Iterator (LC 173).
4. Sort a k-sorted array (heap).
5. Single Number (LC 136).
6. LFU (LC 460): 2 reports.
7. Merge Intervals (LC 56).
8. Longest Substring with ≤K Distinct (LC 340): 2 reports.
9. House Robber (LC 198).
10. LRU (LC 146) with a refactor to pluggable eviction policies.
11. Trapping Rain Water (LC 42).
12. Find Median from Data Stream (LC 295).
13. Maximum Product Subarray (LC 152), returning the subarray.
14. Majority Element (LC 169) + Count Unreachable Pairs (LC 2316).
15. Minimise array sum after K halvings (max-heap) + 0/1 knapsack twist.
16. Org-tree broadcast time.
17. Search Autocomplete (LC 642) with a frequency trie: 2 reports.
18. Reverse a file's sentences word by word; Mirror a BST.
19. Tree DP + matrix problem (hard, Noida Sep 2026).

**LLD**
- Food court [V B-01].
- Sliding-window rate limiter [V B-02, B-04].
- File upload system (LLD → HLD) [V B-04].
- Configuration management service [V B-05].
- In-memory file system with generics [V B-06].
- Warehouse rental [V B-06].
- Music player shuffle without repeats [V A].
- Word storage/lookup for a huge file: trie, disk I/O [V A].
- External sort of 1 billion numbers [V B-03].
- Singleton plus thread-safety; C++ smart pointers [V A, D].

**HM / Director rounds**
- URL shortener HLD [V B-02].
- **"AI internals"** plus project failure cases [V B-04, offer].
- MySQL → Cassandra migration [V B-08].
- **Offensive-content filter for text/image/video** (NLP toxicity + CV models + queues; false positives) [V A].
- Secret-vault design; how you review a PR; full KMP/Kadane code [V C].
- Manager asked about AI use [V B-08].
- Puzzles: 1000 bottles / poisoned wine; defective ball [V A, D].

**Profile** [V C, D]
- Mostly LC medium; R1 often has a hard problem. Grading is strict.
- Topics: résumé (13/42) > CS fundamentals (11) > trees (10) > DP (8) > sliding window / heaps (5).
- Language depth matters: C++ virtual functions and object slicing; Java locking and OOP.

**Rejections and timeline**
- Round 1 is often eliminatory [V B-07, B-03].
- 3 of 8 MTS-2 reports were rejected after LLD, HM or director rounds, despite strong early rounds [V B-01, B-02, B-06].
- Overall, 4 of the 8 were rejected [V B].
- One rejection came about 45 days after the HM round [V-snip Glassdoor].
- Self-reported offer rate 54% [V D].

**Tips** [V A]
- Strong C++/Java fundamentals.
- Basic system design even at L2.
- Practise puzzles.

---

## 8. Cisco (Software Engineer I/II)

**Sources**
- A. https://www.geeksforgeeks.org/interview-experiences/cisco-systems-interview-experience-2-5-years/ (SWE II, offer; interview date unknown, page updated Jul 2025).
- B. https://interviewexperiences.in/company/cisco (21 write-ups, many interns, median 4.5 YOE).
- C. https://www.fastprep.io/cisco-interview: global bank, no level.
- Snippets: GFG Java/Spring full-stack (2+ YOE); GFG SWE-2 Chennai, 7 rounds; Glassdoor and jointaro Bengaluru (Oct 2025).

**Loop**
- HackerRank, 90 min: 5 Qs [V A] or 2 Qs (Dec 2026) [V B].
- → Tech 1 of 1 h: projects, **Git/Docker/K8s/Python** (OOP, multithreading, .pyc), one sorting problem.
- → Tech 2: sort a binary string so 0s come first; triplet with a given sum; Git, Linux, K8s follow-ups.
- → Managerial of ~80 min: vertical vs horizontal scaling, stateful app deployment, virtual memory, Linux commands.
- → HR of 20 min: Cisco mission, CTC.
- Offer 2–3 days after HR; about 1 month in total [V A].

**Other reported questions**
- Caching to cut DB hits; a REST endpoint; SQL second-highest salary; immutable class (Java full-stack) [V-snip GFG].
- Spring `@Transactional` rollback across MongoDB + MySQL (SWE-2 Chennai) [V-snip GFG].
- C, Linux and networking basics: subnetting, bitwise operations [V-snip].
- A Bengaluru loop with an **"AI-assisted coding round"** plus DSA/OOP/DBMS/networking → managerial → HR [V-snip].

**Bank** [V C]
- Phone-screen easies: reverse a linked list, middle of a list, valid parentheses, palindrome, first repeated letter.
- Find the Duplicate Number (LC 287), onsite.
- Longest Non-Repeating Substring (LC 3).
- K-step bit flip.
- Todo task manager design.
- Drone delivery BFS (OA, hard).
- Most even split of a directory tree (OA).

**Profile:** easy-medium DSA + CS fundamentals (OS, networking, Linux) + DevOps/cloud. Behavioural rounds are a large share (27%) [V B].

**Rejections and risks** [V B]
- Rejected for weak Linux commands and C (Nov 2026).
- Ghosted after positive feedback (4.5 YOE, Jul 2025).
- No offer despite positive HM feedback (SDE I, Jan 2025).
- Self-reported offer rate 46%.

**Snippet URLs**
- GFG experienced: https://www.geeksforgeeks.org/interview-experiences/cisco-interview-experience-for-experienced/
- GFG Grade 4: https://www.geeksforgeeks.org/interview-experiences/cisco-interview-experience-for-software-engineer-grade-4/
- jointaro Bengaluru Oct 2025 (429 on fetch): https://www.jointaro.com/interviews/companies/cisco/experiences/software-engineer-bengaluru-october-2-2025-no-offer-positive-868cbd12/

---

## 9. ServiceNow (IC2 / IC3)

**Sources**
- A. https://takeuforward.org/community/interview-experiences/servicenow-ic2-software-engineer-interview-experience-selected (IC2, ~2.2 YOE, selected; ~2 months old).
- B. https://interviewexperiences.in/company/servicenow (40 write-ups, median 5 YOE, Hyderabad-heavy).
- C. https://www.fastprep.io/servicenow-interview: global bank.
- Snippets: LC 6749919 (IC2 Hyderabad, May 2025, offer); LC 6683950 (IC3, Apr 2025); GFG "2 years experienced"; Glassdoor Hyderabad.

**Loop (IC2)** [V A]
- Recruiter → **Tech 1: DSA + projects** (LRU Cache, a sliding-window problem, a graph problem; Strong Hire).
- → **Tech 2: project deep dive + heap problem + LLD.** Prompt: food delivery like Zomato/Swiggy — entities, order state transitions, API and DB design, delivery-partner assignment, **race conditions**, scaling. No code required.
- → HM: ownership, production incidents, career goals.
- **4 days end to end.** Offer: ₹26 LPA base + 10% bonus + $30k RSUs over 4 years.

**Other IC2 reports**
- Jump Game II (LC 45); minimum swaps to balance a string (LC 1963); Majority Element variant; HLD plus DB schema design; a mid-process team change [V-snip LC 6749919].
- HM round on HLD and DB modelling of a Spotify-like app; a cross-team round with design patterns and no coding; 45-min rounds [V-snip GFG].

**IC3:** Container With Most Water (LC 11); Basic Calculator II (LC 227) in the HM round [V-snip LC 6683950]. DSA + LLD + HLD + Java concepts + behavioural [V B].

**Bank / named** [V B, C]
- Copy List with Random Pointer (LC 138, ×3); Jump Game II (×2); LRU (×2).
- Max Subarray Sum with One Deletion (LC 1186); Subarray Sum Equals K (LC 560).
- **"Find trapped zones"** city graph (IC2, Nov 2026).
- Movie ticket booking LLD (Oct–Nov 2026).

**Profile** [V B]: DSA 51%, system design 23%. Medium 67%, hard 24%.

**Timeline and risks**
- IC2 can finish in 4 days [V A].
- One senior frontend candidate cleared all rounds, then hiring paused (Mar 2026) [V B].
- One IC2 candidate's team paused hiring mid-process and HR moved them to another team [V-snip LC 6749919].
- A Staff Engineer was rejected after a "disorganised" third round [V B].
- One candidate was rejected with no feedback despite solid coding [V-snip Glassdoor].
- Self-reported offer rate 44% [V B].
- GFG 2-YOE post: https://www.geeksforgeeks.org/service-now-interview-experience-for-software-engineer-2-years-experienced/ [V-snip].

---

## 10. Walmart Global Tech (SDE-2 / SDE-3)

**Sources**
- A. https://www.geeksforgeeks.org/interview-experiences/walmart-sde-iii-backend-3-yoe-interview-experience-bangalore/ (SDE-III Java backend, 3 YOE, **Oct 2025**, Bangalore, selected at 35 LPA).
- B. https://www.geeksforgeeks.org/interview-experiences/walmart-global-tech-interview-experience-for-sde3/ (SDE3 Chennai, offer; date unknown).
- C. https://interviewexperiences.in/company/walmart/sde-2 (12 write-ups, **median 6 YOE**, many are really SSE).
- D. https://www.fastprep.io/walmart-interview: global bank.
- Snippets: https://www.iamunemployed.xyz/archives/walmart (SDE-3, ~3.5 YOE); https://roundz.substack.com/p/interview-experience-149-walmart-sde3-l3 (SDE-3 Bangalore); https://medium.com/frontend-army/walmart-sde-3-frontend-interview-experience-52-lpa-2026-44480ffa7706 (FE SDE-3 2026); Glassdoor India.

**Loop**
- Bangalore SDE-III (3 YOE), 3 rounds on consecutive days [V A]:
  1. **DSA (1 h):** Spiral Matrix (LC 54) + a hard linked-list problem; "LC/NeetCode 150-level".
  2. **LLD + backend (1.5 h):** **WhatsApp-like chat + chat/master search** — classes, DB schema and indexing, paginated APIs, microservices vs monolith, Spring Boot annotations, Spring Security.
  3. **HM (offline):** async flows/Kafka in past work; conflict; escalations; "would you push back if code quality were compromised?"
- Chennai SDE3 [V B]:
  - R1: Combination Sum II (LC 40); Subsets (LC 78); SQL top salary per department.
  - R2: rotated-array search (LC 33); HashMap internals; SQL customers who didn't buy product X without subqueries; JS async/await and the single thread.
  - HM: **your views on AI/ML**; a challenging feature; why switch.
- SDE-2 Bengaluru 2026: one viva-style round on OOP, DBMS, OS, networks and résumé [V-snip].
- Other snippet questions: Number of Islands + Longest Consecutive Sequence (LC 128) OA, then a **ledger system** LLD+HLD (SDE-3) [V-snip iamunemployed]; jukebox LLD+HLD (rejected) [V-snip]; rate-limiter LLD; Kafka vs RabbitMQ; inventory system [V-snip Glassdoor].

**Question bank** [V C, D]
- Spiral Matrix (×2); Islands; LRU/LFU; Word Search (LC 79); Decode Ways (LC 91); Remove K Digits (LC 402); Edit Distance (LC 72).
- SD: e-commerce checkout; dynamic pricing.
- Global bank: Meeting Rooms II (×2); Merge k Sorted Lists (LC 23); Course Schedule II; House Robber (OA).
- **"Design an Agent-Assisted Search Experience" (Oct 2026)**; distributed rate limiter; metrics/alerting; multi-floor parking-lot LLD.

**Tech stack (from reports):** Java, Spring Boot, Kafka, SQL, microservices, AWS; React for front-end roles [V A, B, snip]. **Python/AI-heavy India JDs not checked.**

**Timeline:** offer about 2 weeks after interviews [V B]. Bangalore rounds ran on consecutive days [V A].

**Tips** [V A]
- Always mention pagination for search-heavy designs.
- Use SOLID and design-pattern vocabulary.
- Ask about the team's stack.
- The author called the process predictable: LC/NeetCode 150 plus practical LLD plus Spring basics.

**Rejections:** jukebox LLD/HLD (SDE-3) [V-snip]. The self-reported offer rate is ~50% of 6 known outcomes [V C].

---

## 11. Atlassian (P40; no P30 data): new findings only

**Source:** A. https://dsa.shootingspeed.com/articles/atlassian-interview-experience. Dec 12, 2026 digest of 13 LeetCode posts (2025–26): Backend II, Senior, Infra, FDE, SDE-2. IDs 8585621, 8617166 (FDE), 8482394, 8293408, 7495920, 7612664, 7575766, 7532543, 6817408, 6763689, 6907694, 6990017, 7099587.

**New**
- **Possible screen change (one late-2026 post only):** a 45-min **in-house** screen instead of Karat: code a single-client rate limiter in 20–25 min, then design it for multiple clients [V A].
- **Karat format:** ~5 rapid-fire design scenarios (read-heavy counters, load balancing, strong vs eventual consistency) + 1–2 easy-medium coding problems [V A].
- **AI-enabled coding round** on HackerRank: extend a codebase with an AI assistant and write tests. Accepting suggestions unexplained and skipping tests led to negative results [V A].
- **FDE applied-AI system design:** an agentic assistant answering questions over enterprise tools [V A].
- **System design:** tagging system across Jira/Confluence/Bitbucket with popular tags in **7 of 13 posts**; top-k Confluence pages excluding ones already seen; web crawler; rate limiter [V A].
- **DSA:** tennis-court booking with minimum courts (3 posts); timestamped price stream with corrections (2); Wordle scorer/solver (2); closest common group in an org tree (2); All O(1) structure (LC 432); text wrap (Karat) [V A].
- **Code design:** agent ratings (3 posts); subscription billing with discounts and trials [V A].
- **Hiring committee:** can reject even all-Hire loops; down-levels are common; 6-month cooldown [V A].

---

## 12. Cross-company AI / GenAI content

| Company | What was reported | Label |
|---|---|---|
| Google FDE/Cloud | Agentic system design (scale, safety, infinite loops, eval) [V]; observability follow-ups [V-snip interviewquery Nov 2026]; CTO role-play "enterprise agent over many data sources"; India FDE stats RRK; Cloud AI knowledge round on prompt injection and system instructions; no AI tools in coding (one report) | [V] |
| Atlassian | AI-enabled coding round (HackerRank; explain suggestions and write tests); FDE agentic enterprise assistant design | [V] |
| Amazon | 2026 OA AI-assisted section; "GenAI round"; **agentic chatbot LLD**; "how do you verify AI output" in 6/13 loops | [V] |
| Microsoft | AI-assisted LLD round (prompt framing and checking output); AA question on AI tools; Copilot JDs want RAG/agents/eval | [V] |
| Uber | HM: "how do you use AI tools" | [V] |
| Adobe | Director: "AI internals"; ML content-moderation design; manager asked about AI use | [V] |
| Walmart | HM: views on AI/ML; global bank: "Agent-Assisted Search Experience" SD | [V] |
| Salesforce | Global bank: "Goal-Driven Tool-Using Agent" SD (no location) | [V] |
| Cisco | One "AI-assisted coding round" (Bengaluru) | [V-snip] |
| ServiceNow | None found | — |

**Implications [E]**
- For SWE loops, AI shows up as (a) "how do you use and verify AI tools" behavioural questions, (b) occasional AI-assisted coding or LLD where prompting and verification are graded, and (c) agent-design rounds only in FDE or AI-titled roles.
- Prepare one strong story on how you verify LLM output, with evals and tests.
- Prepare one agent system design covering tool use, loop guards, safety, eval and observability.

## 13. Cross-company most-asked questions and patterns

1. **LRU Cache (LC 146), plus LFU (LC 460).** Microsoft (3 posts), Amazon (with TTL), Salesforce (bank ×5, LFU ×4), Adobe (×2+, LFU ×2), ServiceNow, Walmart. Expect TTL, thread-safety and pluggable-eviction follow-ups.
2. **Meeting Rooms II (LC 253) and interval sweep.** Microsoft, Salesforce (×4–5), Walmart (×2), Google FDE variant, Atlassian tennis courts. Merge Intervals (LC 56): Adobe, Salesforce, Walmart.
3. **Longest Substring Without Repeating Characters (LC 3) and sliding window** (LC 340, 424, 1004, 239, 1438). Salesforce (×5), Adobe, Microsoft, Uber, Cisco.
4. **Grid BFS/DFS:** Number of Islands (LC 200), Rotting Oranges (LC 994), enclosed lakes (LC 1254), Islands II (LC 305). Amazon (×3+), Salesforce, Walmart, Google, Uber.
5. **Union-find, "earliest time all connected" (LC 1101) with follow-ups.** Uber (×2), Google; also LC 1319 and LC 399 at Amazon.
6. **Topological sort (LC 210/269).** Uber, Amazon, Microsoft, Walmart.
7. **Rate limiter, as code and as design.** Atlassian screen, Adobe LLD (×2), Salesforce, Walmart, Microsoft (LC 359), Google (LC 359 ×2).
8. **Trie / autocomplete (LC 642/208/211).** Adobe (×2), Microsoft (×2).
9. **Heaps and streams:** median (LC 295), top-K (LC 347/692), k-sorted array. Uber, Adobe, Amazon, Microsoft.
10. **DP staples:** House Robber (LC 198), knapsack, weighted interval scheduling (LC 1235), Word Break (LC 139). Adobe, Amazon, Salesforce, Walmart, Google.
11. **LLD staples:** parking lot (Uber ×2, Microsoft, Amazon, Walmart); in-memory file system / `find` (Uber ×3, Adobe, Amazon ×2); notification system (Microsoft, Amazon, Salesforce); booking systems (ServiceNow, Salesforce, Amazon); food delivery or ride-hailing (ServiceNow, Salesforce, Uber).
12. **HLD staples:** notification/alerting system (Uber stock alerts ×5, Microsoft, Amazon, Walmart, Salesforce); URL shortener; KV store / distributed cache; config management (Microsoft ×2, Adobe).
13. **Behavioural staples:** conflict with manager or peer; end-to-end ownership; critical feedback; tight deadline; a production incident; how you use and verify AI tools; "why <company>".

## 14. Gaps

- **Level mismatch.** (Briefed for 1–1.5 YOE; the candidate is ~2–2.5.) Little data below SDE-2. Microsoft L59/60 has only a 2022 campus report. Uber SDE-1 has 1 post. Atlassian P30 has none. Walmart's SDE-2 page has a median of 6 YOE. Most Adobe data is MTS-2.
- **Microsoft Applied AI / AI Engineer India:** no first-hand report, only third-party guides.
- **Salesforce, Adobe, ServiceNow, Walmart and Cisco AI-titled roles in India:** no first-hand reports.
- **LeetCode Discuss full text was not readable** (403 and a bot check). Every LeetCode-sourced claim comes through aggregators or snippets. Worth reading these posts by hand:
  - Microsoft: 7541629, 7769548.
  - Uber: 7647484 (SDE-1).
  - Salesforce: 8617143 (2 YOE), 8508596.
  - ServiceNow: 6749919.
- **AmbitionBox not covered** (no pages came up in results). r/developersIndia was searched once with no hits. Glassdoor appeared only as snippets. Cisco's Medium/jointaro pages were blocked.
- **Conflicts left open:**
  - Microsoft OA on Codility vs HackerRank.
  - Salesforce MTS with or without LLD.
  - Google: no AI vs a US-only AI-assisted pilot.
- **Company-level AI-tool policies** for Uber, Atlassian, Salesforce, Adobe, Cisco, ServiceNow and Walmart: not found.
- **JD tech-stack scan:** only one Microsoft JD read (Senior, Copilot Agentic AI). JDs for the other nine companies were not checked.
- **fastprep banks** (Walmart, Salesforce, ServiceNow, Cisco) mix all levels and countries. Use them for topic frequency only.
