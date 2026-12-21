# Interview dossiers: Indian product companies (SDE-1/SDE-2 and AI tracks)

Compiled 21 Dec 2026, for interviews in Jan–Jun 2027.

**Labels**
- **[V]** means I read the page myself (LeetCode Discuss through the browser, or PracHub).
- **[E]** means the claim comes only from a search-engine snippet or summary, or from my own inference. LeetCode numbers marked [E] are my mapping from the problem name, not the poster's.
- "Interview" is when the interview happened. "Posted" is the post date. They often differ.
- Level and YOE are noted for each report. The target candidate has ~2 YOE now (≈2.5 when interviewing in 2027; corrected from the 1–1.5 in the brief). **Most of the data comes from SDE-2 loops at 2.5–4+ YOE**, which is the realistic target bar.

**Sources**
- Most of the data is from LeetCode Discuss. Its pages return 403 to plain fetching, so I read them in the user's browser.
- Glassdoor, AmbitionBox, GFG and Reddit were not read directly. Only their snippets are used, and all of those are labelled [E].
- Poster and interviewer names are left out on purpose. Each report is cited by URL only.

This file adds to the existing Flipkart, Swiggy and Razorpay notes in `india_ai_career_strategy` and does not repeat them.

---

## 1. Summary table

| Company | Typical loop (experienced hire) | DSA level | Machine coding? | HLD? | AI round? | Language rule | # reports (V / E) | Confidence |
|---|---|---|---|---|---|---|---|---|
| Flipkart | OA (2 Qs) → MC 90 min → MC review/viva → PSDS (DSA) → HLD+HM | Med–Hard (OA graph+trie; HR-IV variant) | **Yes, knockout** | Yes | AI-Engineer track exists: OA→HM→AI Design→MC (no questions known) | Not stated; samples in Java | 3 V (2 may be one report) / ~4 E | High (SDE-2) |
| Swiggy | External BarRaiser (DSA+LLD 60) → LLD/MC 90 → HM+arch | Easy–Med (BarRaiser), sometimes hard | Yes (pseudo-code / LLD) | Light, inside HM | One Glassdoor snippet mentions agents/LangGraph topics [E] | Not stated | 3 V / 4 E | Medium |
| Zomato / Eternal | Referral only → tech (Redis/Kafka/SQL + LLD) → DSA+LLD → EM HLD → VP | Med–Hard DP | LLD (pseudo-code / schema) not full MC | Yes | GenAI-team interviewers; "DB choice for AI agents" asked | Not stated | 3 V / 3 E | Medium |
| Razorpay | OA on "Evaluate" (GenAI MCQs + LLD with AI allowed) **or** live MC 90 → HLD → HM | Low weight; MC/HLD dominate | **Yes, knockout** | Yes | **GenAI MCQs in OA (RAG, temperature, top-p/k)** | Not stated; AI assistant allowed in OA | 2 V / 3 E (+ prior notes) | Medium-High |
| PhonePe | MC (90 min to 6 h, unproctored, **no AI**) → code-review call → DSA (2 Qs) → HLD → HM | Med (story-wrapped); Hard at SDE-III | **Yes, knockout** | Yes | None seen | Not stated (zip of local IDE project) | 4 V / ~5 E | High |
| CRED | Screen (how you use AI) → onsite LLD+design 2 h → 24 h prototype (AI allowed) → HM deep-dive. Older loop: HackerRank MC → DSA+LLD → HM | Low weight recently | Yes (boilerplate extension or 24 h build) | Yes | **HM asked about the attention mechanism and "Attention Is All You Need"** | Not stated | 2 V / 4 E | Medium-Low |
| Groww | HR → DSA 1 h → MC 1.5–2 h → HLD 1 h → HM → HR | Med–Hard (LC 115, 358) | **Yes, knockout** | Yes (trading-domain) | AI/LLM intern track: DSA + GenAI-project deep dive | Not stated; "choice of IDE" | 4 V / 1 E | High |
| Meesho | OA 3 Qs (Med/Hard) → DSA 2 Qs → LLD/MC → HLD → HM + bar raiser | Med–Hard (graphs/DP) | Yes | Yes | None seen (AI Engineer prep guides exist [E]) | Not stated | 2 V / ~6 E | Medium |
| Zeta (Zeta Global?) | DSA → tech/CS fundamentals → LLD 90 (must run) → SD → HM | Med–Hard (LC 132, 2226) | Yes, LLD with running code | Yes | None seen | Not stated | 4 V / 2 E | Medium-Low (attribution unclear, see §10) |
| Paytm | OA (HackerRank) → DSA + Java basics → design/Java/Spring → HLD/HM | Easy–Med | **No** (not reported) | Yes (payments, Shiprocket) | None seen | Java-centric questions | 3 V / 3 E | Medium |
| Ola / Krutrim | Unknown | Unknown | Unknown | Unknown | Project-based AI/ML questions (intern) [E] | — | 0 V / 2 E | Very low |
| Juspay | OA → MCQ → hackathon A (tree locking) → 2 elimination rounds → hackathon B (thread-safe) → SD + culture onsite | Hard (CP-style graph) | Hackathon-style concurrency build | Yes | None | Not stated | 1 V (fresher-like) / 2 E | Low |

---

## 2. Flipkart (adds to existing notes)

**Reports**
- [V] SDE2, 4.3 YOE, interviewed Sep 2026, posted 12 Oct 2026, **selected**. https://leetcode.com/discuss/post/8567797/flipkart-sde2-interview-experience-septe-ymsa/
- [V] SDE-2, 2.5 YOE, offline drive Jan 2026, posted 12 Aug 2026, **selected**. https://leetcode.com/discuss/post/8455829/flipkart-sde-2-interview-experience-jan-o8ngx/
  - Its BNPL requirement text is identical to 8567797. Treat the two as **one confirmed prompt**, possibly copied, not two independent ones.
- [V] AI Engineer (Bangalore), Mar 2026, a progress-tracker post with no questions. https://leetcode.com/discuss/post/7687848/flipkart-ai-engineer-interview-status-pr-pl45/
- [E] Snippets mention Splitwise, a phonebook app, a task scheduler with worker threads, food ordering, a notification system and a "Design LeetCode" HLD. Posts: https://leetcode.com/discuss/post/7591327 , https://leetcode.com/discuss/post/7624626/flipkart-interview-experience-sde-2-bang-3qbi/ , https://leetcode.com/discuss/post/7560534/

**Loop [V] (2.5 YOE, Jan 2026)**
1. OA, 2 h: a medium graph problem with a twist and tricky edge cases, and a medium trie problem.
2. Machine coding, 90 min, in person: BNPL.
3. LLD + MC review, 1.5 h, two interviewers:
   - code walkthrough;
   - stress-testing with edge cases ("the application should never throw an unexpected exception");
   - live-adding a new strategy and a new requirement;
   - a UML class diagram at the end.
4. DSA: a House Robber IV variant ("Server Maintenance Topology", LC 2560 [E]) solved with binary search + greedy; Binary Tree Zigzag Level Order (LC 103 [E]).
5. System design + HM, 1.5 h:
   - requirements, entities/schema with cardinality, API contracts, architecture;
   - microservice patterns (circuit breaker, Saga, CQRS);
   - project deep dive;
   - LP-style behavioural questions.

**Loop [V] (4.3 YOE, Sep 2026)**
1. MC: BNPL.
2. MC evaluation focused on **concurrency**: two threads buying the last unit, keeping BNPL credit limits consistent, locking strategy.
3. PSDS: kth element of two sorted arrays in O(log min(m, n)) (LC 4 family [E]); zigzag traversal.
4. HLD: **a 15-minute flash sale under massive traffic with no overselling or underselling**.
5. HM: project architecture and trade-offs.

**BNPL prompt [V]**
- Core operations:
  - `seed_inventory`, `view_inventory`
  - `register_user` with a credit limit
  - `buy(user, items, PREPAID|BNPL, date)`, blocked when the limit is exhausted
  - `clear_dues(user, orderIds, date)`, partial or full
  - `view_dues(user, date)`, sorted, with status PENDING or DELAYED after 30 days
  - `order_status`
- Bonus: blacklist users after 3+ defaults; add/remove inventory.
- Rules: everything in memory, no database, and a demo driver is required.

**Evaluation [V]**
- Interfaces and separation of concerns; Strategy and Factory patterns.
- Custom exceptions everywhere.
- Extensibility tested live.
- Spend 10–15 minutes on requirements before coding.

**Timeline [V]:** offer 2–3 weeks after the HM round (8567797). HR call one week after the drive, then the letter (8455829).

---

## 3. Swiggy (adds to existing notes)

**Reports**
- [V] SDE 2, posted 5 Jun 2026, offer. https://leetcode.com/discuss/post/8314817/swiggy-sde-2-by-anonymous_user-izkb/
- [V] SDE 2 backend, Mar 2026, only the BarRaiser round described. https://leetcode.com/discuss/post/7630685/swiggy-sde-2-backend-by-anonymous_user-0c89/
- [V] SDE-2, Bengaluru, Jul 2025, posted 12 Aug 2025, **offer accepted**. https://leetcode.com/discuss/post/7069404/swiggy-sde-2-july-gs-july-by-anonymous_u-znv2/
  - R1 DSA: minimum in a rotated array (LC 153 [E]); parse a CSV and print the result sorted; an easy greedy problem.
  - R2 LLD: **Swiggy cart** (add, remove, delete, total, **inventory validation, discount, payment, notification**).
  - R3 HM, 1 h: one project explored in depth, with OS and SQL questions tied to that project.
  - R4 bar raiser: resume, then **rate limiter (sliding window and leaky bucket), coded**, then a **vending machine** design.
- [E] SDE-2, Jul 2025, offer: RandomizedSet (LC 380) and count of subsets with a given sum. https://leetcode.com/discuss/post/7073156/
- [E] Full-stack SDE-2: an OTP-input component and an HLD+LLD round on book search. https://leetcode.com/discuss/interview-experience/7143750
- [E] Glassdoor, Jan 2026: three BarRaiser rounds (two medium LC questions on intervals and arrays plus Java basics, then LLD, then HM).
- [E] Glassdoor, Mar 2025, Bengaluru SWE: topics were AI agents, LangGraph, LLMs, deep learning, backend and system design. https://www.glassdoor.co.uk/Interview/Swiggy-Software-Engineer-Interview-Questions-EI_IE952680.0,6_KO7,24.htm

**Loop [V] (8314817), about 8 weeks from recruiter call to offer**
1. **External bar raiser (third party), 60 min:** easy DSA plus OOP structuring.
2. **LLD / machine coding, 90 min:** an **inventory management system for Instamart**, written as pseudo-code. The focus was multi-user stock depletion, race conditions during flash sales, and inventory locks.
3. **HM and architecture, 60 min:** deep dive into high-throughput systems, then HLD concepts, quick algorithm questions and rapid-fire trade-off questions. The candidate was told to be ready to justify choices like Aerospike, Kafka or MySQL.

**Tip [V]:** practise LLD with **explicit concurrency** (locks, consistency). In the Mar 2026 BarRaiser round the candidate wrote the code but had no time to run it, and the remaining time went to an LLD question.

---

## 4. Zomato / Eternal

**Reports**
- [V] SDE-2, Bengaluru, interviewed Nov 2025, posted 12 Feb 2026, **rejected**. **Applications by employee referral only.** https://leetcode.com/discuss/post/7573378/zomato-sde-2-interview-experience-by-pal-ovpr/
- [V] SDE-1, Gurugram, interviewed Aug 2025, posted 20 Sep 2025, **offer**. https://leetcode.com/discuss/post/7206483/zomato-eternal-sde-gurugram-august-2025-pm0z4/
- [V] SDE-1, new grad with a 1-year internship, Gurugram, Aug 2026, **offer**. https://leetcode.com/discuss/post/8434690/sde-1-interview-experience-at-zomato-by-gj2nw/
- [E] Glassdoor, late 2025: DSA on trees, OSI layers, TCP vs UDP, and a mix of DSA, system design and CS fundamentals.

**Questions, SDE-2 (Nov 2025) [V]**
1. Why is Redis so fast? How does it handle scale while being single-threaded?
2. Kafka: how do you increase consumer throughput? What happens when consumers lag behind producers?
3. SQL on an order state-transition table (Created → Confirmed → Reached Merchant → Reached Customer → Delivered):
   - fetch every order's latest state in the last hour, excluding delivered orders;
   - how the query behaves at scale;
   - which indexes to add.
4. LLD: **Snake and Food game** with O(1) movement, food consumption and growth; explain data-structure choices; write pseudo-code. (Deque plus hash set [E].)

**Questions, SDE-1 (Aug 2025) [V]**
5. Minimum swaps to sort an array of 1..n (cycle decomposition).
6. Schema plus approach to **show a banner X times in Y hours for Z durations**.
7. Project deep dive on an AI transcription and summary product:
   - getting audio from mic or system, and moving heavy audio files to the backend;
   - **handling LLM token limits for meetings over 1 hour**;
   - why MySQL, and what the schema was.
8. LLD and schema: **restaurant menu with configurable items** (size, crust, toppings, Domino's-style).
9. DSA: suggest a new dish price between the 1/3 and 2/3 quantiles of a merchant's past prices. Sort first, then two heaps.
10. Managerial round: why Zomato, short- and long-term goals.

**Questions, SDE-1 (Aug 2026) [V]**
11. Interviewer from the **GenAI team**: how you would solve a problem Zomato is currently working on; scaling and failures; SQL vs NoSQL; connection pooling; indexing; how databases make apps slow.
12. A hard DP problem that had to run in an IDE.
13. Pub/Sub with Redis, Redis internals, eviction, **hot key (celebrity problem), thundering herd**.
14. Pseudo-code for an **LFU cache** (LC 460 [E]); explain LRU (LC 146 [E]).
15. EM round: an HLD problem, SQL vs NoSQL, and **database choices for AI agents**.
16. VP round: views on culture and execution pace.

**Pattern:** heavy on Redis, Kafka and SQL internals. Expect a GenAI-team interviewer, and **referral is mandatory** (per the SDE-2 post).

---

## 5. Razorpay (adds to existing notes)

**Reports**
- [V] SDE2 OA, 4.3 YOE, Oct 2025, outcome unknown (the IDE lost the candidate's code). https://leetcode.com/discuss/post/7273127/razorpay-sde2-interview-by-anonymous_use-nqev/
- [V] Senior SWE, 2.8 YOE (Razorpay's "SSE" can mean about 3 YOE), Apr 2025, **rejected after the HLD round**. https://leetcode.com/discuss/post/6651036/razorpay-senior-software-engineer-interv-924o/
- [E] Glassdoor 2024 SDE-2: an LLD question on an **in-memory SQL database**.
- [E] Glassdoor Jun 2026, senior frontend: "build a dashboard using an AI agentic flow".
- [E] Lead AI Engineer JD (inference platform): model routing, cost optimisation, LLM APIs, token economics, LiteLLM, Portkey, Langfuse, LangChain. https://job-boards.greenhouse.io/razorpaysoftwareprivatelimited/jobs/4681550005

**New OA format [V] (Oct 2025, platform "Evaluate", link valid 5 days, proctored)**
- **15 MCQs on RAG, temperature, top-p and top-k, 30 seconds each.** This is directly relevant to an AI engineer.
- LLD: **a Git-like version control system** supporting `init`, `add <regex>`, `checkout {-b}`, `reset HEAD~n`, `commit -m/-am`, `status`, `log`, `diff`, `help`, with extensibility as the focus.
- **The instructions explicitly allowed an AI code assistant.**

**Machine coding [V] (Apr 2025), 90 min including running tests**
- **In-memory search engine for a tech blog:** create a dataset, insert and delete documents, search for a pattern, order the results.
- The poster calls it "frequently asked at Razorpay" and advises building it **with an inverted index**, plus knowing prefix and suffix trees.

---

## 6. PhonePe (new)

**Reports**
- [V] SDE-2 backend, Sep 2026, **rejected after HM** with no feedback. https://leetcode.com/discuss/post/8547106/phonepe-sde-2-backend-interview-experien-vcqt/
- [V] Backend (3–5 YOE band), posted 24 Sep 2026, **rejected in DSA**. https://leetcode.com/discuss/post/8538192/phonepe-backend-3-5-years-interview-expe-lrdd/
- [V] Backend (3–5 YOE band), 4 YOE, interviewed Oct 2025, posted 31 Jan 2026, **rejected (ghosted) after DSA**. https://leetcode.com/discuss/post/7539137/phonepe-backend-software-engineer-3-5-ye-n5mi/
- [V] SDE-III, 6 YOE, posted 17 Mar 2026, **rejected in HLD**. Shown for the pattern only; it is above the target level. https://leetcode.com/discuss/post/7654415/phone-pay-interview-experience-6-yoe-sde-v1cf/
- [E] An aggregator list of reported MC prompts: helpdesk ticket routing, parking lot with routing, wallet or credit tracker, order management, to-do list, pub-sub notification, snake and ladder, multi-level cache, transactional key-value store. It also describes the review as covering driver cases, SOLID, locks, ConcurrentHashMap and race guards. https://www.techprep.app/companies/phonepe/rounds/machine-coding
- [E] Glassdoor snippets: vehicle rental OOP service (120 min); notification system; **Battleship** as the OA machine-coding question; CodeSignal take-home (2023); MC graded on "modular structure, exception handling, validations, concurrency control". https://www.glassdoor.com/Interview/PhonePe-Interview-E2289138-RVW60153430.htm

**Loop [V]**
1. **Machine coding:**
   - formats seen: an emailed link, or several candidates on one call given the same prompt;
   - **no proctoring or camera**;
   - time varies: **90 min** (two reports), about 1.5 h (SDE-III), or **6 h** (Logger, submitted as a zip);
   - **"Instructions explicitly mentioned AI tools should not be used."** (8547106)
2. **Code-review call, 30–60 min:**
   - design choices, edge cases, trade-offs;
   - **optimise functions you wrote with brute force**;
   - concurrency and design patterns;
   - sometimes a request to add the discussed improvements and resubmit runnable code.
3. **DSA, 2 problems,** often **story-wrapped** rather than plain LeetCode statements.
4. **HLD.**
5. **HM, about 75 min:** project deep dive, hardest problem, **on-call**, production behaviour, **CI/CD**, team process, ownership.

**Machine-coding prompts [V]**
- To-do list application (SDE-2, 2026).
- **Logger library** (6 h take-home).
- **Customer issue resolution system:** agents and issues, issue types such as payment failure or query, with the focus on the **agent assignment strategy** (Oct 2025).
- Hackathon platform (SDE-III).

**DSA [V]**
- A graph problem and a set problem, both medium and story-wrapped.
- **Group testing:** N tests, exactly 2 fail, and `testSuite(list)` returns FAIL only if both failing tests are in the list. Find them with the fewest calls. Binary search was expected; the candidate failed this round.
- **Water and Jug** (LC 365 [E]); binary tree mirror (LC 101 or 226 [E]).
- SDE-III only: **Sliding Window Maximum** (LC 239 [E], optimal O(n) deque expected) and **Burst Balloons** (LC 312 [E]).

**HLD [V]**
- **Shazam:** audio fingerprinting, blob storage, matching.
- Real-time **order feed for a food app** (SDE-III): publish < 50 ms, poll < 10 ms, search < 150 ms, 6-month export < 2 s, 100 M DAU.

**Stack [E]:** Java preferred, Kafka and RabbitMQ, Redis and Memcached, multithreading, OOD. PhonePe runs its own internal Kafka distribution (per a Staff JD). https://job-boards.greenhouse.io/phonepe/jobs/5890043003

**Process notes [V]**
- Multiple reports describe ghosting after the final round and location reassignment questions.
- One candidate passed every technical round and was still rejected.

---

## 7. CRED (new)

**Reports**
- [V] SDE-2, interviewed Dec 2025, posted 4 Jan 2026, **rejected**. https://leetcode.com/discuss/post/7463243/sde-2-interview-experience-at-cred-rejec-f9vq/
- [V] SDE-1, Dec 2025: positive feedback, but the requirement closed before the HR round. https://leetcode.com/discuss/post/7415867/cred-interview-experience-sde-1-never-go-b9if/
- [E] Backend, Dec 2021, offer: HackerRank MC 2.5 h building an **in-memory DB with primary and secondary indexes**, then DSA+LLD 2 h on a **service that calls a given endpoint at a fixed interval**, then HM. https://leetcode.com/discuss/interview-experience/1627624/cred-backend-engineer-bengaluru-dec-2021-offer
- [E] SDE-1 (Naukri, Nov 2024): a **dummy microprocessor with register operations**. Rejected for "not fully OOP, lacked extensibility". https://www.naukri.com/code360/interview-experiences/cred/interview-experience-nov-2024-exp-0-2-years
- [E] Glassdoor 2022 SDE-II: a **key-value caching system** in 2 h. Backend intern: a **file manager** (insert files and folders) on HackerRank.

**Loop, SDE-2 Dec 2025 [V]**
1. **Screen, about 20 min:** current stack in production, and **"how do you use AI tools in day-to-day engineering"**.
2. **Onsite design + LLD, 2 h,** described as "aligned with CRED's **AI-Native Design & Coding** expectations". The candidate leads the whole design of a **flight booking system (MakeMyTrip-like)**:
   - requirements, entities, DB schema;
   - search: one-way, round-trip, **at most one stop**;
   - **seat locking**, per-seat price fluctuation, booking segments;
   - **preventing double booking across platforms** (MMT, Goibibo);
   - services, Redis, Kafka.
3. **Take-home: a design doc plus a working prototype within 24 h,** with DB, Redis and Kafka all wired together. **AI explicitly allowed.** The candidate used Docker Compose.
4. **HM, 1.5 h, two-person panel:** deep dive on the prototype, then chained fundamentals questions:
   - **LSM trees and SSTables** (because the candidate mentioned indexing and BigTable);
   - **"Have you read Attention Is All You Need? What is attention and why does it matter?"**;
   - do you read research papers from OpenAI, Anthropic or Google?
   - The panel asked the candidate to self-rate out of 10, then rejected them for **"shallow fundamentals, name-dropping concepts"**.

**Loop, SDE-1 Dec 2025 [V]**
1. **MC on a boilerplate codebase:** extend existing classes to compute **latency, throughput and error rate** over a timestamp range. All tests must pass, and the design must extend to p90 latency.
2. **System design:** an **InDrive-like ride platform where only drivers set prices**, covering discovery, pricing flow, matching and scale.

**Stack [E]:** Go, Java, Python or Scala; DynamoDB, RDS, Aerospike. https://jobs.lever.co/cred/cc34b7b0-476f-4c72-9919-0c4fabf75a5f

**Takeaway:** CRED is the clearest "AI-native" loop. AI is allowed for building, but **every concept on your resume will be probed to its internals**, including transformer attention. For an AI engineer this is a strength if the internals are prepared.

---

## 8. Groww (new)

**Reports**
- [V] SDE-2, 3 YOE, interviewed Oct 2026, posted 13 Dec 2026, **rejected after MC**. https://leetcode.com/discuss/post/8645080/groww-sde-2-interview-experience-3-yoe-b-bg9s/
- [V] SDE2 backend, posted 21 Apr 2026, cleared MC (final outcome not stated). https://leetcode.com/discuss/post/8021077/sde2-groww-interview-experience-by-_blac-btqn/
- [V] SDE-II backend, Jul 2025, posted 5 Aug 2025, **offer**. https://leetcode.com/discuss/post/7046387/groww-sde-ii-bengaluru-july25-by-anonymo-sqwx/
- [V] **SDE intern, AI/LLM track** (intern loop), Oct 2025, not selected. https://leetcode.com/discuss/post/7311827/groww-sde-intern-aillm-role-6-month-inte-6zas/
- [E] Glassdoor, Feb 2025 SDE-2: HR, then a frontend + problem-solving round, then system design; no offer.

**Loop [V]:** HR screen (the 2026 post mentions 5 days a week WFH), then DSA 1 h, MC 1.5–2 h, HLD 1 h (stretched to 2 h once), HM 1 h, HR 30 min. Rounds are scheduled fast (next day); candidates got a week's delay when they asked.

**DSA [V]**
- **LC 358 Rearrange String k Distance Apart** and **LC 1004 Max Consecutive Ones III** (Jul 2025).
- **LC 115 Distinct Subsequences:** recursion, then memoisation, with complexity of each (Apr 2026).
- "Maximum sum desirable subarray": the maximum sum over subarrays where |a[l] − a[r]| = k, solved with prefix sums plus a hash map of the minimum prefix per value (Oct 2026). Opened with C++ vs Java and OOP basics.
- AI intern: Single Element in a Sorted Array (LC 540 [E]), Container With Most Water (LC 11 [E]), and a pairing-by-priority pseudo-code problem.

**Machine coding [V]**
- **Splitwise,** 2 h, verified through a main class (offer, 2025).
- **Stock broker with an order-matching engine** (1.5 h, free choice of IDE):
  - users and portfolio, admin adds stocks (roles), wallet top-up;
  - buy and sell with **price-time priority (FIFO at the same price, otherwise best price)**;
  - **partial fills with a match history**;
  - a **±20% price band**;
  - date-wise order history.
- **Elevator system for a tech park:**
  - multiple buildings, floors and elevators;
  - nearest-elevator selection via a **swappable strategy**;
  - bonus: damaged floors, power-cut behaviour, weight sensing.
  - **Rejected** with the feedback "SOLID and design patterns not used the way they expected; **each class should be in its own file**", even though the candidate used Strategy and Factory with constructor injection.

**HLD [V]**
- **Auto square-off service for intraday risk:**
  - live ticks at 1 M+/s, 10 M+ positions;
  - percentage triggers against the previous close;
  - send the exit order within milliseconds;
  - notify the user;
  - strict idempotency and high availability during market hours.
- **Migrate and aggregate stock candle data from cache to SQL.**
- HM round: **design a leaderboard**, plus culture-fit questions (collaboration, conflict) and a project deep dive.

**AI track [V]:** half of round 2 was a "deep discussion around AI/GenAI projects and understanding of LLMs". The candidate blamed weak AI/ML depth for the rejection.

**Stack [E]:** Java and Golang backend. https://www.hirist.tech/j/groww-backend-developer-javagolang-1522349

**Tip:** split the code into packages and files even in a timed MC, and name the patterns you use out loud. Learn the domain beforehand (order book, ledger, price ticks); the Oct 2026 candidate did.

---

## 9. Meesho (new)

**Reports**
- [V] SDE-2 backend, 4+ YOE (laid off from Zeta), offer Oct 2026, posted 5 Dec 2026. https://leetcode.com/discuss/post/8635313/meesho-sde-2-interview-experience-backen-oroj/
- [V] SWE (level not stated), about Mar 2026, **no offer** (PracHub, sourced from Interview Query). https://prachub.com/interview-experiences/meesho-software-engineer-interview-with-four-machine-coding-and-discussion-rounds-5020
- [E] SDE2 "Accepted" (older, about 2022): MC/LLD 2.5 h on **Tic-Tac-Toe with options**, then HM 40 min. https://leetcode.com/discuss/interview-question/2019021/meesho-sde2-accepted
- [E] Late 2024: OA with 3 DSA (2 medium, 1 hard), then a 90-min LLD MC, then a resume round.
- [E] 2023 SDE-2: MC to implement a **distributed queue**; a React table LLD round on the frontend track.
- [E] Glassdoor SDE-3, Aug 2025: MC, then an HLD+LLD and projects round. Other snippets: a **car-pooling** build (intern), **gym management** design, delivery cost minimisation, a LeetCode-hard graph + DP problem.
- [E] Data Scientist-1, May 2025 (came through Meesho's Data Challenge). https://leetcode.com/discuss/post/6746173/

**Loop, SDE-2 [V]**
1. **OA:** 3 questions (arrays, DP, graphs), medium to hard.
2. **DSA:** **Number of Visible People in a Queue** (LC 1944 [E], monotonic stack) and **Find the Longest Equal Subarray** (LC 2831 [E], sliding window), both "similar to".
3. **LLD / MC: Design Blinkit**, plus SOLID, patterns and extensibility.
4. **HLD: Twitter news feed** (push vs pull, caching, queues, sharding, fault tolerance).
5. **Managerial + bar raiser:**
   - current architecture, biggest challenge;
   - production issues, technical disagreements;
   - why Meesho, why change.

**PracHub loop [V]:** MC first, then a medium DSA round, then a medium-hard DSA round (trees and graphs), then a manager round (resume, system design, scaling). Design prompts across the rounds were an **order cart**, **food ordering** and a **parking system**.

**Stack [E]:** Java and Go, Kafka, Redis and Dragonfly, ScyllaDB, MySQL, MongoDB, GCP. https://jobs.lever.co/meesho/192d0071-a1dd-4fd3-8b39-731ddfd5ad27

---

## 10. Zeta (new; attribution caution)

LeetCode files every Zeta post under the tag **"Zeta Global"**, including a post whose author names **Zeta (Directi)** as the employer (6389691). The tag therefore can't separate the two companies:
- Zeta Global is a US martech company with India offices.
- Zeta (Directi) is the Bengaluru banking-tech company.

The AWS-heavy tech round (7187148) may still be Zeta Global. **Treat this section as medium-low confidence.**

**Reports**
- [V] SDE 2, posted 14 Sep 2025, "positive feedback but position filled". https://leetcode.com/discuss/post/7187148/zeta-sde-2-by-sy9q7b4hqv-6bk8/
- [V] SDE 2, posted 2 Nov 2025, **rejected** (could not show running code). https://leetcode.com/discuss/post/7321099/zeta-sde-2-rejected-by-anonymous_user-6cvl/
- [V] SDE 2 round 1, posted 17 Oct 2025, advanced. https://leetcode.com/discuss/post/7280587/zeta-sde-2-2025-by-anonymous_user-xc23/
- [V] **Zeta (Directi) SDE-1**, Bangalore, about 13 months' experience, posted 7 Feb 2025, **offer**. Frontend track:
  - R1: a medium sliding-window problem and **Car Pooling** (LC 1094 [E]);
  - R2: JavaScript (closures, promises, DOM, CSS positioning);
  - R3: React (hooks, debounce/throttle, lifecycle), then HR.
  - This is the only clearly Directi report found, and it is frontend. https://leetcode.com/discuss/post/6389691/zeta-directi-sde-1-bangalore-feb-2025-of-n6uj/
- [E] Glassdoor SDE II: 2 medium LC questions, 2 CS-foundation questions, and **3 LLD questions where a working solution is expected**; a frequently interrupting interviewer; an **Amazon locker** LLD (2021). https://www.glassdoor.co.in/Interview/Zeta-Software-Development-Engineer-SDE-II-Interview-Questions-EI_IE1533308.0,4_KO5,41.htm

**Questions [V]**
1. **Palindrome Partitioning II** (LC 132 [E]) and **Maximum Candies Allocated to K Children** (LC 2226 [E]).
2. Count 3-particle subsequences with alternating e/p (the "stable atom" problem). Follow-ups went from O(n³) to O(n²) to O(n) time with O(1) space by counting left and right of a centre element.
3. Tech round:
   - Redshift vs RDS vs Athena; partitioning pitfalls;
   - Lambda concurrency; EC2 vs Lambda;
   - service discovery, retries, intermediate storage;
   - SQL vs NoSQL (schema, ACID, scale);
   - Java trivia: breaking a singleton, polymorphism, where static variables live, serialization, stack memory.
4. SD: a **service discovery system** in 45 min: register/unregister, track instances, detect dead ones, reroute, load-balance. Follow-ups covered service vs instance level and how dependencies discover each other.
5. HM round: conflict with your manager; supporting your manager through attrition.
6. HM LLD: **airplane reservation across multiple airlines**.
7. LLD, 90 min: a **caller-ID and spam-blocking app (Truecaller)**:
   - registration and contact sync;
   - real-time caller ID, verification;
   - community spam reporting with categories and a spam confidence score;
   - privacy settings, subscription tiers;
   - search, call history, analytics, SMS spam filtering, business IDs.
   - Core requirements first. **The candidate built DAOs, models and services but no driver `main` to show the code running, and was rejected.**

---

## 11. Paytm (new)

**Reports**
- [V] SDE (level not stated), posted 17 Nov 2026, **offer** (30% hike). https://leetcode.com/discuss/post/8615170/paytm-interview-experience-3-rounds-sde-vl9cd/
- [V] **Paytm Money** Senior SWE backend, posted 15 Jan 2025, **rejected** in the final round; about 2 weeks from OA to final. https://leetcode.com/discuss/post/6283179/paytm-sde-2-by-anonymous_user-hazo/
- [V] Senior SWE (payment gateway), 3+ YOE Java/Spring, posted 11 Sep 2025, **offer** (declined because of the WFO policy). https://leetcode.com/discuss/post/7179026/paytm-interview-experience-senior-softwa-t66r/
- [E] SSE backend, Noida, Jan 2026: OA with Java and algorithm theory plus **Rotting Oranges** (LC 994), then a project deep dive. https://leetcode.com/discuss/post/7649720/paytm-interview-experience-sse-jan-2026-r44h2/
- [E] Glassdoor, Oct 2025, Noida: 3 rounds, all medium DSA, offer accepted.

**Questions [V]**
1. **Idempotency** and why it matters for payments; handling duplicate payment requests; **design a payment system**.
2. What happens when an index is created; why writes cost more with indexes.
3. Design a chat system; the system design of your current company.
4. SQL: Nth highest and second-highest salary.
5. Java:
   - HashMap vs HashSet;
   - why String is immutable and how that works internally;
   - garbage collection;
   - StringBuilder vs StringBuffer;
   - pointers in Java.
6. DSA:
   - a string rearrangement problem with no repeats;
   - **Unique Paths** (LC 62 [E]), **Search in Rotated Sorted Array** (LC 33 [E]), **Kth node from the end** (LC 19 family [E]);
   - **Longest Common Substring**;
   - a linked-list problem.
7. **Two threads printing odd and even numbers in sequence** (concurrency).
8. Spring Boot annotations, Stream API, lambdas, design patterns, authentication mechanisms, HTTP 3xx/4xx.
9. HLD: **design a Shiprocket-like system** (order management plus payments).
10. Resume deep dive: why each technology, what alternatives you considered, the business logic (for example, chat moderation rules).

**Pattern:** no machine coding seen. Questions are Java- and Spring-heavy with payments fundamentals. The easiest DSA bar of the group.

---

## 12. Ola / Krutrim (almost no data)

- [E] Glassdoor (Bengaluru, SDE intern): "asked about projects related to AI and ML"; the process took 1 day. https://www.glassdoor.ca/Interview/Krutrim-Interview-Questions-E9741167.htm
- [E] AmbitionBox lists only 3 Krutrim interviews, including a PM case question on cancellations and a **maximum subarray sum** (LC 53) question. https://ambitionbox.com/interviews/krutrim-ai-interview-questions
- [E] An Inc42 report says Ola stepped up hiring for Krutrim AI Labs amid exits. https://inc42.com/buzz/ola-steps-up-hiring-for-krutrim-ai-labs-amid-exits-report
- Also [E]: anonymous Blind posts make work-pressure allegations, which are unverified.
- **No usable loop.** Treat Krutrim as an unknown and ask the recruiter for the format.

---

## 13. Juspay (thin; probably a fresher track)

- [V] SDE, posted 21 Aug 2026; the outcome and the onsite design round were not described. https://leetcode.com/discuss/post/8473573/juspay-sde-27-lpa-interview-experience-b-yg2j/
  - The process had 7 rounds: OA (trees and graphs), then MCQs (aptitude, **physics**, OS, CS).
  - Then **Hackathon A: implement tree locking**, a lock/unlock/upgrade-style concurrency structure.
  - Then elimination round 1 (DSA, math puzzles, debugging), then elimination round 2 (a **CP-level graph** problem).
  - Then **Hackathon B: make tree locking optimised and thread-safe**, which became more than 7 hours of discussion.
  - Last, an onsite system design + culture round.
- [E] Glassdoor 2025–26: OS fundamentals, **socket programming**, concurrency, multithreading, graphs, HLD; difficulty 3/5. https://www.glassdoor.com/Interview/JUSPAY-Software-Development-Engineer-Interview-Questions-EI_IE1102352.0,6_KO7,36.htm
- **Haskell and PureScript** came up only in PM reviews [E]. No SDE report mentions Haskell.

---

## 14. AI / GenAI signals across these companies

**No complete AI-engineer interview loop with questions was found at any of the 12 companies.** These are the signals that exist:

| Company | Signal | Tag |
|---|---|---|
| Razorpay | SDE2 OA has **15 timed MCQs on RAG, temperature, top-p, top-k**; the LLD part **allows an AI code assistant** | [V] 7273127 |
| Razorpay | Lead AI Engineer JD: LLM routing, token economics, LiteLLM, Portkey, Langfuse, LangChain | [E] JD |
| CRED | Screen asks how you use AI tools; design round is "AI-native"; 24 h prototype with AI allowed; HM asks about **attention and the Transformer paper**, and whether you read lab research | [V] 7463243 |
| Zomato | Interviewer from the **GenAI team**; "DB choices for AI agents"; LLM token limits for long transcripts probed in a project deep dive | [V] 8434690, 7206483 |
| Flipkart | **AI Engineer** track: OA → HM → **AI Design** → **machine coding** (candidate unsure whether MC is AI/NLP orchestration or pure LLD) | [V] 7687848 |
| Groww | AI/LLM intern track: half a round on GenAI projects and LLM understanding | [V] 7311827 |
| Swiggy | Bengaluru SWE interview topics included AI agents, LangGraph, LLMs, DL, backend, SD | [E] Glassdoor |
| PhonePe | MC instructions **forbid AI tools** | [V] 8547106 |
| Meesho | AI Engineer prep guide (aggregator): DSA, SQL, ML systems, experimentation | [E] interviewquery |

**What this means [E]:** even at product companies, AI-engineer candidates still face the **standard MC, DSA and HLD gauntlet**. The AI-specific layer is added on top:
- GenAI fundamentals MCQs (Razorpay);
- transformer internals (CRED);
- AI system design (Flipkart);
- project deep dives on LLM limits (Zomato, Groww).

---

## 15. Machine-coding / LLD problem pool

"Known" means the problem is already in the earlier notes. "+" marks a new finding.

| # | Problem | Companies (tag) | Key twist |
|---|---|---|---|
| 1 | Splitwise / expense sharing (groups) | Flipkart (known), Razorpay (known), **Groww [V] 2025** | simplify debts, groups |
| 2 | **BNPL credit system** | **Flipkart [V] 2026** | credit limit, dues, 30-day DELAYED status, blacklist, concurrency |
| 3 | **Stock broker + order matching** | **Groww [V] 2026** | price-time priority, partial fills, ±20% price band |
| 4 | **Elevator system (multi-building)** | **Groww [V] 2026** | swappable selection strategy |
| 5 | Food ordering / Blinkit / order cart | Flipkart (known), **Meesho [V] (Blinkit, cart, food ordering)**, **Swiggy cart [V] (inventory, discount, payment, notification)** | inventory, restaurant selection strategy |
| 6 | **Inventory management (Instamart)** | **Swiggy [V] 2026** | race conditions, flash-sale locks |
| 7 | Flight booking / flight management | Flipkart (known), **CRED [V] (plus a 24 h prototype)**, airplane reservation at **Zeta [V]** | seat locks, 1-stop search, multi-airline |
| 8 | Customer issue resolution / helpdesk routing | **PhonePe [V] + [E]** | agent assignment strategy |
| 9 | **Logger library** | **PhonePe [V]** (6 h take-home) | levels, sinks, extensibility |
| 10 | To-do list | **PhonePe [V]** | then optimise brute-force functions |
| 11 | Hackathon platform | PhonePe [V] (SDE-III) | — |
| 12 | In-memory search engine (blog) | **Razorpay [V] ("frequently asked")** | inverted index, ordering |
| 13 | **Git-like VCS** | **Razorpay [V] OA** | commands, extensibility; AI allowed |
| 14 | Rating system, survey service | Razorpay (known) | — |
| 15 | In-memory DB / SQL DB with indexes | CRED [E] 2021, Razorpay [E] 2024 | primary and secondary indexes |
| 16 | Key-value cache / multi-level cache / transactional KV store | CRED [E], PhonePe [E] | eviction, transactions |
| 17 | **Metrics engine on a boilerplate codebase** | **CRED [V]** | latency, throughput, error rate; extend to p90 |
| 18 | Scheduler: call an endpoint at intervals / task scheduler with workers | CRED [E] 2021, Flipkart [E], Razorpay HLD (known) | retries, threads |
| 19 | Rate limiter (sliding window, leaky bucket) | Swiggy [V] 2025 (coded in the bar-raiser round) | — |
| 20 | Vending machine | Swiggy [V] 2025 | state pattern |
| 21 | Parking lot | Meesho [V], PhonePe [E] | — |
| 22 | Snake & food (O(1)) / Snake & Ladder | **Zomato [V]**, PhonePe [E] | deque + set |
| 23 | Tic-Tac-Toe (configurable) | Meesho [E] (old) | — |
| 24 | **Caller ID & spam blocking (Truecaller)** | **Zeta [V]** | must demo with a driver |
| 25 | Amazon locker | Zeta [E] (2021) | — |
| 26 | Restaurant menu with configurable items / banner frequency schema | **Zomato [V]** | schema-level LLD |
| 27 | LFU / LRU cache | **Zomato [V]** | O(1) |
| 28 | Pub-sub / notification system | PhonePe [E], Flipkart (known) | — |
| 29 | Wallet / credit tracker, order management, vehicle rental | PhonePe [E] | — |
| 30 | Distributed queue, car pooling, gym management | Meesho [E] | — |
| 31 | Microprocessor/registers, file manager | CRED [E] | command pattern, composite pattern |
| 32 | **Tree locking (thread-safe)** | **Juspay [V]** | concurrency |
| 33 | Property management, phonebook | Flipkart (known / [E]) | — |
| 34 | Battleship (OA) | PhonePe [E] | — |

**How machine-coding rounds are graded (consistent across Flipkart, PhonePe, Groww, Zeta, CRED; all [V])**
1. Working, demo-able code with a driver `main`. Not showing a run was fatal at Zeta.
2. Clean layering into models, services, DAO/repository and strategies. Groww penalised a single-file submission.
3. Strategy and Factory patterns, named explicitly.
4. Custom exceptions; no crash on bad input (Flipkart).
5. **A concurrency follow-up in the review** (Flipkart, PhonePe, Swiggy).
6. Live extension with a new requirement or strategy (Flipkart, PhonePe).
7. Spend 10–15 minutes on requirements first.

**Language:** no report states a language rule. Every code sample seen was Java. PhonePe's MC is done in a local IDE and submitted as a zip. Groww offered a "choice of IDE". **Python is unconfirmed everywhere; ask the recruiter.**

---

## 16. Cross-company most-asked DSA and HLD

**DSA patterns (frequency across the reports read)**
1. **Graphs** (BFS/DFS with twists): Flipkart OA, PhonePe, Meesho OA, Juspay, Paytm (Rotting Oranges).
2. **DP:**
   - Distinct Subsequences (LC 115), Palindrome Partitioning II (LC 132 [E]), Burst Balloons (LC 312 [E]);
   - Unique Paths (LC 62 [E]), a Zomato hard DP, subset-sum count (Swiggy [E]).
3. **Binary search on the answer:**
   - House Robber IV (LC 2560 [E], Flipkart), Max Candies (LC 2226 [E], Zeta);
   - kth of two sorted arrays (LC 4 family, Flipkart), rotated array (LC 33/153, Paytm, Swiggy);
   - PhonePe group testing.
4. **Sliding window / monotonic stack/deque:** LC 1004 (Groww), LC 239 (PhonePe), LC 1944 (Meesho), LC 2831 (Meesho).
5. **Hashing + prefix sums:** Groww desirable subarray, Zeta e/p counting.
6. **Trees:** zigzag level order (LC 103, Flipkart ×2), mirror/symmetric (PhonePe), kth from end (LL, Paytm).
7. **Heaps / greedy:** LC 358 (Groww), two-heap quantiles (Zomato).
8. **Design-flavoured DSA:** LFU/LRU (Zomato), RandomizedSet (LC 380, Swiggy [E]).
9. **Story-wrapped problems** (PhonePe, Flipkart): practise restating the problem before solving it.

**HLD prompts seen**
- Flash sale with no over- or underselling (Flipkart [V])
- Shazam (PhonePe [V])
- Real-time order feed with SLAs (PhonePe [V])
- Intraday auto square-off with 1 M ticks/s (Groww [V])
- Candle data cache-to-SQL migration (Groww [V])
- Leaderboard (Groww [V])
- Twitter news feed (Meesho [V])
- InDrive-like, driver-priced rides (CRED [V])
- Flight booking with cross-platform double-booking (CRED [V])
- Service discovery (Zeta [V])
- Payment system with idempotency (Paytm [V])
- Chat system (Paytm [V])
- Shiprocket (Paytm [V])
- Instamart warehouse (Swiggy [E])
- Design LeetCode (Flipkart [E])
- Zepto, notification service, scheduler with retries, subscriptions (Razorpay, known)

**Recurring HLD themes:**
1. Concurrency and locking (inventory, seats, credit).
2. Idempotency.
3. Kafka consumer lag and throughput.
4. Redis internals, hot keys, thundering herd.
5. Push vs pull feeds.
6. Sharding.
7. Microservice patterns (Saga, CQRS, circuit breaker).

**Fundamentals asked as deep-dives:** Redis single-threading; Kafka consumer scaling; DB index internals and why writes cost more; LSM trees and SSTables; SQL vs NoSQL; connection pooling; GC; Java String immutability.

**Behavioural / HM themes:**
- project deep dive with "why X over Y";
- on-call and production incidents;
- CI/CD;
- conflict with a manager or peer;
- ownership;
- why this company, why change;
- self-rating (CRED).

---

## 17. Timelines and rejection reasons [V]

**Timelines**
- Swiggy: about 8 weeks end to end.
- Flipkart: offer 2–3 weeks after HM, or 1–2 weeks after an offline drive.
- Paytm Money: about 2 weeks.
- Groww: next-day scheduling; a week's delay on request.
- PhonePe: a week or more between HLD and HM, with reschedules.

**Rejection reasons reported**
- Groww: patterns and SOLID "not as expected", single file.
- CRED: shallow fundamentals and name-dropping.
- Zeta: no running demo.
- PhonePe: failed the binary-search group-testing problem; ghosted after DSA; rejected after HM with no feedback.
- Zomato: Redis/Kafka/SQL/LLD round.
- Position-closed after positive feedback: CRED, Zeta.

---

## 18. Gaps

1. **Source mix:** heavily LeetCode Discuss. **GFG, AmbitionBox, Glassdoor and r/developersIndia were not read page by page**; only snippets are used ([E]). GFG mostly covers campus hiring and was not mined.
2. **Level mismatch:** most loops are SDE-2 at 3–4+ YOE. SDE-1 data at 1–2 YOE exists only for Zomato (×2), CRED (×1) and the Groww intern. The real 2027 bar for a 1.5-YOE AI engineer may be the SDE-1 loop.
3. **AI-engineer loops:** none fully documented. The Flipkart AI Engineer "AI Design" and "AI machine coding" content is unknown. No Swiggy, Meesho or PhonePe ML/GenAI interview reports were read.
4. **Krutrim:** effectively no data. **Juspay:** one fresher-like report. **CRED:** only 2 recent reports. **Swiggy:** 2 read, the rest snippets. **Zeta:** company attribution uncertain (Zeta Global vs Zeta/Directi).
5. **Language policy:** no source confirms whether **Python is allowed** in machine coding. All samples were Java.
6. **AI-tool policy:** known only for PhonePe (banned), Razorpay OA (allowed) and CRED take-home (allowed). Flipkart, Groww, Meesho and Swiggy are unknown.
7. Flipkart's two BNPL reports may be one source.
8. JD tech stacks are from [E] job-board snippets: PhonePe Java/Kafka; Meesho Java/Go, Kafka, ScyllaDB, GCP; CRED Go/Java; Groww Java/Go. Not verified against live postings in this pass; see `live_jd_signals_indeed_naukri.md`.
