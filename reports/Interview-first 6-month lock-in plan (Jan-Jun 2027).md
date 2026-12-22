# Interview-first 6-month lock-in plan (Jan–Jun 2027)

> **For day-to-day use, follow [`START HERE - My 6-Month Plan.md`](../START%20HERE%20-%20My%206-Month%20Plan.md) in the repo root.** It starts on 18 Jan 2027, so every date below shifts by two weeks (applications from 15 Mar). Use this file for the reasoning and evidence only.

**Prepared 21 Dec 2026.** Candidate: AI Engineer / FDE in Tokyo with **~2 YOE now** (≈2.5 YOE by mid-2027) who will move to India.

**Operating principle.** Prepare for interviews and apply at the same time, instead of a long learning phase. Every hour of study maps to a round that Indian employers actually run. Projects and learning exist to feed interview answers. Applications start in **month 3 (Mar 2027)**.

**Evidence base.** All of it was collected on 21 Dec 2026 and sits in [`research_notes/Interview-first 6-month plan/`](../research_notes/Interview-first%206-month%20plan/).

| File | What it holds |
|---|---|
| `live_jd_analysis_linkedin.md` | 368 India LinkedIn JDs from the last 30 days, auto-coded, plus 119 ATS-board postings (Sarvam, Databricks, Rubrik, Glean, HackerRank, 100ms, Zeta and others), plus a hand-verified table of reachable roles |
| `live_jd_signals_indeed_naukri.md` | 8 full Indeed JDs (Cisco, Apple, Amex, Microsoft, YouTube FDE, Amazon, Prodigal, HighLevel) and Naukri market shape |
| `interviews_bigtech_mnc.md` | Google, Microsoft, Amazon, Uber, Salesforce, Adobe, Cisco, ServiceNow, Walmart, Atlassian |
| `interviews_indian_product.md` | Flipkart, Swiggy, Zomato, Razorpay, PhonePe, CRED, Groww, Meesho, Zeta, Paytm, Krutrim, Juspay |
| `interviews_ai_startups_genai.md` | AI-native, FDE and GenAI loops, a top-30 GenAI question bank, LLM system-design and FDE prompts |
| `question_banks_dsa_lld_hld.md` | Pattern ranking, Top-100 DSA with verified LC numbers, company top-15s, LLD pool, HLD bank, CS/SQL, behavioural |
| `interviews_wave1_2_targets.md` | Loop evidence (or its absence) for the Wave 1–2 employers in §4: Oracle, Amex, SAP, JioStar, Darwinbox, Databricks, Snowflake, RingCentral, Qure.ai, Cornerstone |

Labels: **[V]** = a source says it; **[E]** = estimate or judgement.

---

## 0. The plan on one page

| Decision | Answer | Why (evidence) |
|---|---|---|
| **Primary lanes** | **Applied AI Engineer** (GCC/MNC/product) and **FDE** (startups, SaaS, data platforms) | Python + agents + RAG + evals run through roughly ⅔ or more of AI JDs (n=368). These lanes are where a 2-YOE production-agent profile is reachable (14 hand-verified Band-A roles) |
| **Secondary lane** | **SDE-2 at Indian product companies** (machine-coding loops) and **Big Tech SDE-2/L4** | Highest pay ceilings. The AI-titled roles at Google, Uber, ServiceNow, Intuit and LinkedIn *in this Dec 2026 sample* were senior-titled at 5–10+ yrs. (The Nov report did see Google SWE II/III and FDE V postings at 1–2 yrs, so watch Google's careers page.) The SDE-2 ladder, which tests DSA + LLD + HLD, is the dependable way into these employers |
| **What interviews actually test** (India, 2025–26) | AI loops: RAG pipeline (most-asked, R=17), project deep dive (16), agent design (12), one DSA medium (11), RAG/LLM evals (10). SDE loops: DSA (graphs in 9 of 13 Amazon loops), 90-min machine coding (knockout at Flipkart/PhonePe/Groww/Razorpay), HLD, behavioural | Dossiers §3.1 (GenAI), Amazon/Uber/Google digests, Indian product dossier |
| **New 2026 formats to prepare** | AI-assisted coding rounds (Meta, Atlassian, Amazon OA, Emergent, Composio, HSBC); "**how do you use AI tools and verify the output**" asked at Amazon (6 of 13 loops), Microsoft, Google, Uber; machine coding of **LLM gateway / circuit breaker** (Observe.AI, Emergent) | Dossiers |
| **Hours** | **20 h/week** standard (2 h weekdays + 5 h Sat + 5 h Sun). A **12 h/week minimum** version is in §7 | The user said "anything works", so 20 was chosen as sustainable alongside a full-time job |
| **Application start** | **Wk 9 (1 Mar 2027)**: Band-A roles (≤2 yrs) and practice loops. **Wk 13 (Apr)**: Band-B "3+" roles. **Wk 15–20 (Apr–May)**: SDE-2 ladders and dream companies | Order: practice loops first, dream loops last. Real loops are the best mock interviews |
| **Projects** | Old P1–P3 compressed into **2 builds** whose components *are* interview answers | §5 |
| **Success KPI by end of Jun 2027** | At least one offer at L4/SDE-II-equivalent **or** ≥₹30L TC with real AI scope; otherwise stay employed, keep the Tokyo role and reapply into 3+ yr roles in H2 2027 | Carried over from Nov report gates, retimed |

---

## 1. What changed from the Nov 2026 report

| Item | Nov 2026 report | This plan |
|---|---|---|
| Experience assumption | ~1 YOE; Wave 1 from Oct 2027 | **~2 YOE now** (confirmed by the user, 21 Dec 2026) → apply from **Mar 2027** |
| Sections 15–17 (roadmap, interview strategy, action plan) | 24-month plan | **Replaced for Jan–Jun 2027** by §6–§9 below. The Nov sections stay valid as background and for the fallback path after Jun 2027 |
| Section 13 (stack) | Python-first production LLM stack | **Still valid.** Reordered by interview weight in §3. Two additions: AI-assisted development fluency and evals as an *interview* topic |
| Portfolio P1–P3 (+P4) | Three 6–10-week projects | **Build 1** (P1, eval-first RAG) + **Build 2** (P2 + P3 merged: governed agent + LLM gateway). P4 dropped unless a target needs voice or inference |
| `LEARNING_RESOURCES.md` | Video list by topic | **Deleted (22 Dec 2026).** START HERE now lists the concepts to search and read for each topic instead of videos |
| Target list (Section 14) | 39 employers by 2027–28 wave | Re-cut in §4 by **hand-verified 2027 reachability** and **interview archetype** |

---

## 2. What companies want: live JD evidence (Dec 2026)

### 2.1 Skill mention rates (LinkedIn, India, last 30 days)

Automatic keyword coding, so these are mention rates. Specific terms (Python, RAG, LangGraph, MCP, TypeScript, Java) are reliable. Generic ones (agents, evals/"evaluation", observability, system design, customer, guardrails, voice) overstate. Detail is in `live_jd_analysis_linkedin.md`.

| Skill | AI Eng – product/GCC (n=166) | FDE (n=31) | SDE at AI/tech cos (n=93) |
|---|---|---|---|
| Agents / agentic | 81% | 84% | 49% |
| Python | 79% | 77% | 39% |
| RAG | 70% | 52% | 17% |
| Evals | 66% | 71% | 22% |
| Vector DB | 44% | — | — |
| Observability / tracing | 44% | 45% | 28% |
| One cloud (AWS / Azure / GCP) | 42 / 43 / 36% | 35 / 26 / 26% | 32 / 27 / 20% |
| LangChain / LangGraph | 40 / 40% | — | — |
| Docker / Kubernetes | 38 / 27% | 19 / 23% | 18 / 22% |
| MCP | 28% | 26% | 12% |
| Fine-tuning | 27% | — | — |
| TypeScript / Node | 17% | **52%** | 19% |
| Java | 15% | 23% | **43%** |

### 2.2 What specific employers ask for (live JDs, Oct–Dec 2026)

| Employer type | The asks that matter |
|---|---|
| **Sarvam** (SDE 2 API Platform, 3+) | Python asyncio/FastAPI under real load, Postgres + Redis (rate limiting, caching), SSE/WebSockets with backpressure, Kubernetes; Go "or willingness to learn"; MCP; on-prem/air-gapped deployment |
| **Amex** AI Engineer II (3+) | Shipped agentic systems users depend on; backend/data pipelines/cloud; **"fluency with AI-assisted and agentic development workflows"** |
| **Apple** Applied AI (3+) | Python + TS/Java/Go; LangGraph/CrewAI; RAG/fine-tuning/agents; **MCP + tool calling + OAuth**; DSA; one distributed system (Kafka/Spark) |
| **YouTube/Google** FDE (4) | Full-stack: backend (Java/Python) **and** JS/TS frontend; vector DBs; **LLM evaluation pipelines**; MCP servers; multi-agent systems |
| **Amazon** SDE II AI teams (3 + 2 design) | Distributed systems first (concurrency, consistency, ordering); AWS (ECS, Lambda, DynamoDB, OpenSearch, Kafka); agent orchestration, context optimisation, token cost |
| **Rubrik** AI (8+: a profile to copy, not a job to target) | Claude Agent SDK / Google ADK / LangGraph; **eval-driven development** (LangSmith, DeepEval, LLM-as-judge, Promptfoo, RAGAS); Supervisor multi-agent, ReAct/Plan-Execute; React/Next.js + FastAPI + Postgres |
| **Startup FDEs** (Prodigal, 100ms, Darwinbox, Oracle FDE 2, Isomorph) | Python + SQL, LLM/RAG/agents in production, evals, customer-facing, ship fast; voice is a bonus at Prodigal and 100ms |
| **Indian product SDE** (PhonePe, Walmart SE III, Meesho) | Java/C++ (PhonePe), Java + Kafka + microservices (Walmart), system design, DSA |
| **Naukri market** (436 GenAI roles open at 2 yrs, Bengaluru) | Dominated by IT services (Accenture 60, Infosys 37); mostly ₹6–15L. **A safety and practice channel, not the main pipeline** |

### 2.3 The interview-optimal stack (decision)

| Depth | What | Interview round it wins |
|---|---|---|
| **Master** | **Python**: OOP for LLD, asyncio, typing, testing; idiomatic DSA in Python | Every coding, machine-coding and AI-coding round |
| Master | **DSA**: ~20 patterns to LC-medium-in-30-min | The 1 DSA round in AI loops; 2–3 rounds in SDE-2/Big Tech loops |
| Master | **RAG end to end**: chunking, embeddings, hybrid BM25 + vector, reranking, citations, ACL filtering | The most-asked GenAI question; "design RAG over company docs" |
| Master | **Evals**: recall@k / MRR / nDCG, faithfulness vs relevance, golden sets, LLM-as-judge and its biases, regression gates | The eval round (weed-out in applied-AI loops); project deep dive |
| Master | **Agents**: tool calling, ReAct vs plan-execute, LangGraph state/reducers, retries, loop/step/spend caps, HITL, **MCP** (host/client/server, OAuth) | Agent design (R=12); FDE agentic system design (Google, Atlassian) |
| Master | **LLD** (Strategy/Factory/State/Observer, SOLID, thread safety) + **HLD** framework + **AI system design** | Machine coding (knockout), HLD, LLM system design |
| Master | **Behavioural**: 10 STAR stories with metrics + "how I use and verify AI tools" | Amazon LPs, Googleyness, Microsoft AA, Atlassian values, every HM round |
| **Working level** | FastAPI · Postgres/pgvector · Redis · Docker · GitHub Actions · **one cloud (AWS)** · Langfuse tracing · **TypeScript** (MCP server + small UI) | Project depth; FDE full-stack asks; "deployment" questions (R=9) |
| **Concept level** | Transformer/attention, sampling (temperature/top-p/top-k), tokenisation, context windows; fine-tuning (LoRA, when to fine-tune vs RAG); vLLM/KV cache/quantisation; Kubernetes; Kafka | LLM fundamentals (R=9); CRED's HM asked about attention; Razorpay's OA has temperature/top-p MCQs |
| **Skip for now** | Second cloud, CrewAI/AutoGen/DSPy depth, CUDA, Spark, certificates | Rarely or never tested at this level |

**SQL and CS fundamentals** (joins, window functions, indexes, transactions/isolation; process vs thread, deadlock, TCP vs UDP) are asked by FDE JDs and in the Microsoft, SAP, Darwinbox, Zeta and Zomato loops. They get the Friday slot in §7. Use the question bank §7 (20 CS + 18 SQL items).

**Language rule [E].** Use Python everywhere. 43% of SDE JDs mention Java, and **no public source confirms Python is accepted in Flipkart, PhonePe, Swiggy or Groww machine coding** (only Atlassian officially lets you choose). **Ask every recruiter before a machine-coding round.** If a target insists on Java: port 3 LLD solutions in Wk 15 *only if you already write Java*. Otherwise deprioritise that employer rather than learn Java under deadline.

---

## 3. The five interview archetypes, and how to beat each

| # | Archetype | Who runs it (examples) | Typical loop | What decides it | How you win |
|---|---|---|---|---|---|
| **A1** | **Applied AI Engineer at GCC / MNC / services** | Loop-evidenced: Mastercard, SAP, Infosys, Accenture, Fractal, Cognizant, Deloitte, Amex (thin). Assumed by archetype: MSD, Cornerstone | DSA test or round (1–2 mediums) → GenAI deep dive (RAG + agents/MCP, ~30–60 min) → manager with technical trade-offs → HR | Depth on *your own* project; the RAG pipeline explained crisply; Python basics | Build 1 deep-dive doc; the 5-minute RAG walkthrough; one DSA medium in 25 min |
| **A2** | **AI-native startup** | Loop-evidenced: Emergent, Composio, Observe.AI, JioStar (AI-assisted LLD). Weak: Sarvam. Assumed by archetype: 100ms (AI role), Qure.ai, founding-engineer roles | Machine coding of AI infra (LLM gateway, circuit breaker, tool-dependency graph) in 60–150 min, **often with AI allowed and judged** → HLD of an agent platform → walkthrough with **no AI** → founder/HM | Runnable code fast; defending every line AI wrote; production instincts (retries, rate limits, fallbacks) | Build 2 components hand-written *and* AI-assisted; Emergent-style practice prompts (§8.4) |
| **A3** | **FDE / customer-facing** | Loop-evidenced: Google Cloud FDE (1 India report), Databricks FDE (global), Palantir/labs (prep guides). Assumed by archetype: Snowflake, Telnyx, Oracle FDE 2, Darwinbox, Isomorph, Recrew, Asper, Aistra | Practical coding (LC medium as a business scenario; Google: no AI) → **decomposition** of a vague business problem → **customer simulation / CTO role-play** → agentic system design → project deep dive | Discovery skill (asking, not pitching); structured scoping; agent safety/loops; communication | Turn Tokyo enterprise experience into 3 FDE stories; practise 6 decomposition prompts + 3 customer role-plays (§8.5) |
| **A4** | **Indian product SDE-2** | Flipkart, PhonePe, Groww, Razorpay, Swiggy, Meesho, Zeta, CRED, Zomato | OA → **90-min machine coding (knockout)** → review of your own code (concurrency always) → DSA (med-hard, story-wrapped) → HLD → HM | Working demo `main`, Strategy/Factory, custom exceptions, separate files, full requirement coverage, thread safety | 12 timed LLD drills (§8.3); Groww rejected one candidate for single-file code, Zeta another for no running demo [V] |
| **A5** | **Big Tech SDE-2 / L4** | Amazon, Google, Microsoft, Uber, Atlassian, Walmart, Adobe, Salesforce | OA → 2–3 DSA (graphs, DP, design-a-DS) → LLD → HLD → behavioural (LPs / Googleyness / AA / values) | DSA speed *and* follow-ups; design depth (all 3 Amazon SDE-2 rejections with a reason cited design); behavioural quality | Top-100 + company top-15 lists; HLD bank; story bank tagged to LPs/values |

**Important.** Most Wave 1 employers (§4) are FDE/startup roles with **no public loop reports**, so they're prepared for *by archetype*. At the first recruiter call, always ask for the round list and whether AI tools are allowed, and adjust that week's plan.

**Effort split [E].** About 55% of prep goes to what A1–A3 test, 25% to A4/A5 coding (DSA + LLD), 20% to HLD and behavioural. Much of it overlaps: DSA serves A1, A3, A4 and A5, and LLD serves A2 and A4.

---

## 4. Target list for Jan–Jun 2027 (re-cut by verified reachability)

Waves 0–2 experience lines were **hand-verified on 21 Dec 2026** (`live_jd_analysis_linkedin.md` §3). **Most of those specific postings will have closed by March.** The employers and title patterns are the signal, so re-check each careers page when you apply. Wave 3 minimums were **not verified** (they're stretch targets). Loop evidence per employer: `interviews_wave1_2_targets.md`.

| Wave | Start | Employers (archetype) | Purpose |
|---|---|---|---|
| **Wave 0: practice loops** | Wk 9 (1 Mar) | Infosys / Accenture / Fractal GenAI roles (A1, via Naukri); Recrew AI, Asper.ai FDE (A3, 1–3 yrs); Cornerstone AI Engineer (A1, 2+) | Get 3–5 real loops early; calibrate stories and the DSA bar; possible fallback offers |
| **Wave 1: Band A (≤2 yrs stated)** | Wk 9–12 (Mar) | Oracle FDE 2 (1–5) · Darwinbox FDE (1–4) · Isomorph FDE (2–6) · MSD Agentic Products FDE (2–3) · Aistra FDE (2–5) · Sia Agentic AI Builder (2–6) · Grapes Founding Eng (2+) · Qure.ai SDE-III LLM (2–5) · Prodigal FDE (2+) · 100ms AI Engineer (2–5) · JioStar SDE II GenAI (2–4, frontend-heavy) | Main AI/FDE pipeline at your exact experience level |
| **Wave 2: Band B (3+ stated)** | Wk 13–16 (Apr) | Snowflake FDE · Telnyx FDE · Databricks FDE (Remote India) · Amex AI Engineer II · RingCentral Agentic Systems · Sarvam SDE 2 (API Platform / on-prem) · SAP AI Platform · Apple Applied AI · JoVE · Lucidity AI Eval · Amazon SDE II on Alexa AI teams | At ~2.3–2.5 YOE, with production-agent evidence and referrals [E] |
| **Wave 3: SDE-2 ladders / dream** (minimums unverified; stretch) | Wk 15–20 (Apr–May) | Google L4 (SWE, Cloud AI; L3 fallback) · Microsoft **L60** (L61 stretch; SWE II JDs say 4+) · Atlassian P40 · Uber SDE-2 · Walmart SE III · Adobe MTS-2 · Flipkart / PhonePe / Groww / Razorpay / Swiggy / Meesho SDE-2 (machine coding), mostly via **referral** | Highest pay ceiling; needs Gate G3 (§9) |

**Rules [E]**
- **Level.** Ask the level before every loop (L4/SDE-2 at product companies; L60 at Microsoft).
- **Order.** Never schedule a dream-company loop before you've done 3+ real loops.
- **Parallel processes.** Run 2–4 at once so offers land together for negotiation.
- **Notice.** Lead with "available in ~30 days" if your Tokyo contract allows it; check that in Wk 0.
- **Cooldowns.** Google (up to ~12 months after a reject), Atlassian (~6 months) and Uber (3–6 months) have cooldowns in the dossiers. A failed April loop removes that employer from the H2 2027 fallback. **Apply to cooldown companies only after a clear G3 pass.**
- **Interviewing from Tokyo.** Several loops in the data are in person (Amazon SDE-1 India, Flipkart drives, Salesforce paper coding, CRED onsite). Indian office hours (IST) fall on Tokyo afternoons and evenings (JST = IST + 3:30). At the first call, ask whether rounds are virtual or onsite. Batch onsites into one India trip (target late Apr–May) and budget leave.
- **Pay.** No pay data exists for most Wave 1 employers. **Ask for the band at the recruiter screen**, before investing in a loop, and drop roles clearly below the ₹30L KPI unless they're practice loops.

---

## 5. The two builds (replacing P1–P3)

Every component is chosen because a reported interview question asks about it.

| | **Build 1: Eval-first RAG** (Wk 1–6) | **Build 2: Governed agent + LLM gateway** (Wk 7–12) |
|---|---|---|
| What | Bilingual (JA/EN) enterprise-document Q&A: structure-aware chunking → Postgres/pgvector **hybrid** (BM25 + vector) → reranker → cited answers; **ACL metadata filtering**; FastAPI; Docker; deployed on AWS | (a) LangGraph agent for a realistic business workflow (ticketing/CRM sandbox) with **step/spend caps, loop detection, human approval for unsafe tools**, trajectory evals; (b) **MCP server in TypeScript with OAuth** + scoped tools; (c) **FastAPI LLM gateway**: multi-provider routing, fallback, **circuit breaker**, token-bucket rate limiting per tenant, semantic cache, per-tenant cost tracking, SSE streaming, Langfuse/OTel traces |
| Evals | 50–100-question golden set; recall@5, MRR, nDCG; faithfulness; **LLM-as-judge calibrated against your own labels**; chunking and reranker ablation table; CI regression gate | Tool-call accuracy, task success, loop rate, cost/latency per task; gateway load test (p95, error rate, fallback rate) |
| Interview questions it answers | RAG pipeline (R=17); RAG evals (R=10); design RAG over company docs (R=5); chunking (R=4); reranking/hybrid (R=4); hallucination (R=5); vector DB internals (R=7) | Agent design (R=12); LLM gateway / circuit breaker / rate limiter machine coding (Observe.AI, Emergent, Atlassian, Uber, Teradata); MCP questions; Google FDE "stop agent infinite loops"; Amazon "agentic chatbot" LLD; cost/latency questions |
| Deliverables | README with architecture, eval table, ablations, cost/latency, "what broke and what I changed"; 1 blog post | Same README sections + threat model + 2-minute demo video |
| Time | ~5 h/week | ~4–5 h/week |

**The most important "project" is your day job.** In Wk 4–5, write a sanitised 2-page deep-dive of the best production system you've shipped in Tokyo: problem, architecture, alternatives rejected, eval evidence, incidents, business impact, customer interaction. Project deep dive is the #2 most-asked item (R=16), and real production beats any portfolio repo.

---

## 6. Week-by-week plan (20 h/week)

**Wk 0 (22 Dec – 3 Jan): setup**
- Read your Tokyo contract: notice period, bonus and vesting dates.
- Set up a tracker sheet with tabs: Problems, LLD, HLD, Stories, Applications, Mocks.
- Create the Build 1 repo.
- Draft the first 10 story titles.
- Take a timed baseline: 3 LC mediums with no help, and record the times.

**Weekly split by phase**

| Phase | DSA | AI (concepts + system design) | Build | LLD | HLD | Mocks / interviews | Career (resume, stories, applications) |
|---|---|---|---|---|---|---|---|
| **P1 Foundation** Wk 1–6 | 7 h | 4 h | 5 h | 2 h (from Wk 3) | — | — | 2 h |
| **P2 Interview-ready** Wk 7–10 | 6 h | 4 h | 4 h | 3 h | 1 h | 1 h | 1 h |
| **P3 Live loops** Wk 11–18 | 4 h | 3 h | 1 h | 2 h | 3 h | 5 h (incl. real loops) | 2 h |
| **P4 Close** Wk 19–26 | 4 h | 2 h | — | 2 h | 3 h | 7 h | 2 h |

**Week-by-week detail**

"LR" = a row of the old video list `LEARNING_RESOURCES.md`, now deleted; START HERE lists the concepts to read instead. DSA problem numbers come from the Top-100 table in `question_banks_dsa_lld_hld.md` §2.

| Wk | Dates | DSA pattern (≈12–15 problems/wk in P1–P2) | AI topic (concept → say it out loud in 5 min) | Build / LLD / HLD | Career / milestones |
|---|---|---|---|---|---|
| 1 | 4–10 Jan | Hash map/set + counting (LC 1, 49, 128, 347, 560) | **RAG pipeline end to end**; embeddings and cosine maths (LR: RAG basics) | B1: ingestion + chunking | Story bank v0 (10 titles) |
| 2 | 11–17 | Two pointers + sliding window (15, 11, 42, 3, 76, 424) | Chunking strategies; hybrid BM25 + vector; reranking (LR: hybrid search) | B1: pgvector hybrid retrieval | — |
| 3 | 18–24 | Binary search incl. "on the answer" (33, 4, 875, 1011) + monotonic stack (739, 84) | **Retrieval metrics**: recall@k, MRR, nDCG; building a golden set | B1: golden set v1 · **LLD 1: parking lot** (untimed, Python) | — |
| 4 | 25–31 | Linked list + trees DFS/BFS (206, 2, 236, 102, 124, 297) | Faithfulness vs relevance; **LLM-as-judge**, its biases and calibration; hallucination control (LR: evals) | B1: eval harness + judge · LLD 2: Splitwise | Start the day-job deep-dive doc |
| 5 | 1–7 Feb | Heaps/top-K (215, 347, 295, 23) + intervals (56, 253, 57) | Agents: tool calling, ReAct vs plan-execute; **LangGraph state, reducers, interrupts** (LR: LangGraph) | B1: reranker ablation + CI gate · LLD 3: snake & ladder | Day-job deep-dive v1 |
| 6 | 8–14 | Graph BFS/DFS on grids (200, 994, 695, 417, 1091) | Agents in production: retries, loop/step/spend caps, HITL, guardrails, **prompt injection**, PII | B1: deploy + README + Langfuse · LLD 4: LRU/LFU with pluggable eviction | **Gate G1** (§9) · Blog post #1 (eval method) |
| 7 | 15–21 | Graphs: topo sort (207, 210, 269) + union-find (1101, 305, 1319) | **MCP**: host/client/server, tools/resources, OAuth for MCP (LR: MCP) | B2a: LangGraph agent skeleton · LLD 5: in-memory KV / SQL DB | Resume v1; LinkedIn headline (Nov report §15 template, updated to ~2 YOE) |
| 8 | 22–28 | DP 1-D (70, 198, 322, 300, 139, 152) | LLM fundamentals: transformer, attention, tokenisation, sampling (temperature/top-p/top-k), context windows (LR: LLM basics, transformers) | B2b: TS MCP server + OAuth · LLD 6: food ordering (**first 90-min timed**) | **Mock #1** (DSA) · referral outreach starts (25 names) |
| 9 | 1–7 Mar | Design-a-DS (146, 460, 981, 380, 359) + greedy (55, 45, 134, 621) | Cost/latency: caching (prompt + semantic), model routing, batching, streaming; **LLM gateway design** (LR: LLM gateway) | B2c: gateway routing + fallback + circuit breaker · LLD 7: BookMyShow (seat locks) · **HLD: framework + URL shortener** | **Apply Wave 0 + Wave 1 (10–15 apps)** · Mock #2 (GenAI deep dive) |
| 10 | 8–14 | DP 2-D/strings (1143, 72, 115, 5) + backtracking (78, 79, 39) | Fine-tune vs RAG vs prompt; LoRA concept; serving basics (vLLM, KV cache, quantisation) at concept level (LR: concepts only) | B2: rate limiter + cost tracking + evals · LLD 8: cab booking · HLD: rate limiter, notification service | **Gate G2** · Resume final · Mock #3 (LLD) |
| 11 | 15–21 | Shortest path (743, 787, 1631, 1514) + trie (208, 211) | AI system design #1: **RAG over enterprise docs with ACLs + eval + monitoring** | B2: demo video + README · LLD 9: digital wallet (idempotent transfers) · HLD: BookMyShow | First real screens (Wave 0/1) · Mock #4 (AI design) |
| 12 | 22–28 | Timed mixed set: 2 mediums in 50 min, 3×/wk | AI system design #2: **LLM gateway / multi-tenant model platform** | LLD 10: rate limiter (thread-safe) · HLD: food delivery + live tracking | Blog post #2 (agent + gateway) · Mock #5 (FDE decomposition) |
| 13 | 29 Mar–4 Apr | Company lists for live loops (§8.1) | AI design #3: **agentic support assistant: "how you'd know it helps"** | LLD 11: file system (wildcards; Uber) · HLD: flash sale / inventory reservation | **Apply Wave 2 (Band B, 10–15 apps)** |
| 14 | 5–11 | Company lists + revisit misses | FDE: decomposition drill ×2 (§8.5) | LLD 12: task scheduler with threads · HLD: payments + idempotency + ledger | **Gate G3** (decides Wave 3 depth) |
| 15 | 12–18 | Graph/DP depth for Google/Uber (if G3 passed) | AI-assisted coding drill: extend an unfamiliar repo with Claude Code/Cursor, write tests, defend every diff | AI-LLD: LLM gateway hand-written in 60 min · *(if needed: port 3 LLDs to Java)* · HLD: chat / news feed | **Apply Wave 3** (referrals first) |
| 16 | 19–25 | Timed mocks, company-tagged | Customer-simulation role-play ×2 (§8.5) | AI-LLD: circuit breaker + agentic chatbot · HLD: Uber stock-price alert system | Behavioural: map 10 stories to Amazon LPs / Googleyness / Atlassian values |
| 17 | 26 Apr–2 May | Company-tagged | AI design #4: agent orchestration platform (retries, priorities, tenant isolation) | HLD: Atlassian tagging system; top-K | Live loops; debrief every loop in the tracker within 24 h |
| 18 | 3–9 May | Company-tagged | AI design #5: eval platform / A-B testing of agent configs | HLD: distributed cache / KV store | Live loops |
| 19–20 | 10–23 May | Maintenance: 3–4 problems/day on weekdays | AI design #6: voice or inference only if a live target needs it | 1 LLD + 1 HLD mock per week | **Gate G4** · negotiation prep (levels, competing offers) |
| 21–24 | 24 May–20 Jun | Maintenance + re-solve misses | Company-specific revision | Mock reviews | Onsites/finals; offers; **negotiate level first** |
| 25–26 | 21 Jun–4 Jul | Maintenance | — | — | Accept + resign on notice, **or** move to the fallback (§9 G4) |

**Running totals to hit:** ~85 problems by Wk 6, ~150 by Wk 10, ~220 by Wk 18, ~260 by Wk 26. Mocks: ≥12 by Wk 18. Real loops: 8–15 processes in Mar–Jun.

---

## 7. Daily and weekly template

**20 h/week (standard)**

| Day | Block 1 | Block 2 |
|---|---|---|
| Mon–Fri (2 h) | 60 min DSA: 2 problems, timed at 25 min each; review the solution of any miss | 60 min rotation. **Mon** AI concept (then record a 5-min explanation) · **Tue** LLD · **Wed** build · **Thu** HLD / AI system design · **Fri** 30 min SQL/CS fundamentals + 30 min spaced review (re-solve misses, story drill) |
| Sat (5 h) | 90-min **timed** LLD or AI machine coding (from Wk 6) | 2.5 h build · 1 h mock or loop debrief |
| Sun (5 h) | 90-min timed DSA set (or a LeetCode contest) | 90 min AI system design out loud · 1 h applications/referrals · 1 h weekly review and next-week plan |

**12 h/week (minimum). What gets cut [E]**
- Wave 3 shrinks to Amazon SDE II AI teams and Walmart SE III. **Drop Google, Uber and Atlassian**: their DSA depth costs the most.
- DSA target drops to ~180 problems (patterns 1–15 only).
- HLD drops to 6 prompts (URL shortener, rate limiter, notification, BookMyShow, payments, food delivery) plus 3 AI designs.
- Build 2 keeps only the gateway (b + c). The TypeScript MCP server becomes a Python MCP server.
- LLD drops to 8 drills.
- **Kept untouched:** Build 1, the day-job deep dive, the RAG/eval/agent concepts, stories, and the application schedule.

---

## 8. Question banks: what to practise, in priority order

### 8.1 DSA

- **Patterns, in order:** hashing → sliding window → two pointers → binary search (incl. on the answer) → grid/graph BFS-DFS → monotonic stack → trees → DP 1-D → design-a-DS → heaps → intervals → linked list → DP 2-D → topo sort → union-find → backtracking → prefix sums → greedy → shortest path → trie.
- **Master list:** the Top-100 in `question_banks_dsa_lld_hld.md` §2. 66 of the 100 are in NeetCode 150, and the LC numbers are verified.
- **Company emphasis** [V]:

| Company | What its loops lean on |
|---|---|
| Amazon | Graphs in 9 of 13 loops (Rotting Oranges ×3, islands, network connected, currency conversion 399, K-obstacle 1293); LRU with TTL; Task Scheduler; Decode String |
| Google L4 | Graphs (BFS/Dijkstra/union-find) > DP > streams, always with follow-ups; enclosed lakes, LC 2812, 1514, 1631, 1101, 1235, 354, 359 |
| Microsoft | LRU (×3, with TTL/concurrency), sliding window (3, 424, 1004), Min Stack, Meeting Rooms II, Course Schedule II, Basic Calculator; OA on Codility *or* HackerRank |
| Uber | Union-find (LC 1101 ×2, 305), topo (269, 210), heaps (295), LC 1438 asked directly, interval DP |
| Atlassian | Court booking / min rooms (×3), price stream with corrections, All-O(1) (432), Wordle scorer, rate limiter |
| Flipkart / PhonePe | Monotonic stack + binary search on the answer; story-wrapped DP (LC 115, 132, 312) |

### 8.2 GenAI / AI-engineer questions: drill these until each answer is under 3 minutes

From the India GenAI loops (mostly GCC and services, n≈50). **AI-native startups test differently** (machine coding + AI-assisted builds, §8.4), so don't over-fit to this list.

1. Walk through the full RAG pipeline, and why RAG.
2. Deep dive on your GenAI project: architecture, your part, why each choice, what you'd change.
3. Design or orchestrate an agent: tool calling, HITL, workflow vs agent.
4. One DSA medium.
5. Evaluate a RAG/LLM system: retrieval vs generation metrics.
6. Python fundamentals: OOP, generators, threading vs async, FastAPI.
7. Transformer and self-attention; encoder vs decoder.
8. Deployment: Docker, CI/CD, cloud, rollback.
9. Framework internals: LangGraph reducers/ReAct, "is LangGraph needed?"
10. Vector DB internals; cosine similarity maths; index CRUD.
11. AI-assisted coding, then defend the code.
12. Design RAG over internal docs with ACLs, metadata filtering and reranking.
13. Preventing hallucination.
14. Chunking (size, overlap, tables).
15. Reranking and hybrid search.
16. LLM gateway / router / circuit breaker.
17. Embeddings.
18. RAG vs fine-tuning vs prompting.
19. Single vs multi-agent; routing; shared memory.
20. Monitoring and observability.
21. Temperature / top-p / top-k.
22. Multimodal / table / GraphRAG.
23. MCP.
24. SQL and indexes.
25. Caching.

**Know at concept level only:** KV cache, LoRA/QLoRA, SFT vs DPO, vLLM. Prep guides love these, but none was asked in any India report collected [V]. Judge calibration and prompt injection weren't asked as quiz questions either. Still, demonstrating them **inside your project story** is what separates candidates [E].

### 8.3 LLD / machine coding: 12 core drills + 4 AI-flavoured

**Drill order:** parking lot → Splitwise → snake & ladder → LRU/LFU with pluggable eviction → in-memory KV/SQL DB → food ordering → BookMyShow (seat locks) → cab booking → digital wallet (idempotency) → rate limiter (thread-safe) → file system with wildcards → task scheduler with threads.

**AI-flavoured:** LLM gateway with health-based routing and fallback (Observe.AI) · circuit breaker that trips on error rate (Emergent, Uber) · agentic chatbot (Amazon) · vector index with insert/update/delete + chunking (Amazon, 30 min).

**Grading rubric** [V across reports]:
- Runs, with a demo `main`.
- All requirements covered.
- Interfaces + Strategy/Factory/State.
- Custom exceptions.
- One class per file.
- In-memory store behind a repository interface.
- Thread-safety answer ready.
- Extension requirement absorbed in under 10 min.

Recent prompts by company:

| Company | Recent prompts |
|---|---|
| Flipkart | BNPL |
| Groww | Stock broker with order matching; Splitwise |
| Razorpay | In-memory search engine with inverted index; Git-like tool |
| PhonePe | Logger; issue routing; to-do; multilevel cache with LFU |
| Swiggy | Instamart inventory + cart |
| Meesho | Blinkit |
| CRED | Flight booking |
| Zeta | Truecaller-style caller ID |
| Uber | Ride hailing; circuit breaker; file system |
| Atlassian | Agent ratings; subscription billing |

### 8.4 System design

- **HLD order:** framework → URL shortener → rate limiter → notification service → BookMyShow → food delivery + live tracking → flash sale → payments/idempotency/ledger → chat/feed → Uber stock-price alert (asked to 5 candidates) → Atlassian tagging system (7 of 13 loops) → distributed cache/KV.
- **Framework (45–60 min):** requirements → estimates → API → data model → diagram → 1–2 deep dives → bottlenecks, failure modes and cost.

**AI system design (6 prompts):**
1. RAG over enterprise data with ACLs, eval and monitoring (Teradata, OpenAI FDE).
2. LLM gateway / multi-tenant model platform (Observe.AI, Emergent).
3. Support assistant: "how would you know it helps rather than hurts".
4. Enterprise AI agent over multiple data sources, as a CTO role-play (Google Cloud FDE).
5. Agent orchestration platform: retries, priorities, tenant isolation (Emergent).
6. Eval / A-B platform for agent configs (Emergent).

**Every AI design answer covers:**
- Data and permissions.
- Retrieval and context budget.
- Model routing and fallback.
- Guardrails (prompt injection, PII, unsafe tools).
- Loop and spend caps.
- Offline and online evals with a golden set.
- Observability.
- Cost and latency numbers.
- Rollout plan.

### 8.5 FDE rounds

**Decomposition** (Palantir/Scaler style). Practise 6:
- Unify fraud detection across a bank's acquired systems.
- LLM claim summaries for a regulated insurer.
- Sync two employee-record systems.
- Cut ER wait times.
- A data platform over hundreds of sources.
- A launch that missed revenue by 40%.

Structure: goal and success metric → users and constraints → data model and owners → 3–5 workstreams, risk-first, with a thin end-to-end path first → failure modes → at least 2 options per decision.

**Customer simulation** (labs and Google FDE). Practise 3, recorded:
- (a) A Japanese manufacturer's VP wants an internal-docs copilot, but the data can't leave Japan.
- (b) Legal says your RAG pilot's answers are "wrong". Triage live.
- (c) The customer wants fine-tuning when RAG plus evals would do.

You're scored on discovery (criteria, past failures, compliance/latency/residency, the workflow being replaced), not on pitching.

**Your edge:** Japanese enterprise clients with demanding quality and governance standards. Present it as owning the customer relationship.

### 8.6 Behavioural (prepare once, reuse everywhere)

- **Ten STAR stories with numbers:** ambiguity, disagreement with a senior, production failure, ownership beyond scope, customer win, simplification/automation, learning a stack fast, a data-driven decision, team conflict, a tight deadline. Tag each with the Amazon LPs, Googleyness and Atlassian values it covers.
- **Add an 11th answer, asked across Big Tech in 2026:** **"How do you use AI tools in your daily work, and how do you verify their output?"** Give a concrete workflow: spec → agent → review diffs → tests → evals. Include one story where you caught an AI mistake.
- **"Why this company"** needs a specific answer for each target. Palantir and Atlassian reject generic answers.

---

## 9. Gates and KPIs

| Gate | When | Pass criteria | If it fails |
|---|---|---|---|
| **G1** | End Wk 6 (14 Feb) | ~85 problems; Build 1 deployed with an eval table; recorded 5-min RAG + eval walkthrough you'd be happy to show; 10 story drafts | Push Build 2 back 2 weeks; keep the Wk 9 application date anyway |
| **G2** | End Wk 10 (14 Mar) | 10 timed LC mediums: ≥6 solved in ≤30 min; 4 LLD drills done (≥1 timed and runnable); resume final; 3 mocks done | Add 2 h/week DSA from the build budget; delay Wave 2 by 2 weeks |
| **G3** | End Wk 14 (11 Apr) | ≥70% of mediums in ≤30 min; ≥2 real loops completed and debriefed; Build 2 shipped | **Shrink Wave 3** to Amazon SDE II AI teams + Walmart SE III + machine-coding companies; drop Google/Uber DSA depth; move the time to AI/FDE loops |
| **G4** | End Wk 20 (23 May) | ≥1 offer in progress at L4/SDE-II-equivalent or ≥₹30L TC with AI scope | Keep interviewing through Jun. If none by end Wk 26: **stay in Tokyo**, keep logging work wins, and re-enter in H2 2027 when "3+ yrs" roles open fully (the Nov report's Wave 2 logic). Do **not** accept an L3/SDE-1 down-level at Big Tech when a startup offers ₹40L+ with real scope |

**Weekly KPIs to track:** problems solved and the share in ≤30 min · LLD drills (timed / runnable) · AI explanations recorded · mocks · applications sent, screens, loops, offers · referral asks.

---

## 10. Application operating system

| Lever | Practice [E unless cited] |
|---|---|
| **Channels** | LinkedIn job alerts (titles: Forward Deployed Engineer, Applied AI Engineer, Agentic AI Engineer, GenAI Engineer, SDE II AI) for Bengaluru, Hyderabad, NCR and Mumbai; company ATS boards (Ashby: Sarvam, Composio; Greenhouse: Databricks, HackerRank, Glean, Rubrik; Lever: 100ms, Zeta); YC/Wellfound for founding roles; Naukri only for Wave 0. Indian unicorns with no public ATS (CRED, PhonePe, Meesho, Swiggy, Flipkart): **referrals** |
| **Referrals** | 25 warm contacts by Wk 10: ex-colleagues, alumni, the Tokyo–India AI community, engineers who write the target companies' blogs. Ask with a 3-line note + a Build 1 link |
| **Resume** | One page; "AI Engineer (Forward Deployed)" title; 4–6 action → system → metric bullets per role; Build 1 + Build 2 with eval numbers; one skills line (§2.3 order); no framework lists |
| **Level and notice** | Ask the level before the loop. State "available in ~30 days" if your contract allows it; most Indian rivals sit on 60–90-day notice |
| **Debrief discipline** | After every loop, log each question, what you answered and what you missed, then add the miss to next week's plan. This is how real loops replace mock interviews |
| **Negotiation** | Anchor on Levels.fyi level bands and competing offers, not on converted JPY salary (Nov report §15) |

---

## 11. Known gaps in the evidence (check during the first loops)

- **Python in machine coding** at Flipkart, PhonePe, Swiggy and Groww: unverified; all samples were Java. Confirm with each recruiter.
- **Very few first-hand India reports** for AI-native startups (Sarvam rests on two undated accounts; nothing usable for Haptik, Uniphore, Portkey, Gushwork or Ema) and none for OpenAI, Anthropic or Cursor India. Prepare those by archetype (A2/A3).
- **Most SDE-2 reports are at 2.5–4+ YOE.** That matches the target bar, but expect some down-levelling pressure.
- **GFG coverage was light.** Recent GFG posts are mostly campus or older experienced reports; the useful GenAI ones are Accenture LLM Ops and ZS LLM Engineer. LeetCode Discuss (read in the browser), digests and Glassdoor/AmbitionBox snippets carried most of the weight.
- **LinkedIn skill percentages are automatic keyword matches**, and the experience distribution was regex-based. The reachable-role tables were hand-verified instead.
- **How Indian recruiters read Japan experience** is still unmeasured. Test the framing in Wave 0 screens.
- **Pay for Wave 1 employers** (startup FDEs, MSD, Oracle FDE 2, Darwinbox) is undisclosed. Ask for the band at the first call.
- **Wave 1–2 loop formats** are mostly unreported (see `interviews_wave1_2_targets.md`). They're prepared by archetype.
