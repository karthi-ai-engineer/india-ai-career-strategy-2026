# START HERE: My 6-Month Plan (18 Jan → 4 Jul 2027)

> **This is the only file you need.** Open it, find this week, and do the boxes. Tick each `[ ]` as you finish it.
> The research behind it lives in other folders. You don't need to read them.

---

## 1. The goal (one line)

**Get an offer by June–July 2027 as an Applied AI Engineer / Forward Deployed Engineer (or SDE-2) in India, paying ₹30L+.**

You will apply to three kinds of jobs. These are the only things they test:

| Job type | Examples | What the interview tests |
|---|---|---|
| **AI Engineer** (main) | Mastercard, Amex, SAP, MSD, Sarvam, 100ms, Qure.ai | RAG pipeline · your project deep dive · agent design · evals · 1 DSA problem |
| **Forward Deployed Engineer** (main) | Databricks, Snowflake, Oracle, Darwinbox, Telnyx, startups | Practical coding · breaking a vague business problem into a plan · talking to a "customer" · AI system design |
| **SDE-2** (stretch) | Amazon, Microsoft, Google, Flipkart, PhonePe, Groww, Razorpay | DSA (2–3 rounds) · 90-min machine coding · system design · behavioural |

So every week you train **6 things**: DSA · AI/agentic concepts · LLD (machine coding) · HLD (system design) · your project · interview skills (stories, mocks, applying).

---

## 2. Your week (20 hours)

| Day | Time | What you do |
|---|---|---|
| **Mon** | 2 h | 15 min flashcards · **DSA** 1 h 45 (re-solve due problems first, then new ones) |
| **Tue** | 2 h | 15 min flashcards · **AI concept** 1 h 30 · 15 min: say one interview story out loud |
| **Wed** | 2 h | 15 min flashcards · **DSA** 1 h 45 |
| **Thu** | 2 h | 15 min flashcards · **LLD** (weeks 1–6) / **HLD** (week 7 onward) 1 h 45 |
| **Fri** | 0 h | **Rest.** On a bad day, do the 30-min minimum (§4) |
| **Sat** | 6 h | **DSA** 1 h 30 · **LLD drill** 2 h (timed) · **AI coding** 1 h · **Project** 1 h 30 |
| **Sun** | 6 h | **AI** 1 h 15 · **SQL/CS** 15 min (from week 7) · **LLD/HLD** 1 h (redo / design out loud) · **Project** 1 h 30 · **Mock interview** 1 h · **Weekly review** 1 h |

> Busy job week? Do Mon–Thu, plus Sat **or** Sun. Never skip two days in a row.

## 2b. The whole plan on one screen

| Wk | Dates | DSA pattern | AI / agentic | LLD drill | HLD | Career |
|---|---|---|---|---|---|---|
| 1 | 18 Jan | Hashing | LLM basics, attention | OOP in Python | — | Project story v1 |
| 2 | 25 Jan | Two pointers | Prompting, JSON, tool calling | SOLID + 5 patterns | — | Stories 1–2 |
| 3 | 1 Feb | Sliding window | RAG 1: chunking, embeddings | Concurrency + Parking lot | — | Start RAG project |
| 4 | 8 Feb | Stack | RAG 2 + AI design #1 | Splitwise | — | Day-job deep dive |
| 5 | 15 Feb | Binary search | Agents 1: ReAct, tools | Snake & Ladder | — | Stories 7–8 |
| 6 | 22 Feb | Linked list + LRU | LangGraph | LRU/LFU cache | — | ✅ Checkpoint 1 · first peer mock |
| 7 | 1 Mar | Trees 1 | Evals 1: metrics | KV store | Basics 1 | Resume v1 |
| 8 | 8 Mar | Trees 2 + heaps | Evals 2: LLM judge | Food ordering | Basics 2 + framework | Resume final |
| 9 | 15 Mar | Intervals + greedy | Hybrid search + rerank | BookMyShow | URL shortener | 🚀 **Apply Wave 0–1** |
| 10 | 22 Mar | Graphs 1 | Access control + RAG design | Cab booking | Rate limiter | ✅ Checkpoint 2 |
| 11 | 29 Mar | Topo sort + union-find | Guardrails | Wallet | Notifications | Build 1 done |
| 12 | 5 Apr | DP 1-D | Multi-agent + support design | Rate limiter | BookMyShow | Start Build 2 |
| 13 | 12 Apr | DP 2-D + backtracking | MCP | File system | Food delivery | 🚀 **Apply Wave 2** |
| 14 | 19 Apr | Shortest path + trie | Cost, caching, FastAPI | Task scheduler | Flash sale | ✅ Checkpoint 3 |
| 15 | 26 Apr | Amazon set | LLM gateway (75-min build) | = gateway | Payments | 🚀 **Apply Wave 3** |
| 16 | 3 May | Microsoft set | Fine-tuning + serving | Circuit breaker | Chat | Build 2 done |
| 17 | 10 May | Google/Uber set | AI mock + rebuilds | Timed redo | News feed | Loops |
| 18 | 17 May | Flipkart/PhonePe set | AI mock + FDE role-play | Peer mock | Stock alert | Loops |
| 19 | 24 May | Mixed timed | AI mock | Weakest redo | Atlassian tagging | Finals |
| 20 | 31 May | Mixed timed | AI mock | Full mock | Distributed cache | ✅ Checkpoint 4 |
| 21–24 | 7 Jun–4 Jul | Maintenance | Mocks | Mocks | Mocks | Offers · negotiate · resign |

**Totals by July:** ~88 core problems + ~40 in timed mixed sets + bonus ≈ **130–170 problems, all reviewed** · 14 LLD drills · 12 HLD designs · 6 AI designs · 2 finished projects · 10 stories.

---

## 3. How to study (from the research; follow it exactly)

**The 6 rules**
1. **Test yourself; don't re-read.** Close the notes and re-solve, re-draw or explain from memory. *(This has the strongest evidence of any study method.)*
2. **Come back later.** Re-solve problems on a schedule (below). Cramming fades.
3. **Try first, with a time limit.** Easy 15 min / Medium 25 min / Hard 40 min. Stuck at minute 15? Take one hint. Still stuck at the limit? Read the solution, close it, and **re-code it from a blank file right away.**
4. **Explain out loud** as if an interviewer is listening. Interviews grade your talking too.
5. **Build something tiny for every AI concept.** 50–150 lines beats reading 3 articles.
6. **Quality over count.** About 150 problems, each properly reviewed, beats 400 skimmed.

**The DSA loop (one problem)**
1. Write the input, output and 2 edge cases (3 min).
2. Say the brute force and its Big-O, then name the pattern ("sorted array + pair → two pointers") (7 min).
3. Code it in Python (15 min).
4. Test by hand, then submit.
5. Log it in your tracker with a colour:
   - 🟢 solved alone
   - 🟡 needed a hint, or was slow
   - 🔴 needed the solution

**Re-solve schedule (do these BEFORE new problems)**

| Colour | Re-solve on |
|---|---|
| 🔴 | Day 1, Day 4, Day 11 (re-code from blank) → Day 30 (just say the approach) |
| 🟡 | Day 3 (re-code) → Day 14 (just say the approach) |
| 🟢 | Day 7 (just say the approach), then done |

**The AI concept loop:** read 1 good source → write 5 notes in your own words → code a tiny demo → explain it in 2 minutes, recorded → make 3 flashcards.

**The design loop (LLD/HLD):** attempt it yourself on a timer → compare with a good answer → note what you missed → **redo it from blank 3 days later.**

---

## 4. Bad days and missed weeks

- **Minimum day (30 min):** 10 min flashcards + 1 due re-solve (or explain one concept for 2 min). That counts as a success.
- **Real interview this week?** Do your re-solves, prepare for that company (its question list + "why this company"), and **skip that week's new LLD drill and project work**. Real loops count as your mocks.
- **Unfinished items** roll into Weeks 19–24, which are deliberately light.
- **Missed a week?** Don't try to do two weeks at once.
  1. First day back: clear overdue re-solves only (max 2 h).
  2. Skip the missed week's new problems.
  3. Join the plan at the **current** week.
  4. Never skip mocks or re-solves; skip the "bonus" items first.

---

## 5. Setup week: 11–17 Jan (before Week 1)

- [x] Make a Google Sheet with 4 tabs: **DSA tracker**, **Mistake log**, **Stories**, **Applications** (templates in §9)
- [x] Install **Anki** (flashcards app). Settings: max 10 new cards/day
- [x] Make a free **neetcode.io** account and a **LeetCode** account
- [x] Make 3 GitHub repos: `concepts/` (tiny AI demos), `lld/` (machine-coding drills), `rag-project/` (your main project)
- [x] Python refresher, 1 h: `collections` (Counter, defaultdict, deque), `heapq`, `bisect`, sorting with `key=`, `@dataclass`, `abc`
  - Search + read: Python docs for `collections` (Counter.most_common, defaultdict(list), deque popleft/appendleft) · `heapq` is a min-heap only (push `-x` for a max-heap; `heapq.nlargest`) · `bisect_left` vs `bisect_right` · Python wiki "TimeComplexity" (cost of list / dict / set operations)
- [x] Baseline test: 3 LeetCode mediums you've never seen, 25 min each, no help. Write down your times. (We compare in Week 10.)
- [ ] Read your Tokyo job contract: **notice period**, bonus date, any vesting dates
- [ ] Write 10 story titles from your work (list in §8)

---

# THE 24 WEEKS

Notes on this section:
- **DSA "Core"** = must do. **"Bonus"** = only if you have time.
- `LC 1` = LeetCode problem number 1. Search the number on leetcode.com. Stuck after 25 min? Read the top-voted post in the **Solutions** tab (free; the Editorial tab is often Premium), then close it and re-code from memory.
- † = LeetCode Premium. Solve the free version on neetcode.io instead.

---

## PHASE 1: FOUNDATION (Weeks 1–6, 18 Jan – 28 Feb)
*Goal: DSA patterns, LLM + RAG + agent basics, OOP/design patterns, and the first version of your RAG project.*

### Week 1 · 18–24 Jan · Hashing · LLM basics · OOP

**DSA: Arrays & Hashing** (idea: use a dict/set to remember what you've seen, so you get O(1) lookups)
- **Core** (do all):
  - [ ] LC 217 Contains Duplicate
  - [ ] LC 242 Valid Anagram
  - [ ] LC 1 Two Sum
  - [ ] LC 49 Group Anagrams
  - [ ] LC 347 Top K Frequent Elements
  - [ ] LC 238 Product of Array Except Self
- *Bonus (only if time):* LC 128 Longest Consecutive Sequence · LC 169 Majority Element · LC 387 First Unique Character

**AI: How LLMs work (tokens, attention, context window)**
- [ ] Learn: how an LLM turns text into the next token
  - Tokenization: BPE (byte-pair encoding), token ids, why Tamil and Japanese text needs more tokens than English
  - Embeddings: token id → vector · positional encoding (sinusoidal vs RoPE)
  - Decoder-only transformer: a stack of blocks = self-attention + feed-forward (MLP) + residual connections + layer norm
  - Next-token prediction: logits → softmax → sampling, one token at a time (autoregressive)
  - Encoder (BERT, understanding) vs decoder (GPT, generation) vs encoder-decoder (T5)
  - Pre-training vs instruction tuning (SFT) vs RLHF, one line each
- [ ] Learn: self-attention, step by step
  - Query, Key, Value: score = Q·Kᵀ / √d_k → softmax → weighted sum of V
  - Why divide by √d_k · causal mask (a token can't look at future tokens)
  - Multi-head attention: why several heads instead of one
  - Attention cost grows with n² (context length): why long prompts are slow and expensive
  - Context window limits · "lost in the middle" (models use the start and end of a long prompt better than the middle)
- [ ] Skim: [The Illustrated Transformer](https://jalammar.github.io/illustrated-transformer/) · [Claude: context windows](https://platform.claude.com/docs/en/build-with-claude/context-windows)
- [ ] Code: count tokens per word in English vs Tamil with `tiktoken`
- [ ] Code: self-attention in numpy (with a causal mask)
- [ ] Code: `fit_to_budget(chunks, max_tokens)`
- [ ] Say out loud: *What is a token? · Explain self-attention simply · Encoder vs decoder? · What is a context window / "lost in the middle"?*

**LLD: OOP in Python**
- [ ] Learn: classes, ABC interfaces, composition over inheritance, `@dataclass`, `Enum`, custom exceptions
  - Read: [Hello Interview OOP](https://www.hellointerview.com/learn/low-level-design/in-a-hurry/oop-concepts) · [Real Python: inheritance vs composition](https://realpython.com/inheritance-composition-python/)
- [ ] Practice: a small **Library system**: `Book`, `Member`, `BookStatus` enum, a `FinePolicy` interface with 2 versions, `borrow()`/`return()`, `BookNotAvailableError`, and a `main.py` that runs it

**Project**
- [ ] Start your **"project story"**: a one-page write-up of your best real work in Tokyo covering the problem, architecture, your part, why each choice, the numbers, and what you'd change. (The #2 most-asked interview question. You'll improve it every week.)

**Interview skills**
- [ ] Self-mock: 1 unseen medium, 35 min, screen-recorded while talking. Watch the first 5 min back.

**End-of-week check:** Can I explain attention in 60 seconds without notes? Why is composition better than inheritance for a parking lot?

---

### Week 2 · 25–31 Jan · Two pointers · Prompting & tool calling · SOLID + patterns

**DSA: Two Pointers** (idea: two indexes moving towards each other or together, usually on a sorted array)
- **Core** (do all):
  - [ ] LC 125 Valid Palindrome
  - [ ] LC 167 Two Sum II
  - [ ] LC 15 3Sum
  - [ ] LC 11 Container With Most Water
  - [ ] LC 283 Move Zeroes
- *Bonus (only if time):* LC 75 Sort Colors · LC 26 Remove Duplicates · LC 31 Next Permutation · LC 42 Trapping Rain Water (hard)

**AI: Sampling, prompting, JSON output, tool calling**
- [ ] Read: [HF: How to generate text](https://huggingface.co/blog/how-to-generate) · [Claude: prompting best practices](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices) · [Claude: tool use](https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview)
- [ ] Code: temperature, top-k and top-p from scratch
- [ ] Code: extract invoice fields into a Pydantic model, with 1 retry on bad JSON
- [ ] Code: a full **tool-calling loop** (`get_weather` tool)
- [ ] Code: zero-shot vs 3-shot on 10 support tickets; compare accuracy
- [ ] Say out loud: *Temperature? Top-k vs top-p? Is temperature 0 deterministic? How do you get reliable JSON? How does tool calling work, and who actually runs the tool?*

**LLD: SOLID + the 5 patterns that matter**
- [ ] Learn: the 5 SOLID rules · **Strategy, Factory, Observer, State, Singleton** (skim Builder, Decorator, Command)
  - Read: [Real Python: SOLID](https://realpython.com/solid-principles-python/) · [refactoring.guru (Python)](https://refactoring.guru/design-patterns/python)
  - Understand: Strategy = swap an algorithm · Factory = hide which class gets created · Observer = notify subscribers · State = behaviour changes with the object's state · Singleton = one shared instance (and why it makes testing harder)
  - Know the difference: Strategy vs State (who chooses the switch: the caller or the object itself)
- [ ] Practice: write each of the 5 patterns from memory (15–25 lines each). Then improve the Library: a new fine rule = 1 new class (Strategy); notify members when a reserved book returns (Observer)

**Project**
- [ ] Project story v2: add numbers (latency, accuracy, users, cost)

**Interview skills**
- [ ] Write STAR stories #1 and #2 (§8). Say each out loud in under 2 minutes.

**End-of-week check:** Where would I replace an `if/elif` chain with Strategy, and which SOLID rule does that satisfy?

---

### Week 3 · 1–7 Feb · Sliding window · RAG basics · Concurrency + first drill

**DSA: Sliding Window + Prefix Sum** (idea: grow and shrink a window instead of re-checking every subarray)
- **Core** (do all):
  - [ ] LC 121 Best Time to Buy and Sell Stock
  - [ ] LC 3 Longest Substring Without Repeating Characters
  - [ ] LC 424 Longest Repeating Character Replacement
  - [ ] LC 560 Subarray Sum Equals K
  - [ ] LC 1423 Maximum Points You Can Obtain from Cards
- *Bonus (only if time):* LC 904 Fruit Into Baskets · LC 76 Minimum Window Substring (hard) · LC 239 Sliding Window Maximum (hard)

**AI: RAG part 1 (pipeline, chunking, embeddings, cosine)**
- [ ] Learn: the RAG pipeline end to end
  - Two paths: **ingestion** (load → clean → chunk → embed → store with metadata) and **query** (embed the question → retrieve top-k → build a prompt with sources → generate → cite)
  - Chunking: fixed size with overlap · recursive character splitting · by headings · semantic chunking · the chunk-size trade-off (too small = no context, too big = noisy)
  - Embeddings: dense vectors · the same model for documents and questions · dimensions · normalising vectors
  - Similarity: cosine vs dot product vs Euclidean (cosine = dot product of normalised vectors)
  - Top-k, and what to do when nothing relevant comes back
  - Why RAG instead of pasting everything into the prompt: cost, fresh data, citations, context limits
- [ ] Read: [Pinecone: chunking strategies](https://www.pinecone.io/learn/chunking-strategies/) · [Pinecone: vector similarity](https://www.pinecone.io/learn/vector-similarity/)
- [ ] Code: PDF loader that outputs `{text, source, page}`
- [ ] Code: `chunk_fixed()` and `chunk_by_headings()` from scratch
- [ ] Code: **cosine similarity + top-k by hand in numpy** (this was asked at Deloitte)
- [ ] Code: embed 20 sentences with sentence-transformers
- [ ] Say out loud: **"Explain the full RAG pipeline step by step"** (the #1 most-asked question; get it under 2 min) · *Which chunking strategy and why? Tables? Walk through the cosine maths*

**LLD: Concurrency + Drill 1 (Parking lot)**
- [ ] Learn: why Python still needs locks despite the GIL · `Lock`, `RLock`, `Condition`, `queue.Queue`, `ThreadPoolExecutor` · how to split 90 minutes
  - Read: [Real Python: threading](https://realpython.com/intro-to-python-threading/) · [Hello Interview: LLD delivery](https://www.hellointerview.com/learn/low-level-design/in-a-hurry/delivery)
- [ ] Practice: 10 threads doing `balance -= 1` without a lock → watch it break → fix it with a lock
- [ ] **Drill 1: [Parking lot](https://workat.tech/machine-coding/practice/design-parking-lot-qm6hwq4wkhp8)** (90 min timer, runnable `main`, one class per file)

**Project: start the RAG project** (your Week 3 code goes in here)
- [ ] `rag-project/`: loader + chunker + embeddings + cosine search on 30–50 real docs (English + Japanese if possible)

**Interview skills**
- [ ] Stories #3 and #4

**End-of-week check:** Python has a GIL, so why does `park()` need a lock?

---

### Week 4 · 8–14 Feb · Stacks · RAG part 2 + first AI design · Splitwise

**DSA: Stack / Monotonic Stack** (idea: a stack remembers "pending" items; a monotonic stack finds the next greater/smaller element)
- **Core** (do all):
  - [ ] LC 20 Valid Parentheses
  - [ ] LC 155 Min Stack
  - [ ] LC 739 Daily Temperatures
  - [ ] LC 496 Next Greater Element I
  - [ ] LC 735 Asteroid Collision
- *Bonus (only if time):* LC 394 Decode String · LC 22 Generate Parentheses · LC 402 Remove K Digits · LC 84 Largest Rectangle in Histogram (hard)

**AI: RAG part 2 (vector DB, HNSW, citations) + your first design answer**
- [ ] Read: [Pinecone: HNSW](https://www.pinecone.io/learn/series/faiss/hnsw/) (intuition only) · [Pinecone: what is a vector DB](https://www.pinecone.io/learn/vector-database/) · [Claude: citations](https://platform.claude.com/docs/en/build-with-claude/citations)
- [ ] Code: a `VectorIndex` class with insert / update / delete / search (Amazon asked this as an LLD)
- [ ] Code: **Mini RAG v1**: index + prompt with citations + JSON answer, tested on 5 questions
- [ ] Learn: how to answer an AI system design question · Read: [Chip Huyen: GenAI platform](https://huyenchip.com/2024/07/25/genai-platform.html) (first half)
  - Building blocks of a GenAI app: context construction (RAG) · input/output guardrails · model router / gateway · cache · orchestration · observability
  - Non-functional asks: latency (time to first token), cost per query, quality metrics, privacy
  - Ingestion path vs query path, and where evals sit (offline test set + online user feedback)
  - Usual deep dives: retrieval quality, hallucination, access control (ACL), scaling ingestion
- [ ] **AI design #1:** "Design a RAG chatbot over 1000 policy PDFs." Draw it on paper, explain for 15 min, record it. *(Template: clarify → metrics → ingestion path + query path → 2 deep dives → evals → cost/scale → risks)*
- [ ] Say out loud: *How does vector search work? What is HNSW? What do you store in the vector DB? How do you stop the model making things up?*

**LLD: Drill 2 (Splitwise)**
- [ ] **[Splitwise](https://workat.tech/machine-coding/practice/splitwise-problem-0kp2yneec2q2)**: 90 min. Split types EQUAL / EXACT / PERCENT using Strategy + Factory. Then add "simplify debts" (two heaps) in 30 min. Compare with [this Python solution](https://github.com/ashishps1/awesome-low-level-design/tree/main/solutions/python/splitwise)

**Project**
- [ ] Put Mini RAG v1 into `rag-project/` with a FastAPI `/ask` endpoint
- [ ] Write the **day-job deep-dive doc v1** (2 pages: problem, design, options you rejected, results, incidents, customer impact)

**Interview skills**
- [ ] Stories #5 and #6
- [ ] Make a list of 40 target companies (start from §7)

**End-of-week check:** Add a SHARE split type (2:1:1). Which files change? (Answer: 1 new class + 1 line in the factory.)

---

### Week 5 · 15–21 Feb · Binary search · Agents part 1 · Snake & Ladder

**DSA: Binary Search** (idea: halve the search space; also "binary search on the answer", e.g. the minimum speed that works)
- **Core** (do all):
  - [ ] LC 704 Binary Search
  - [ ] LC 33 Search in Rotated Sorted Array
  - [ ] LC 153 Find Minimum in Rotated Sorted Array
  - [ ] LC 875 Koko Eating Bananas
  - [ ] LC 981 Time Based Key-Value Store
- *Bonus (only if time):* LC 74 Search a 2D Matrix · LC 1482 Minimum Number of Days to Make m Bouquets · LC 410 Split Array Largest Sum (hard)

**AI: Agents part 1 (agent vs workflow, ReAct, tool design)**
- [ ] Read: [Anthropic: Building effective agents](https://www.anthropic.com/research/building-effective-agents) (the whole thing) · [Anthropic: writing tools for agents](https://www.anthropic.com/research/writing-tools-for-agents)
- [ ] Skim: [ReAct paper](https://arxiv.org/abs/2210.03629) (abstract + Figure 1) · [Plan-and-execute](https://www.langchain.com/blog/planning-agents)
- [ ] Code: **ReAct loop from scratch** with 2 tools (`search_docs` = your Mini RAG, `calculator`), a 6-step cap and a token budget
- [ ] Code: a flaky tool with timeout + retries + backoff
- [ ] Say out loud: **"Design an agent"** (#3 most-asked) · *When NOT to use an agent? ReAct vs plan-and-execute? How do you design a good tool?*

**LLD: Drill 3 (Snake & Ladder) + Tic-tac-toe**
- [ ] **[Snake & Ladder](https://workat.tech/machine-coding/practice/snake-and-ladder-problem-zgtac9lxwntg)** in 75 min (Dice as Strategy, `deque` for turns)
- [ ] **[Tic-tac-toe](https://workat.tech/machine-coding/practice/design-tic-tac-toe-smyfi9x064ry)** with an O(1) win check, 45 min

**Project**
- [ ] Add the ReAct agent to `rag-project/` as an `/agent` endpoint (optional), or polish the README

**Interview skills**
- [ ] Stories #7 and #8
- [ ] Redo AI design #1 from blank in 20 min

**End-of-week check:** How would my game support a dice that only rolls even numbers, without editing `Game`?

---

### Week 6 · 22–28 Feb · Linked lists + LRU · LangGraph · LRU/LFU drill

**DSA: Linked List** (idea: pointer tricks such as a dummy head, fast/slow pointers, and reversing)
- **Core** (do all):
  - [ ] LC 206 Reverse Linked List
  - [ ] LC 21 Merge Two Sorted Lists
  - [ ] LC 141 Linked List Cycle
  - [ ] LC 19 Remove Nth Node From End
  - [ ] LC 146 **LRU Cache** (top-2 most-asked problem!)
- *Bonus (only if time):* LC 2 Add Two Numbers · LC 143 Reorder List · LC 138 Copy List with Random Pointer · LC 23 Merge k Sorted Lists (hard)

**AI: Agents part 2 (LangGraph: state, reducers, checkpoints, human approval)**
- [ ] Learn: LangGraph core ideas
  - Graph = **State** (a TypedDict) + **Nodes** (functions that return state updates) + **Edges** (normal and conditional)
  - Reducers: how a node's update merges into state (overwrite by default; `operator.add` or `add_messages` to append)
  - `START` / `END`, and conditional edges for loops (plan → act → check → back to plan)
  - `compile()`, then `invoke` vs `stream` · the recursion limit, and why every loop needs a cap
  - Checkpointer + `thread_id` = memory across turns · `interrupt()` + `Command(resume=...)` = human approval
- [ ] Read: [LangGraph Graph API](https://docs.langchain.com/oss/python/langgraph/graph-api) (State, Reducers, Nodes, Edges, Recursion limit) · [interrupts](https://docs.langchain.com/oss/python/langgraph/interrupts)
- [ ] Code: 3-node graph `plan → act → check` with a step counter, an `operator.add` reducer, `recursion_limit=8`, and a caught `GraphRecursionError`. *(The default limit is now very high, so you must set your own caps.)*
- [ ] Code: memory with `InMemorySaver` + `thread_id`
- [ ] Code: `interrupt()` for refund approval, resumed with `Command(resume=...)`
- [ ] Say out loud: *What are LangGraph reducers and why? Is LangGraph even needed vs a plain loop? How do you add human approval? How do you stop a looping agent?*

**LLD: Drill 4 (LRU/LFU cache with pluggable eviction)**
- [ ] Build LRU with your **own** doubly linked list (no `OrderedDict`) → add LFU as a second policy (Strategy) → test with 8 threads hammering get/put

**Project**
- [ ] `rag-project/` v1: deployed (Docker + any cloud), README with an architecture diagram
- [ ] Read: [FastAPI: async/concurrency](https://fastapi.tiangolo.com/async/) · learn the Docker basics if Docker is new
  - Docker: image vs container · Dockerfile (`FROM`, `WORKDIR`, `COPY`, `RUN`, `CMD` vs `ENTRYPOINT`) · layer cache (copy `requirements.txt` first) · `.dockerignore` · ports (`-p 8000:8000`) · env vars · `docker compose` for app + database
- [ ] Say out loud (asked in ~10 reports): *async vs threads in Python? generators? decorators? FastAPI dependency injection + Pydantic? Docker CMD vs ENTRYPOINT? How do you deploy and roll back?*

**Interview skills**
- [ ] Stories #9 and #10
- [ ] **First peer mock** (DSA): Exponent Practice (free) or a friend

**✅ CHECKPOINT 1 (end of week 6):** ~31 core problems done and re-solved on schedule · Mini RAG works · RAG pipeline explained in under 2 min (recorded) · 10 story drafts.
*Behind?* Skip bonus items for 2 weeks. Keep the application date.

**End-of-week check:** Why is `get()` a *write* in an LRU cache, and what does that mean for locking?

---

## PHASE 2: INTERVIEW-READY (Weeks 7–10, 1 – 28 Mar)
*Goal: evals (your edge), the system-design basics, the resume, and **start applying in Week 9**.*

### Week 7 · 1–7 Mar · Trees 1 · Evals part 1 · KV store + HLD basics 1

**DSA: Trees (DFS/BFS)** (idea: recursion returns info from children; use a queue for level order)
- **Core** (do all):
  - [ ] LC 226 Invert Binary Tree
  - [ ] LC 104 Maximum Depth
  - [ ] LC 543 Diameter of Binary Tree
  - [ ] LC 102 Level Order Traversal
  - [ ] LC 199 Right Side View
  - [ ] LC 98 Validate BST
- *Bonus (only if time):* LC 230 Kth Smallest in BST · LC 103 Zigzag Level Order · LC 572 Subtree of Another Tree

**AI: Evals part 1 (golden set + retrieval metrics)**
- [ ] Read: [Hamel: Your AI product needs evals](https://hamel.dev/blog/posts/evals/) · [Pinecone: IR evaluation](https://www.pinecone.io/learn/offline-evaluation/)
- [ ] Code: label 20 Mini RAG answers (good/bad + reason)
- [ ] Code: `golden.jsonl` with 25 questions (5 deliberately out of scope)
- [ ] Code: **recall@k, precision@k, MRR, nDCG by hand** on your golden set
- [ ] Code: a `check_output()` function (Accenture asked this)
- [ ] Learn these formulas by heart:
  - recall@k = relevant found in top k ÷ all relevant
  - MRR = average of 1 ÷ (rank of the first relevant result)
  - nDCG = DCG ÷ ideal DCG
- [ ] Say out loud: **"How do you evaluate a RAG system?"** (split retrieval vs generation) · *How did you build your eval set?*

- [ ] **LLD: Drill 5 ([in-memory KV store](https://workat.tech/machine-coding/practice/design-key-value-store-6gz6cq124k65))**: 90 min, then add a secondary index + a mid-round change

**HLD: basics 1** (Thu + Sun)
- [ ] Learn: client-server, DNS, HTTP/REST vs gRPC vs WebSockets vs SSE, latency numbers, back-of-envelope maths, load balancers, horizontal scaling, stateless services
  - Read: [ByteByteGo: scale from zero to millions](https://bytebytego.com/courses/system-design-interview/scale-from-zero-to-millions-of-users) · [back-of-envelope](https://bytebytego.com/courses/system-design-interview/back-of-the-envelope-estimation)
  - Know by heart: memory read ~100 ns · SSD random read ~0.1 ms · round trip inside a data centre ~0.5 ms · disk seek ~10 ms · round trip across continents ~150 ms · 1 day ≈ 86,400 s ≈ 10⁵ s, so 1M requests/day ≈ 12 per second
- [ ] Practice: estimate QPS, storage/year and bandwidth for "3M orders/day, 2 KB each + 5 status updates" in 5 minutes

**SQL/CS (15 min, Sun):** SQL JOINs + GROUP BY/HAVING. Practise 3 problems from [LeetCode SQL 50](https://leetcode.com/studyplan/top-sql-50/)

**Project**
- [ ] Add the golden set + metrics script to `rag-project/` → first **eval table** in the README

**Interview skills**
- [ ] **Resume v1** (1 page, title "AI Engineer (Forward Deployed)", bullets as *action → system → number*)
- [ ] List 25 people for referrals (ex-colleagues, alumni, India AI community)

**End-of-week check:** When do I pick WebSockets vs polling vs SSE? One product example for each.

---

### Week 8 · 8–14 Mar · Trees 2 + heaps · Evals part 2 · Food ordering + HLD basics 2

**DSA: Trees 2 + Heaps** (idea: a heap gives the min/max fast, for "top K" and "median")
- **Core** (do all):
  - [ ] LC 236 Lowest Common Ancestor of a Binary Tree
  - [ ] LC 105 Construct Binary Tree from Preorder and Inorder
  - [ ] LC 215 Kth Largest Element
  - [ ] LC 621 Task Scheduler
  - [ ] LC 973 K Closest Points to Origin
- *Bonus (only if time):* LC 295 Find Median from Data Stream (hard) · LC 124 Binary Tree Maximum Path Sum (hard) · LC 297 Serialize and Deserialize Binary Tree (hard)

**AI: Evals part 2 (faithfulness, LLM-as-judge, CI gate)**
- [ ] Read: [Hamel: LLM-as-a-judge](https://hamel.dev/blog/posts/llm-judge/) · [Eugene Yan: LLM evaluators](https://eugeneyan.com/writing/llm-evaluators) (the biases part)
- [ ] Learn: RAG evaluation metrics (the RAGAS names)
  - Retrieval: **context precision** (are the retrieved chunks relevant and ranked high?) · **context recall** (did we retrieve everything the answer needs?) · recall@k · MRR
  - Generation: **faithfulness** (is every claim backed by the retrieved context?) · **answer relevancy** (does it actually answer the question?)
  - How faithfulness is scored: split the answer into claims → check each claim against the context → supported ÷ total
  - Golden dataset: question + reference answer + source doc · synthetic test sets and their limits
- [ ] Code: judge prompt `{pass, reason}` on your 20 labelled answers → **agreement % between you and the judge**
- [ ] Code: a `pytest` gate that fails if recall@5 or faithfulness drops
- [ ] Say out loud: *Faithfulness vs answer relevance? Judge biases (position, length, self-preference) and fixes? How do you know your judge is right? How do you know a prompt change is safe to ship?*
- [ ] **Checkpoint mock:** record the top 5 answers back to back: RAG pipeline · project walkthrough · design an agent · evaluate RAG · prevent hallucination

- [ ] **LLD: Drill 6 (Food ordering)**: order states with legal transitions (State pattern). [Reference](https://github.com/ashishps1/awesome-low-level-design/tree/main/solutions/python/fooddeliveryservice)

**HLD: basics 2 + the framework**
- [ ] Learn: caching (cache-aside, write-through, eviction, CDN), SQL vs NoSQL, indexes, replication, sharding, consistent hashing, CAP
- [ ] Learn the **framework**: requirements → estimates → API → data model → diagram → deep dives → bottlenecks
  - Read: [Hello Interview: core concepts](https://www.hellointerview.com/learn/system-design/in-a-hurry/core-concepts) · [delivery framework](https://www.hellointerview.com/learn/system-design/in-a-hurry/delivery)
- [ ] Practice: for wallet balance, chat messages, menu, sessions and order history, pick SQL/NoSQL, cache or not, strong or eventual consistency (one reason each)

**SQL/CS (15 min, Sun):** SQL window functions (ROW_NUMBER, RANK, running totals). 3 problems from SQL 50

**Project**
- [ ] Add the judge + CI gate to `rag-project/`
- [ ] Blog post #1: "How I evaluate my RAG system" (LinkedIn)

**Interview skills**
- [ ] **Resume final** (add the eval numbers)
- [ ] LinkedIn headline + "Open to work" (recruiters only)
- [ ] Start referral messages (3 lines + project link)

**End-of-week check:** Why does an index make writes slower? Why can replication show stale data?

---

### Week 9 · 15–21 Mar · Intervals + greedy · Hybrid search · BookMyShow + URL shortener · 🚀 START APPLYING

**DSA: Intervals + Greedy** (idea: sort by start/end, then sweep; greedy = take the locally best choice when you can prove it's safe)
- **Core** (do all):
  - [ ] LC 56 Merge Intervals (#1 most-asked!)
  - [ ] LC 57 Insert Interval
  - [ ] LC 435 Non-overlapping Intervals
  - [ ] LC 253 Meeting Rooms II †
  - [ ] LC 55 Jump Game
- *Bonus (only if time):* LC 134 Gas Station · LC 45 Jump Game II · LC 763 Partition Labels

**AI: Advanced retrieval 1 (BM25, hybrid, rerankers)**
- [ ] Learn: hybrid search and reranking
  - Why vectors miss exact terms (IDs, error codes, names) and keyword search misses synonyms
  - BM25: term frequency with saturation (k1) · document-length normalisation (b) · IDF (rare words count more)
  - Hybrid = BM25 + vector search, then fuse the two lists with **reciprocal rank fusion**: score = Σ 1 / (k + rank), k = 60
  - Bi-encoder (query and doc embedded separately: fast) vs **cross-encoder reranker** (reads query + doc together: slower, more accurate) → retrieve 50, rerank to 5
  - Measure every step: recall@k before and after reranking
- [ ] Read: [BM25 formula](https://en.wikipedia.org/wiki/Okapi_BM25) · [Pinecone: rerankers](https://www.pinecone.io/learn/series/rag/rerankers/)
- [ ] Code: **BM25 from scratch** (check it against `rank_bm25`)
- [ ] Code: `rrf()` (reciprocal rank fusion, k=60) → Mini RAG v2 = hybrid
- [ ] Code: cross-encoder reranker → **re-run your metrics for vector vs hybrid vs hybrid+rerank** and save the table (a great interview talking point)
- [ ] Say out loud: *Why isn't vector search enough? How do you merge scores? Bi-encoder vs cross-encoder? Why not rerank everything?*

- [ ] **LLD: Drill 7 (BookMyShow)**: seat hold with TTL + a lock per show. [Reference](https://github.com/ashishps1/awesome-low-level-design/tree/main/solutions/python/movieticketbookingsystem)

**HLD: Design #1 (URL shortener)**
- [ ] Learn: unique ID generation (UUID vs counter ranges vs Snowflake), base62
- [ ] Design it yourself for 45 min (out loud) → compare with [Hello Interview: Bitly](https://www.hellointerview.com/learn/system-design/problem-breakdowns/bitly) → redo in 3 days

**SQL/CS (15 min, Sun):** indexes, EXPLAIN, why a query is slow

**Project**
- [ ] Hybrid + reranker in `rag-project/`; update the README eval table

**🚀 Interview skills: APPLY**
- [ ] Apply to **10–15 jobs** (Wave 0 + Wave 1, §7): practice companies + roles that ask ≤2 years
- [ ] At every first recruiter call, ask: **(1) the list of rounds (2) AI tools allowed? (3) level (4) salary band (5) virtual or onsite**
- [ ] Mock #2: GenAI deep dive (a friend asks about your project for 30 min)

**End-of-week check:** Counter + base62 vs hash + collision check: which at 1,000 writes/s on 10 servers?

---

### Week 10 · 22–28 Mar · Graphs 1 · Access control + full RAG design · Cab booking + rate limiter

**DSA: Graphs (BFS/DFS)** (idea: grid = graph. BFS gives shortest steps; DFS explores and counts)
- **Core** (do all):
  - [ ] LC 200 Number of Islands
  - [ ] LC 695 Max Area of Island
  - [ ] LC 994 Rotting Oranges (asked in 3 Amazon loops)
  - [ ] LC 133 Clone Graph
  - [ ] LC 417 Pacific Atlantic Water Flow
- *Bonus (only if time):* LC 1091 Shortest Path in Binary Matrix · LC 127 Word Ladder (hard) · LC 815 Bus Routes (hard)

**AI: Advanced retrieval 2 (query rewriting, access control) + full RAG design**
- [ ] Read: [Jason Liu: improving RAG](https://jxnl.co/writing/2024/05/22/systematically-improving-your-rag/) · [Anthropic: contextual retrieval](https://www.anthropic.com/research/contextual-retrieval) (skim) · [GraphRAG overview](https://microsoft.github.io/graphrag/)
- [ ] Code: `rewrite_query(history, q)`
- [ ] Code: an **ACL filter** + test (an HR doc never shown to an engineer)
- [ ] **AI design #2 (45 min + 15 min review):** "Design RAG over a company's internal data with external tools and access control" (asked at Teradata)
- [ ] Say out loud: *Multimodal RAG with tables and images? Multi-hop questions? The right doc exists but the answer is wrong: debug it.*

- [ ] **LLD: Drill 8 (Cab booking)**: driver goes AVAILABLE → BUSY atomically. [Reference](https://github.com/ashishps1/awesome-low-level-design/tree/main/solutions/python/ridesharingservice)

**HLD: Design #2 (Distributed rate limiter)**
- [ ] Learn: token bucket vs sliding window; Redis is single-threaded, so use atomic Lua scripts
- [ ] Design → compare with [Hello Interview: rate limiter](https://www.hellointerview.com/learn/system-design/problem-breakdowns/distributed-rate-limiter)
  - Redis basics: commands run one at a time (single-threaded) · `INCR` + `EXPIRE` · a Lua script runs atomically · sorted sets (`ZADD`, `ZREMRANGEBYSCORE`, `ZCARD`) for a sliding-window log

**SQL/CS (15 min, Sun):** transactions, ACID, isolation levels (dirty read, phantom read)

**Project**
- [ ] Add ACL filtering to `rag-project/` · polish the project story with your Weeks 7–9 numbers

**Interview skills**
- [ ] Recruiter screens · Mock #3 (LLD) · debrief every call in your tracker

**✅ CHECKPOINT 2 (end of week 10):** 10 timed mediums, ≥6 solved in ≤30 min · 8 LLD drills done · resume final · 3 mocks · first applications sent.
*Behind?* Move 2 h/week from project to DSA for 2 weeks.

**End-of-week check:** Two servers both read `tokens=1` from Redis and both allow the request. How do I fix it?

---

## PHASE 3: LIVE INTERVIEWS + DEPTH (Weeks 11–18, 29 Mar – 23 May)
*Goal: real loops every week, finish the agent + gateway project, and the remaining HLD and AI topics.*

### Week 11 · 29 Mar–4 Apr · Topo sort + union-find · Guardrails · Wallet + notifications

**DSA: Graphs 2** (topological sort = order with dependencies; union-find = "are these connected?")
- **Core** (do all):
  - [ ] LC 207 Course Schedule
  - [ ] LC 210 Course Schedule II
  - [ ] LC 684 Redundant Connection
  - [ ] LC 1319 Number of Operations to Make Network Connected
  - [ ] LC 947 Most Stones Removed with Same Row or Column
- *Bonus (only if time):* LC 269 Alien Dictionary † (hard) · LC 305 Number of Islands II † (hard) · LC 2948 Make Lexicographically Smallest Array by Swapping Elements

**AI: Hallucination + guardrails**
- [ ] Read: [Claude: reduce hallucinations](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations) · [Simon Willison: lethal trifecta](https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/) · [OWASP LLM Top 10](https://genai.owasp.org/llm-top-10/) (skim)
- [ ] Code: a refusal rule + refusal rate on the out-of-scope questions
- [ ] Code: a runtime faithfulness check → "I'm not sure" below a threshold
- [ ] Code: an indirect prompt-injection test doc + a defence
- [ ] Code: PII redaction (email, phone, PAN, Aadhaar) with tests
- [ ] Say out loud: **"How do you prevent hallucination?"** (give 5 layers) · *Indirect prompt injection? How do you stop an agent doing damage? Data can't go to the LLM vendor: what now?*

- [ ] **LLD: Drill 9 (Digital wallet)**: idempotent transfer, locks taken in sorted order. Read [Stripe: idempotency](https://stripe.com/blog/idempotency)

**HLD: Design #3 (Notification service)**
- [ ] Learn: message queues, Kafka partitions, consumer groups, at-least-once delivery, DLQ, idempotency keys
- [ ] Read: [Hello Interview: Kafka](https://www.hellointerview.com/learn/system-design/deep-dives/kafka) → design → compare with [AlgoMaster: notification service](https://blog.algomaster.io/p/design-a-scalable-notification-service)

**SQL/CS (15 min, Sun):** OS basics: process vs thread, deadlock (4 conditions), context switch

**Project**
- [ ] Guardrails in `rag-project/` → **Build 1 complete** (README: architecture · eval table · cost/latency · "what broke and what I fixed")

**Interview skills**
- [ ] Live loops · Mock #4 (AI design) · write a "why this company" note for each active process

**End-of-week check:** Kafka is at-least-once. How do I make sure the user gets the "delivered" SMS exactly once?

---

### Week 12 · 5–11 Apr · DP 1 · Multi-agent + support agent design · Rate limiter LLD + BookMyShow HLD

**DSA: Dynamic Programming 1-D** (idea: the answer for i comes from smaller answers. Write the recurrence first, then a table)
- **Core** (do all):
  - [ ] LC 70 Climbing Stairs
  - [ ] LC 198 House Robber
  - [ ] LC 213 House Robber II
  - [ ] LC 322 Coin Change
  - [ ] LC 300 Longest Increasing Subsequence
  - [ ] LC 139 Word Break
- *Bonus (only if time):* LC 152 Max Product Subarray · LC 5 Longest Palindromic Substring · LC 91 Decode Ways

**AI: Agents part 3 (memory, multi-agent, failure modes)**
- [ ] Learn: agent memory and multi-agent patterns
  - Short-term memory = the thread's message history (checkpointer) · long-term memory = a store shared across threads (user facts, preferences)
  - Keeping context small: trimming, summarising old messages, retrieval over past chats
  - Multi-agent patterns: supervisor (router) · handoffs between agents · orchestrator + parallel workers
  - Tools in LangGraph: binding tools to the model, `ToolNode`, human approval before risky tools
  - Failure modes: infinite loops, wrong tool, tool errors, context overflow, cost blow-up → caps, timeouts, tracing
- [ ] Read: [Anthropic: multi-agent research system](https://www.anthropic.com/research/multi-agent-research-system) (skim)
- [ ] Code: a supervisor that routes to a billing agent or a tech agent, with a step cap
- [ ] Code: a "summarise when messages exceed N" memory node
- [ ] **AI design #3:** "Design a customer-support agent, and how you'd know it helps" (workflow vs agent, tools, human approval for refunds, memory, escalation, caps, offline + online metrics, A/B test)
- [ ] Say out loud: *Single vs multi-agent? Short- vs long-term memory? Your agent loops in production: debug it.*

- [ ] **LLD: Drill 10 (Rate limiter, thread-safe)**: token bucket + sliding window behind a Strategy, a lock per client, an injectable clock

**HLD: Design #4 (BookMyShow / Ticketmaster)**
- [ ] Learn: distributed locks (TTL), optimistic vs pessimistic locking, virtual waiting room
- [ ] Design → compare with [Hello Interview: Ticketmaster](https://www.hellointerview.com/learn/system-design/problem-breakdowns/ticketmaster)

**SQL/CS (15 min, Sun):** networking: TCP vs UDP, what happens when you type a URL, HTTPS/TLS in one minute

**Project: start Build 2 (agent + gateway)**
- [ ] New repo `agent-gateway/`: move in the LangGraph agent (Weeks 6 + 12) for a ticketing/CRM workflow with step caps + human approval

**Interview skills**
- [ ] Live loops · Mock #5 (FDE decomposition, §8) · debrief

**End-of-week check:** A seat hold expires at 10:00:00 and payment succeeds at 10:00:02. What does my system do?

---

### Week 13 · 12–18 Apr · DP 2 + backtracking · MCP · File system + food delivery · 🚀 WAVE 2

**DSA: DP 2-D + Backtracking** (2-D DP = a table over two strings or a grid; backtracking = try, recurse, undo)
- **Core** (do all):
  - [ ] LC 62 Unique Paths
  - [ ] LC 1143 Longest Common Subsequence
  - [ ] LC 72 Edit Distance
  - [ ] LC 78 Subsets
  - [ ] LC 79 Word Search
- *Bonus (only if time):* LC 39 Combination Sum · LC 46 Permutations · LC 17 Letter Combinations · LC 115 Distinct Subsequences (hard)

**AI: MCP (Model Context Protocol)**
- [ ] Read: [MCP architecture](https://modelcontextprotocol.io/docs/2026-07-28/learn/architecture) · [server concepts](https://modelcontextprotocol.io/docs/2026-07-28/learn/server-concepts) · [2026 changelog](https://modelcontextprotocol.io/specification/2026-07-28/changelog) ("major changes" only)
- [ ] Learn: MCP in plain terms
  - Why it exists: one standard way to connect any AI app to any tool or data source (instead of N × M custom integrations)
  - **Host** (the AI app, e.g. Claude Desktop or an IDE) → one **client** per server → **server**
  - Server features: **tools** (the model calls them: `tools/list`, `tools/call`) · **resources** (read-only data with a URI) · **prompts** (templates the user picks) · client side: **elicitation** (the server asks the user for input)
  - Transports: stdio (the host runs the server as a local process) vs Streamable HTTP (remote; HTTP POST, reply as JSON or an SSE stream) · every message is JSON-RPC 2.0 · the old HTTP+SSE transport is deprecated
  - The 2026-07-28 spec made MCP **stateless**: no `initialize` handshake or session; every request carries its protocol version and capabilities, and servers implement `server/discover` (older tutorials still show the handshake)
  - MCP vs function calling: function calling is how the model asks for a tool; MCP is how tools are packaged, discovered and served
- [ ] Code: an **MCP server** with a `search_docs` tool + a `doc://{id}` resource; test it in MCP Inspector; run it over Streamable HTTP
- [ ] Skim: [MCP security best practices](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices) · [authorization spec intro](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
- [ ] Say out loud: **"Explain MCP host / client / server and tools / resources"** (asked at Mastercard) · *MCP vs function calling? stdio vs HTTP? How is a remote server secured?*

- [ ] **LLD: Drill 11 (File system with wildcards)**: Composite pattern + `fnmatch` (Uber asked this in 3 reports)

**HLD: Design #5 (Food delivery + live tracking)**
- [ ] Learn: geohash / quad-tree, WebSockets for tracking, Saga for order ↔ payment
- [ ] Design → compare with [Hello Interview: Uber](https://www.hellointerview.com/learn/system-design/problem-breakdowns/uber)

**SQL/CS (15 min, Sun):** Python internals: GIL, generators, decorators, async vs threads

**Project**
- [ ] Add the MCP server to `agent-gateway/` (OAuth if time)

**🚀 Interview skills**
- [ ] **Apply Wave 2** (10–15 jobs asking 3+ years; §7)

**End-of-week check:** 1M riders send their location every 5 s. What's the write QPS, and where do I store it? (≈200k/s → Redis GEO, sharded)

---

### Week 14 · 19–25 Apr · Shortest path + trie · Cost, caching, FastAPI · Task scheduler + flash sale

**DSA: Shortest path + Trie + design** (Dijkstra = BFS with a heap; a trie = a prefix tree)
- **Core** (do all):
  - [ ] LC 743 Network Delay Time
  - [ ] LC 787 Cheapest Flights Within K Stops
  - [ ] LC 1631 Path With Minimum Effort
  - [ ] LC 208 Implement Trie
  - [ ] LC 380 Insert Delete GetRandom O(1)
- *Bonus (only if time):* LC 211 Design Add and Search Words · LC 1584 Min Cost to Connect All Points · LC 460 LFU Cache (hard)

**AI: Production 1 (cost, caching, streaming, async FastAPI)**
- [ ] Read: [Claude: prompt caching](https://platform.claude.com/docs/en/build-with-claude/prompt-caching) · [OpenAI: latency optimization](https://developers.openai.com/api/docs/guides/latency-optimization) · [FastAPI: async](https://fastapi.tiangolo.com/async/)
- [ ] Code: a cost calculator (cost = in_tokens/1M × price_in + out_tokens/1M × price_out)
- [ ] Code: a `SemanticCache` (threshold, TTL, per-user)
- [ ] Code: an SSE streaming endpoint
- [ ] Code: FastAPI `/ask` with timeout + retries with backoff + 20 concurrent requests
- [ ] Say out loud: *Your LLM bill doubled: what do you do? Prompt vs semantic caching? How do you cut latency? What happens if you call a sync SDK inside `async def`?*

- [ ] **LLD: Drill 12 (Task scheduler with worker threads)**: heap + `Condition` + `queue.Queue` + retry backoff

**HLD: Design #6 (Flash sale)**: do it as a **peer mock first**, then read [Shopify inventory reservations](https://www.hellointerview.com/learn/system-design/in-the-wild/shopify-inventory-reservations)
- [ ] Learn: atomic stock decrement, reservations with expiry, hot keys, waiting rooms

**SQL/CS (15 min, Sun):** auth: OAuth 2.0 flow, JWT, sessions vs tokens

**Project**
- [ ] `agent-gateway/`: start the **LLM gateway** (FastAPI: provider routing + fallback)

**Interview skills**
- [ ] Live loops · debrief

**✅ CHECKPOINT 3 (end of week 14):** ≥70% of mediums in ≤30 min · ≥2 real loops done · Build 1 done.
*If not:* skip Google/Uber/Atlassian this round (they have 6–12 month cooldowns), and focus on AI/FDE roles + Amazon/Walmart.

**End-of-week check:** 100 units, 1M users clicking at 12:00:00. How do I sell exactly 100?

---

### Week 15 · 26 Apr–2 May · Amazon problems · LLM gateway (machine coding) · Payments · 🚀 WAVE 3

**DSA: Company set (Amazon) + timed practice**
- **Core** (do all):
  - [ ] LC 399 Evaluate Division
  - [ ] LC 1293 Shortest Path with Obstacles Elimination
  - [ ] LC 1971 Find if Path Exists in Graph
- [ ] 2 **timed mixed sets** (2 unseen mediums in 50 min, tags hidden)

**AI: Production 2 (LLM gateway machine coding, tracing, Docker)**
- [ ] Learn: what an LLM gateway does · Read: [Fowler: circuit breaker](https://martinfowler.com/bliki/CircuitBreaker.html)
  - One API in front of many providers and models: routing, and fallback when a provider fails or is slow
  - Per-app / per-user rate limits (token bucket), quotas and budgets · counting tokens and cost per request
  - Timeouts · retries with exponential backoff + jitter · circuit breaker (closed → open → half-open)
  - Caching (exact and semantic) · logging and tracing · PII redaction · API key management
  - Streaming responses through the gateway (SSE)
- [ ] Code (**75-min timer, like a real round**): an in-memory LLM gateway with token bucket + health tracking + circuit breaker + fallback router + `asyncio.Lock` + pytest
- [ ] Code: Langfuse tracing on your RAG · Dockerfile + `/health`
- [ ] **AI design #4:** "Design an LLM gateway for 20 internal apps"

- [ ] **LLD: Drill 13 = the LLM gateway above** (it counts as your LLD drill this week)

**HLD: Design #7 (Payments + ledger)**
- [ ] Learn: double-entry ledger, reconciliation, webhooks, exactly-once effect
- [ ] Read: [Pragmatic Engineer: payment system](https://newsletter.pragmaticengineer.com/p/designing-a-payment-system)

**Project**
- [ ] Gateway goes into `agent-gateway/` with rate limits + cost tracking + a load test

**🚀 Interview skills**
- [ ] **Apply Wave 3** (Big Tech / product SDE-2, mostly via referrals)
- [ ] Plan one India trip for onsites (late Apr–May) and book leave
- [ ] AI-assisted coding practice: build a small feature in an unfamiliar GitHub repo with Claude Code/Cursor, then explain every line without AI

**End-of-week check:** The bank times out on a ₹5,000 charge. Did the money move? What does my system do?

---

### Week 16 · 3–9 May · Microsoft problems · Fine-tuning + serving · Circuit breaker + chat

**DSA: Company set (Microsoft)**
- **Core** (do all):
  - [ ] LC 1004 Max Consecutive Ones III
  - [ ] LC 692 Top K Frequent Words
  - [ ] LC 227 Basic Calculator II
  - [ ] LC 25 Reverse Nodes in k-Group
- [ ] 2 timed mixed sets

**AI: Fine-tuning + serving (concept level only)**
- [ ] Learn: fine-tuning (LoRA) and model serving (vLLM), concept level
  - Full fine-tuning vs PEFT · LoRA: freeze W and learn a low-rank A·B (rank r), so new params = r × (d_in + d_out) per matrix
  - QLoRA: base model in 4-bit + LoRA adapters · memory maths: params × bytes (fp16 = 2 bytes, so 7B ≈ 14 GB)
  - SFT (learn from examples) vs DPO (learn from a preferred vs a rejected answer)
  - Serving: prefill vs decode · KV cache · vLLM's PagedAttention (KV cache stored in pages) + continuous batching = higher throughput
  - Metrics: time to first token, tokens per second, throughput vs latency
- [ ] Read: [OpenAI: when to fine-tune](https://developers.openai.com/api/docs/guides/model-optimization) · [HF: KV caching](https://huggingface.co/blog/not-lain/kv-caching)
- [ ] Code: LoRA parameter maths + quantization memory maths
- [ ] Say out loud: **"RAG vs fine-tuning vs prompting?"** · *LoRA? SFT vs DPO? KV cache? How would you host a 7B model for 1000 users?*
- [ ] **Final AI mock:** 3 × 25-min recorded designs (RAG over docs, support agent, LLM gateway) + the formula sheet from memory

- [ ] **LLD: Drill 14 (Circuit breaker)**: states CLOSED / OPEN / HALF_OPEN; plug it into your gateway

- [ ] **HLD: Design #8 (Chat, WhatsApp)**: compare with [Hello Interview: WhatsApp](https://www.hellointerview.com/learn/system-design/problem-breakdowns/whatsapp)

**Project**
- [ ] **TypeScript (FDE roles: 52% of postings mention it):** learn the basics (types vs interfaces, union types, generics, `async`/`await` + Promises, `tsconfig.json`, running with Node) and rewrite your MCP server in TypeScript (or build a tiny Next.js chat page for the agent)
- [ ] **Build 2 complete:** README + 2-min demo video · Blog post #2 (agent + gateway)

**Interview skills**
- [ ] Live loops · map your 10 stories to Amazon Leadership Principles / Googleyness / Atlassian values

**End-of-week check:** User A is on server 3, user B on server 7, and B is offline. Trace one message.

---

### Week 17 · 10–16 May · Google/Uber depth · AI mock week · LLD redo + news feed

**DSA: Company set (Google / Uber: graphs + DP depth)**, only if Checkpoint 3 passed. Otherwise use NeetCode 150 mediums you haven't solved.
- **Core** (do all):
  - [ ] LC 2812 Find the Safest Path in a Grid
  - [ ] LC 1514 Path with Maximum Probability
  - [ ] LC 1235 Maximum Profit in Job Scheduling
  - [ ] LC 1438 Longest Subarray with Abs Diff ≤ Limit (Uber asked this directly)
- [ ] 2 timed mixed sets

**AI**
- [ ] 60-min AI mock: 1 design prompt + 5 random questions from the weeks above
- [ ] Rebuild cosine top-k + BM25 + recall/MRR from a blank file, **no AI**, timed

**LLD:**
- [ ] Redo Splitwise or BookMyShow from blank in 90 min, no notes. Target: done with 15 min spare

- [ ] **HLD: Design #9 (News feed)**: fan-out on write vs read. Compare with [Hello Interview: news feed](https://www.hellointerview.com/learn/system-design/problem-breakdowns/fb-news-feed)

**Interview skills:**
- [ ] Live loops / onsites · debrief within 24 h of every loop

**End-of-week check:** A celebrity with 50M followers posts. Fan-out on write or read? Why?

---

### Week 18 · 17–23 May · Flipkart/PhonePe/Atlassian problems · LLD mock · Stock alert

**DSA: Company set (Flipkart / PhonePe / Atlassian)**
- **Core** (do all):
  - [ ] LC 1944 Number of Visible People in a Queue
  - [ ] LC 132 Palindrome Partitioning II
  - [ ] LC 432 All O(1) Data Structure
  - [ ] LC 2034 Stock Price Fluctuation
- [ ] 2 timed mixed sets

**AI:**
- [ ] 60-min AI mock
- [ ] FDE customer role-play (§8)

**LLD:**
- [ ] Peer mock on an unseen problem ([Elevator](https://www.hellointerview.com/learn/low-level-design/problem-breakdowns/elevator) or vending machine) with concurrency + extension follow-ups

- [ ] **HLD: Design #10 (Stock-price alert system, asked to 5 Uber candidates)**: Kafka by symbol, in-memory rule index, keep the DB off the hot path. Compare with [this walkthrough](https://programmingappliedai.substack.com/p/design-a-system-to-notify-users-when)

**Interview skills:**
- [ ] Live loops · onsite trip if scheduled

**End-of-week check:** 1M alert rules, 50k price ticks/s. Why must the DB stay off the hot path?

---

## PHASE 4: CLOSE (Weeks 19–24, 24 May – 4 Jul)
*Goal: finish the loops, get offers, negotiate the level, and keep skills sharp with small daily practice.*

### Week 19 · 24–30 May
- **DSA:**
  - [ ] 3 timed mixed sets
  - [ ] re-solve every 🔴 from your tracker
  - [ ] company-tagged problems for any live loop
- **AI:**
  - [ ] 1 AI mock
  - [ ] rebuild the gateway from blank in 75 min
- **LLD:**
  - [ ] Redo your weakest drill (usually file system, scheduler or KV store)
- [ ] **HLD: Design #11 (Tagging system across Jira/Confluence, asked in 7 of 13 Atlassian reports):** tag tables + indexes + top-K popular tags. Read [Hello Interview: Top-K](https://www.hellointerview.com/learn/system-design/problem-breakdowns/top-k)
- **Interview:**
  - [ ] Live loops / finals

### Week 20 · 31 May–6 Jun
- **DSA:**
  - [ ] 3 timed mixed sets · re-solves
- **AI:**
  - [ ] 1 AI mock (a different design prompt)
- **LLD:**
  - [ ] Full mock machine-coding round on an unseen problem (logger or pub-sub queue)
- [ ] **HLD: Design #12 (Distributed cache / KV store):** consistent hashing with virtual nodes, quorum (R + W > N), hot keys. Read [ByteByteGo: KV store](https://bytebytego.com/courses/system-design-interview/design-a-key-value-store) · do it as a 60-min peer mock
- **Interview:**
  - [ ] Offers? Prepare for negotiation: know the Levels.fyi band for the level, and anchor on competing offers (not your Japan salary)

**✅ CHECKPOINT 4 (end of week 20):** at least 1 offer in progress at SDE-2/L4 level or ₹30L+ with real AI work.
*If not:* keep interviewing through June. If still nothing by 4 July: **stay in Tokyo**, keep collecting work wins, and apply again in Aug–Oct 2027 when "3+ years" roles open fully. Don't accept a down-level (L3/SDE-1) when a startup offers ₹40L+ with real scope.

### Weeks 21–24 · 7 Jun – 4 Jul: maintenance + finals
Every week:
- [ ] DSA: 3–4 problems on weekdays (mixed, timed) + all due re-solves
- [ ] 1 LLD and 1 HLD mock
- [ ] 1 AI design out loud
- [ ] Debrief every real interview; fix the top 2 mistakes next week
- [ ] Offers: **negotiate the level first**, then money · accept → resign on your notice period · plan the move

---

## 6. Checkpoints at a glance

| When | You should have | If you don't |
|---|---|---|
| **28 Feb** (Week 6) | ~31 core problems · Mini RAG working · RAG pipeline in under 2 min · 10 stories | Drop bonus items for 2 weeks |
| **28 Mar** (Week 10) | 6 of 10 mediums in ≤30 min · 8 LLD drills · resume done · applying | Move 2 h project → DSA |
| **25 Apr** (Week 14) | 70% of mediums ≤30 min · 2+ real loops · Build 1 done | Skip Google/Uber/Atlassian (cooldowns); focus on AI/FDE + Amazon/Walmart |
| **6 Jun** (Week 20) | An offer in progress | Keep going to July; else stay and re-apply Aug–Oct |

---

## 7. Who to apply to, and when

> These are the companies hiring your profile right now (checked Dec 2026). Exact postings will change, so search each company's careers page when you apply.

| Wave | When | Companies | Why |
|---|---|---|---|
| **Wave 0: practice** | Week 9 (15 Mar) | Infosys, Accenture, Fractal GenAI roles (via Naukri) · Recrew AI · Asper.ai · Cornerstone | Real interviews to warm up; maybe backup offers |
| **Wave 1: ≤2 yrs** | Week 9–12 | Oracle FDE 2 · Darwinbox FDE · Isomorph FDE · MSD Agentic AI FDE · Aistra · Sia · Grapes · Qure.ai · Prodigal · 100ms · JioStar | Your exact experience level |
| **Wave 2: 3+ yrs** | Week 13 (12 Apr) | Snowflake FDE · Telnyx FDE · Databricks FDE · Amex AI Engineer II · RingCentral · Sarvam SDE-2 · SAP · Apple Applied AI · Amazon SDE II (Alexa AI) | You'll be ~2.5 yrs. Use referrals |
| **Wave 3: stretch** | Week 15 (26 Apr) | Google L4 · Microsoft L60 · Atlassian P40 · Uber · Walmart SE III · Adobe · Flipkart / PhonePe / Groww / Razorpay / Swiggy | Highest pay. Only after Checkpoint 3 passes |

**Most Wave 1 companies have no public interview reports**, so you prepare by job type (§1 table). That's why these questions matter.

**Ask at every first call:** the rounds? · AI tools allowed? · level? · salary band? · virtual or onsite? · **Python allowed in machine coding?** (not confirmed anywhere; many samples are Java)

---

## 8. Interview skills toolkit

**Your 10 stories (STAR: Situation → Task → Action → Result, with numbers):**
- [ ] 1. Shipped something under ambiguity
- [ ] 2. Disagreed with a senior or manager
- [ ] 3. A production failure or bug you owned
- [ ] 4. Went beyond your scope
- [ ] 5. A customer win (use Japanese enterprise clients)
- [ ] 6. Simplified or automated something
- [ ] 7. Learned a new stack fast
- [ ] 8. A data-driven decision
- [ ] 9. Team conflict
- [ ] 10. A tight deadline
- [ ] **Bonus (asked at Amazon, Microsoft, Google, Uber in 2026):** "How do you use AI tools daily, and how do you check their output?" Describe your real workflow, plus one time you caught an AI mistake.

**FDE practice (Weeks 12–18):**
- **Breaking down a vague problem.** Practise on: "unify fraud detection across a bank's merged systems" · "sync two employee-record systems" · "LLM claim summaries for an insurer". Structure: goal + success metric → users + limits → data → 3–5 workstreams → risks → 2 options per decision.
- **Customer role-play (record yourself).** Scenarios:
  1. A Japanese manufacturer wants an internal-docs copilot, but the data can't leave Japan.
  2. Legal says your RAG answers are "wrong".
  3. The customer wants fine-tuning when RAG would do.
- **What earns marks:** *asking* questions (their criteria, past failures, compliance, latency) earns marks. Pitching doesn't.

**Mocks:** free peer mocks on Exponent Practice · swap with friends · record yourself. Weeks 1–5: self-mock · weeks 6–8: 1 peer mock/week · week 9 onward: 2/week (real interviews count).

---

## 9. Templates (copy into your Google Sheet)

**DSA tracker**

| Date | Problem | Pattern | 🟢🟡🔴 | Minutes | One-line trick ("trigger → technique") | Next re-solve |
|---|---|---|---|---|---|---|
| 18 Jan | LC 1 Two Sum | Hashing | 🟢 | 9 | "pair with sum" → store complement in a dict | 25 Jan (say it) |

**Mistake log**

| Date | Area | Question | Mistake type | Fix rule |
|---|---|---|---|---|
| 18 Jan | DSA | LC 11 | Wrong pattern | "max over pairs" → try two pointers first |

Mistake types: misread · wrong pattern · didn't know the technique · off-by-one · missed edge case · too slow · Python syntax · ran out of time · didn't talk · missed requirement.

**Sunday review (1 hour)**
- [ ] Count hours, problems, re-solves, mocks
- [ ] Find your top 2 repeated mistakes → write a fix rule for each
- [ ] On a blank page, write this week's patterns and concepts from memory, then check
- [ ] Explain 1 AI concept + 1 design concept for 2 min each (recorded)
- [ ] Put next week's re-solves into the days · update stories + applications

---

## 10. Where the details are (only if you're curious)

- How to study (the science): `research_notes/Interview-first 6-month plan/learning_method.md`
- Full AI curriculum with extra exercises: `research_notes/.../curriculum_ai_agentic.md`
- Full LLD/HLD curriculum: `research_notes/.../curriculum_system_design.md`
- All 100 top DSA problems + company lists: `research_notes/.../question_banks_dsa_lld_hld.md`
- Real interview questions by company: `research_notes/.../interviews_*.md`
- Why these jobs, and what they ask for: `reports/Interview-first 6-month lock-in plan (Jan-Jun 2027).md`

> **This file wins.** If anything elsewhere disagrees with it, follow this file.
