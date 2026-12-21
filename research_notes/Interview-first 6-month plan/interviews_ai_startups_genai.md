# Interview Dossiers: AI-native Companies, AI Startups and GenAI/FDE Roles in India, plus a GenAI Question Bank

*Research date: 21 Dec 2026. Target profile: AI Engineer, about 1 to 1.5 YOE (Python, LLM agents/RAG/evals, forward-deployed enterprise work), interviewing in India Jan to Jun 2027.*
*This file builds on `../India AI engineering career strategy/interviews_difficulty.md` and `jd_analysis_ai_fde.md`. Facts already recorded there (Palantir FDE loop, OpenAI/Anthropic FDE stage lists, the Sarvam VAD build) are only referenced here, not repeated.*

## How to read this file

**Evidence labels**
- **[V]**: I read the page text directly in the browser (LeetCode posts, the Emergent prep page). Quotes are exact.
- **[V\*]**: fetched with WebFetch, which returns a model-written summary of the page. The facts are from the page, but "verbatim" quotes are not checked character for character. Applies to GFG, PracHub, techinterview.org, Scaler, aced.io, the Perspective blog and anthropic.com.
- **[V-snip]**: verified only through a search-engine snippet or summary, because the page blocked automated access:
  - Glassdoor: TLS/cert error in the browser, 403 from WebFetch.
  - Jointaro and Interview Query: 429, retried once and failed again.
  - InterviewBit and Naukri Code360: 403.
  - The wording is the snippet's, and details may be incomplete.
- **[E]**: my estimate, inference or synthesis. Not a sourced fact.

**Report tags.** Each candidate report is tagged *(role · YOE · city · date · outcome)* where known. "?" means the source doesn't say.

**Frequency rule (section 3).**
- **R = n**: the number of distinct report IDs from the Report Index (§3.0; R01–R50, India or India-board GenAI-relevant loops) in which the topic was actually asked. Each row lists its IDs, so R is reproducible.
- **G = n**: the number of the 4 prep guides I actually read that list the topic:
  - **W** = weekday.works, 35 questions [V\*]
  - **D** = DataCamp [V\*]
  - **T** = techinterview.org "What GenAI engineer interviews test" [V\*]
  - **P** = PracHub "AI Engineer Interview Questions 2026" [V\*]
  - InterviewBit (403, snippet only) is excluded from G.
- Non-India reports (Apple, Harvey) and guide-suggested topics (for example, the Sarvam guide's MoE list) are **excluded** from R.
- R drives the ranking; G breaks ties. Snippet-level reports may understate what was asked, so treat counts as ordinal.

**Sample bias [E].** Most GenAI-specific reports are from IT services, consulting and GCC-type employers (Infosys, Accenture, Deloitte, EY, Cognizant, Mastercard, Teradata, EPAM). AI-native startups (Sarvam, Krutrim, Glean India, Composio, Portkey, TrueFoundry, Ema) publish very few reports. The question bank therefore leans towards what services and GCC panels ask. Startups lean towards machine-coding and build rounds (see Emergent, Observe.AI and Composio).

---

## 1. Summary table

| Company | Data quality | Loop shape (best evidence) | DSA? | Take-home / build | AI-tool policy | # reports found (India, 2024–26) |
|---|---|---|---|---|---|---|
| **Sarvam AI** | Weak (single-source) | Recruiter, hands-on ML build, fundamentals and trade-offs (inferred) | Reportedly none (1 Blind account) | ~2.5 h VAD build from scratch (1 account) | Unknown | 2 (Blind + LinkedIn, undated) |
| **Krutrim** | Weak, old | SDE-2: BFS coding (prod-ready code), HLD BookMyShow (seat concurrency), HM, HR | Yes, medium | None | Unknown | 1 detailed (2024) + AmbitionBox snippets |
| **Glean (India)** | No India AI reports | New grad (location ?): LC screen, recruiter, resume + math proof, 2 h LLD "table module" + LC med/hard | Yes, medium-hard | 2 h in-interview LLD build (5 parts; ≥4/5 expected) | Unknown; infra JD mentions a "brief AI-focused exercise" | 0 India; 1 new-grad (Mar 2025) |
| **Rubrik (India)** | Good, SWE only | 3× "system coding" (concurrency), DSA, HLD, HM | Yes, hard | None | Unknown | 1 detailed (Apr 2026) + Glassdoor snippets |
| **Databricks India** | Weak | OA, 2 tech, HR; senior: system design screen + long live-coding onsite | Yes, med-hard | None | Unknown | Snippets only |
| **Nanonets** | Weak, old | SDE-2: HM, LLD (ATM), HLD (tiered API, priority/fairness) | Some (spiral matrix, older) | None | Unknown | 1 detailed (2024) + snippets |
| **100ms** | SWE only | 2 DSA, system design, managerial | Yes | None | Unknown | Snippets (2022–25) |
| **Gushwork** | Almost none | "4 rounds, then extra system design round = 5" (Mar 2026) | ? | ? | ? | 1 snippet |
| **Composio** | Good (1 report) | 150-min AI-assisted take-home, then a one-take recorded video walkthrough | No | Tool-dependency-graph generator over 893 GitHub tool schemas | AI **encouraged** in take-home (logged); **no AI** in walkthrough | 1 (new grad, Aug 2026) |
| **Observe.AI** | Fair | ~Oct 2026 (posted 19 Nov 2026): machine coding "in-memory LLM gateway". Nov 2025 speech role: sound-classification coding, ML depth, HR | Machine coding | In-interview runnable build | ? | 2 recent + 2021 snippets |
| **Emergent Labs** (AI-agent startup; India hiring per LeetCode post, HQ not verified [E]) | Good (official guide + 1 report) | Machine coding (60–75 min), HLD, LLD, progressive disclosure | No LC; machine coding | Runnable code in-round | **Any AI assistant allowed**, and prompting is judged | 1 report (Apr 2026) + official prep page |
| **Quest AI** (Bangalore) | Weak | FDE-3: 4 technical + 1 HR (no details) | ? | ? | ? | 1 (comp post, Nov 2026) |
| **OpenAI / Anthropic / Cursor India** | No India reports | See `interviews_difficulty.md`. Anthropic: customer-conversation simulation (prep-blog claim) | 1 coding round | 3–4 h build (prep-blog claim) | Anthropic: **no AI** in take-homes/live unless told | 0 India |
| **Fractal Analytics** | Fair (snippets) | Python/pandas + projects + agents/RAG; then deep dive on agents, MCP, evals; HR. Also DoSelect OA with AI/ML MCQs | Easy-medium | None | ? | ~4 snippets (mostly Sr DS) |
| **Tiger Analytics** | Fair (snippets) | AI-proctored DSA, ML/DL + RAG + agentic + deployment, cloud | Yes | None | AI-proctored OA | ~4 snippets |
| **LatentView** | Fair, no GenAI | Coding (med-hard), technical (ML/SQL), HR/PM/client | Yes | None | ? | ~5 snippets, no GenAI content |
| **Infosys** (GenAI/AI Eng) | **Good** | Aptitude, technical test (LLM/RAG), technical interview (projects + trade-offs), HR | Sometimes (2 coding Qs in 1 report; none in another) | None | ? | 1 [V] + ~4 snippets (2026) |
| **Accenture** (AI/LLM Ops Eng) | **Good** | 1–2 technical rounds dominated by your RAG/agent project; sometimes HR-scheduled assessment | Light | None | ? | 2 [V] + ~4 snippets |
| **Cognizant** (GenAI Eng) | Fair | R1: agents/RAG/eval + Python coding; R2: ML, DL, NLP, GenAI, cloud, scenario | Python coding | None | ? | ~3 snippets |
| **TCS / Wipro** | Very weak | Wipro: "RAG, ML algos, a bit of Python" | ? | ? | ? | Wipro 1 snippet; TCS 0 |
| **Mad Street Den, Haptik, Uniphore, Portkey, TrueFoundry (AI), Ema (India)** | None useful | See Gaps | | | | 0–1 each |
| **Off-list India GenAI loops** (Mastercard, Teradata ×2, EPAM, Deloitte, EY, PwC, Capgemini, ZS, KPMG, Zemoso, HSBC) | **Best source for the question bank** | Usually: DSA (1–2 medium), GenAI deep dive (RAG + agents/MCP), managerial with technical trade-offs, HR | Mostly yes, medium | Rare | Varies | ~20 |

---

## 2. Per-company dossiers

### 2.1 Sarvam AI (Bengaluru)
- **Data on the loop** (all from the techinterview.org guide, updated 14 Nov 2026) [V\*]:
  - The guide says plainly: "Candidate reports for Sarvam AI are thin and mostly single-source."
  - Inferred loop: recruiter screen, then a hands-on ML build/coding round, then a fundamentals-plus-trade-offs round.
- **Build task** [V\*, via the guide]: a Blind account describes "a roughly 2.5-hour task to build a voice activity detector from scratch". It doesn't say whether this was live or remote.
- **Questions** [V\*, via the guide]: a LinkedIn account describes the loop moving "from ML fundamentals and transformers into Sarvam's Bulbul speech models", including latent-space decomposition. The candidate was asked to "build, debug, optimize, and defend trade-offs".
- **DSA** [V]: one Blind thread reports no LeetCode-style round. The guide advises not dropping algorithms.
- **Name collision** [V-snip]: "SarvM.ai" on Glassdoor and AmbitionBox is a different company. Discard those reports.
- **Roles** [V]: ML Engineer, ML Engineer Inference (2–3 YOE), Sarvam Studio and a research track. The Applied AI / Agent Engineer roles (in the previous file) are newer, and no interview reports exist for them.
- **Prep implication** [E]:
  - For Agent/Applied roles, expect a hands-on build (an agent, eval harness or speech pipeline component) rather than LeetCode.
  - Prepare Indic tokenization, streaming ASR/TTS latency trade-offs and transformer internals at an explain-and-defend level.
- Sources: [techinterview.org Sarvam guide](https://www.techinterview.org/post/3233477952/sarvam-ai-interview-guide/); [Blind thread](https://www.teamblind.com/post/sarvams-ai-interviews-have-no-dsa-and-still-offered-84-lpa-instead-l86l5tp0) (V-snip).

### 2.2 Krutrim (Ola, Bengaluru)
- **SDE-2 report** *(SDE-2 · ? · India · Apr 2024 · Selected)* [V]. Four rounds:
  - **R1 (BFS):** reach number b from a, where you may multiply by 5 if a%5==0, by 7 likewise, or add 1; return the minimum steps. "Expectation was to give the prod ready code."
  - **R2 (HLD):** design BookMyShow, with focus on concurrent seat booking.
  - **R3:** HM round on projects plus behavioural.
  - **R4:** HR.
  - Source: [LeetCode 4999372](https://leetcode.com/discuss/post/4999372/krutrim-interview-experience-sde-2-by-an-uwsi/).
- **Other reports** [V-snip]:
  - AmbitionBox (mostly 2024): an HLD parking-app question; networking and programming basics.
  - Glassdoor: an AI intern in Aug 2024 was interviewed by two Research Scientist-3s; difficulty "Easy" across 7 reports.
  - Current GenAI JDs ask for 2+ YOE (research engineer) and focus on training/infra (SLURM, Kubeflow).
- **Gap:** no 2025–26 AI-engineer interview report.

### 2.3 Glean (Bengaluru office)
- **No India AI-engineer reports.** India JDs (Agents, AI-quality backend, MLE) ask for **6+ YOE** [V-snip], which is above the target profile.
- **New-grad full loop** *(New grad · 0 · location ? · Mar 2025 · Rejected)* [V]:
  - **R1 (LC screen):** "Given m arrays of size n how do you find the kth largest element".
  - **R3:** 20-minute resume deep dive, then a math proof that the median is the best value for balancing an array.
  - **Final round:** a 2 h "5 part low level design problem to code up a table module from scratch" (add row/col, then joins, and so on). Feedback implied "at least 4/5 completed" was expected.
  - **Final round, also:** an LC round with one medium (repair a sorted array with one misplaced element) and LC 317 (hard).
  - Source: [LeetCode 6487496](https://leetcode.com/discuss/post/6487496/glean-new-grad-interview-experience-by-a-cwc8/).
- An infra posting says the loop includes "a brief AI-focused exercise or discussion … how you think about, design, and use AI" [V-snip, Greenhouse].
- **Prep implication** [E]: Glean is LC-heavy plus a timed LLD build. It is not a GenAI-trivia loop.

### 2.4 Rubrik (India, SWE; no AI-specific loop found)
- **India SWE** *(SWE · 2.5 YOE (ex-Microsoft) · India · Jan–Apr 2026 · Rejected at HM)* [V]:
  - **R1 (system coding):** bounded thread-safe queue plus thread-pool executor, with follow-ups on task exceptions, timeouts and reclaiming threads.
  - **R2:** reader-writer lock.
  - **R3 (redo):** thread-safe car/truck parking in a 1-D array (car = 1 unit, truck = 2).
  - **R4 (DSA):** LC 2249 "Count Lattice Points Inside a Circle" with strict constraints.
  - **R5 (HLD):** most frequent word across all GitHub repos, given a fleet of VMs.
  - **R6:** HM. Rejection reason given: "less depth in problems I have solved."
  - Source: [LeetCode 7947916](https://leetcode.com/discuss/post/7947916/rubrik-interview-experience-by-anonymous-5r6c/).
- Glassdoor [V-snip]: a HackerRank screen with three questions (1 easy, 2 hard), Oct 2025. Mar 2026: one screen plus four onsite rounds (medium/hard coding, then two design discussions).
- **Prep implication** [E]: Rubrik is the most concurrency-heavy loop in this list. It is not a fit for a GenAI-first prep plan unless you drill Python/Java concurrency primitives.

### 2.5 Databricks India
- Snippets only [V-snip]:
  - Senior roles: system design screen (Jan 2026); virtual onsite with "deep system architecture and a heavy live coding session" (compile, run, debug).
  - SWE: OA, then 2 technical + HR; "Leetcode medium - hard … shortest path".
- No India GenAI/applied-AI report was found. Source: [Glassdoor Databricks reviews](https://www.glassdoor.co.in/Interview/Databricks-Interview-E954734-RVW102890839.htm) (V-snip).

### 2.6 Nanonets
- **SDE-2** *(SDE-2 · ? · Bangalore · Apr 2024 · Rejected)* [V]:
  - HM round on projects.
  - LLD: design an ATM.
  - HLD: "Your application service is dependent on two downstream services which support different rates. Design how we can scale … paid and unpaid [tiers] … synchronous requests have lesser priority than asynchronous … fairness and priority scheduling."
  - Source: [LeetCode 5087816](https://leetcode.com/discuss/post/5087816/nanonets-sde-2-bangalore-april-24-reject-wxc9/).
- Older DL-engineer reports [V-snip, Glassdoor ~2022]: about 5 hours including CEO and PM rounds, deep learning and live coding (spiral matrix).
- **Gap:** no 2025–26 report for their LLM/agent roles.

### 2.7 100ms
- SWE only [V-snip]: two DSA rounds, system design and managerial (positive, Dec 2025). Older DSA examples: trapping rainwater and binary search (2022).
- Codemia guide (Sep 2026): founder screen, coding, then systems/WebRTC domain round. No AI-engineer data.

### 2.8 Gushwork
- One snippet only [V-snip]: Bengaluru, Mar 2026, 5 days. The company "initially mentioned there would be 4 rounds … later added an extra system design round, making it a total of 5 rounds." No question content.

### 2.9 Composio (AI-agent tooling; office location not verified)
- *(Fullstack new grad · 0 · ? · Aug 2026 · pending)* [V\*]. Source: [PracHub](https://prachub.com/interview-experiences/composio-new-grad-fullstack-engineer-interview-experience-ai-assisted-take-home-plus-a-one-take-code-walkthrough-video).
- **Take-home:** `litmus init` starts a **150-minute un-pausable timer**.
  - Task: "infer dependencies between tools from an API catalog" (Composio GitHub toolkit, **893 tools** with input/output JSON Schemas). Output a dependency graph plus a visualisation, generalised to any catalog with no hard-coding.
  - Example edge: GITHUB_CREATE_AN_ISSUE_COMMENT needs `issue_number`, which comes from GITHUB_LIST_REPOSITORY_ISSUES.
  - Design traps the author flagged:
    - Treat ubiquitous params (owner/repo) as user context, not edges.
    - Parameter and field names don't match, so you need entity-level matching.
    - Schema matches give noisy edges, so you need rules plus a small eval set.
  - Grading: "quality and structure". Small incremental git commits count.
- **AI policy:** AI is **encouraged**. LLM credentials are provided with a 1M-token budget. File changes, git history and the full AI conversation are uploaded.
- **Then a recorded video**, no AI and external monitor disconnected, one take, about 1.5 min per question:
  - (1) Explain the code's design to a coworker.
  - (2) Describe the difficulties.
  - The author struggled to explain AI-written code they hadn't reviewed.
- **Prep implication** [E]:
  - Practise "AI-assisted build then defend without AI".
  - Read every line the agent writes.
  - Build a 20–30-item eval set for your own heuristic output (an eval reflex is graded implicitly).

### 2.10 Observe.AI (Bengaluru)
- **Machine coding** *(Senior/SDE-II-level candidate · 3.3 YOE · India · ~Oct 2026 (post dated 19 Nov 2026) · Rejected)* [V]:
  - Task: "build an in-memory LLM Gateway that routes client prompts to the best available model based on real-time performance metrics, with graceful fallbacks on failure. Initial models: GPT-5, Claude Sonnet 5 and Gemini 3.5."
  - Fully runnable code was expected. The candidate shipped a simpler design with tests and talked through patterns without coding them.
  - Source: [LeetCode 8617905](https://leetcode.com/discuss/post/8617905/my-job-switch-journey-interviews-rejecti-2hmw/).
- **Speech-engineer report** *(campus · Nov 2025 · no offer)* [V-snip]: coding round with a "sound classification task", then an ML round probing algorithm depth and resume projects, then HR.
- 2021 MLE reports [V-snip]: 5 rounds including hands-on ML coding and ML architecture; "know your own projects in detail and why certain models were used".

### 2.11 Emergent Labs (AI-agent platform; location not verified [E]; added as a representative AI-native loop)
- **Official prep guide** [V]: [interview-prep-101.emergent.host](https://interview-prep-101.emergent.host/#machine-coding). Fetched in the browser on 21 Dec 2026.
- **Round types:**
  - Machine coding: 60–75 min, running code.
  - HLD: 55–65 min, **architecture diagram mandatory**.
  - LLD: 55–65 min, concrete schemas, API signatures and sequence diagrams.
- **Format:** "progressive disclosure". Phase 1 is the core requirements, Phase 2 adds complexity, Phase 3 is verbal scale, failure and trade-off probing.
- **AI policy:** "You can use any AI coding assistant (e.g., GitHub Copilot, Cursor, Claude Code…)".
- **Machine-coding syllabus:**
  - Mutex, semaphore, CAS.
  - State machines (healthy/degraded/unhealthy; open/closed/half-open).
  - Rate limiting (sliding window, token bucket, leaky bucket).
  - Retry with exponential backoff, fallback chains, circuit breakers.
  - Time-series structures (sliding windows, ring buffers, **EWMA**).
- **Machine-coding rubric:** correctness incl. edge cases; spotting "the specific race between check and act"; separate modules ("rate limiter, health tracker, and selector are distinct modules"); graceful degradation; thinking aloud.
- **Practice prompts (official):**
  - HLD:
    - Agent orchestration platform (thousands of agent tasks, retries, priorities, tenant isolation).
    - Per-user preview-environment deployment pipeline.
    - A/B experimentation framework for agent configs.
  - LLD:
    - Versioned document store with optimistic concurrency, rollback and compaction.
    - Chat-message storage with branches, reactions and tool calls, "context window retrieval under a token budget".
    - **LLM request routing layer** (model registry, rate limiter, health tracker, request pipeline).
- **Candidate report** *(~3 YOE · Apr 2026 · Rejected R1)* [V]. Source: [LeetCode 7923477](https://leetcode.com/discuss/post/7923477/interview-exp-emergent-labs-rejected-3yr-f3tv/).
  - Prompt: "You own a LLM orchestrator system where all calls go to Claude. If you start getting error, after 5%, divert rest 95% to openAI. If the error calls go above 90%, respond back with error while 5% requests go to Claude and openAPI each."
  - Expected: production-level code generated with AI, while explaining entities and patterns (State, Strategy).
  - "They particularly note your prompting skills."
  - The candidate lost time on routing (hashing the request ID mod 100) and left 1–2 bugs.
- **Prep implication** [E]: the **LLM gateway / router / circuit breaker** family now has three independent India data points (Observe.AI, Emergent, Emergent's LLD list). Build one in Python with asyncio, tests and EWMA health scoring before interviewing.

### 2.12 OpenAI / Anthropic / Cursor (India Applied AI / FDE)
- **No India-specific interview reports were found.** For loop structure, see `interviews_difficulty.md` §1.
- **Anthropic candidate AI policy (primary source)** [V\*]:
  - Take-homes: "Complete these without Claude unless we indicate otherwise."
  - Live interviews: "no AI assistance unless we indicate otherwise."
  - Applications: draft yourself first, then refine with Claude.
  - Source: [anthropic.com/candidate-ai-guidance](https://www.anthropic.com/candidate-ai-guidance).
- **Anthropic Applied AI loop**, per a prep blog (Perspective AI, 29 May 2026; it attributes details to Glassdoor and candidate reports, and its figures are unsourced) [V of blog, claims E]:
  - Python screen types: "a retrieval scorer, a token-budget allocator, or a tool-use orchestrator".
  - 3–4 h build of a small Claude-powered app for a fictional customer brief.
  - Customer-conversation simulation (see §5).
  - Onsite system design: "multi-tenant Claude deployment", increasingly graded on **eval-harness design**.
  - Source: [getperspective.ai](https://getperspective.ai/blog/anthropic-applied-ai-engineer-interview-process-frontier-lab-2026/markdown).
- **OpenAI FDE question list** (aced.io, formerly Exponent; user-submitted) [V\*]:
  - "Design a retrieval-augmented generation system over a customer's private data."
  - "Design a system to schedule jobs in a distributed environment."
  - "Your largest customer is advocating for a new feature not in your roadmap. What do you do?"
  - "How would you explain a technical concept to a non-technical person?"
  - "Why do you want to be a forward-deployed engineer?"
  - Plus standard behavioural questions.
  - Source: [aced.io OpenAI FDE questions](https://www.aced.io/guides/openai-forward-deployed-engineer-interview/questions).

### 2.13 Fractal Analytics
- All [V-snip], from Glassdoor:
  - **Sr Data Scientist (GenAI):**
    - R1: "basic Python questions and data manipulation, followed by questions on previous role, projects, agentic frameworks, RAG, and retrievers".
    - R2: "Agent implementations, MCPs, Evaluation and improvement techniques".
    - R3: HR.
  - **GenAI profile, Bengaluru:** "LangGraph, Langchain, vector db and python and pandas. The coding questions were on easy to medium level. It's important to know how to think about a GenAI usecase."
  - **Scenario round:** "designing GenAI solutions … handling hallucinations, evaluating model performance … scalability, security, and deployment".
  - **Older format:** DoSelect OA with coding plus AI/ML MCQs, then technical on projects and ML/DL.
  - The GenAI Engineer page shows difficulty 4/5 (one report).
- Caveat: most reports are for **Senior DS** titles. [E] expect a somewhat lighter bar at ~2–2.5 YOE.
- Source: [Glassdoor Fractal GenAI Engineer](https://www.glassdoor.co.in/Interview/Fractal-Gen-AI-Engineer-Interview-Questions-EI_IE270403.0,7_KO8,23.htm).

### 2.14 Tiger Analytics
- [V-snip]:
  - About 3 h across three technical rounds. R1 was **AI-proctored DSA**. R2 covered ML/DL, then RAG architecture, agentic AI, deployment strategies, AWS/Azure.
  - Hyderabad, Jan 2026: "types of deployments, deployment roll back".
  - Interview Query guide (one report): temperature, **prompt caching**, evaluating a RAG system.
  - One Mar 2026 report says no AI questions were asked at all.
- Sources: [Glassdoor Tiger AI/ML Eng](https://www.glassdoor.co.in/Interview/Tiger-Analytics-AI-ML-Engineer-Interview-Questions-EI_IE717029.0,15_KO16,30.htm); [Interview Query](https://www.interviewquery.com/guides/tiger-analytics-ai-engineer) (429 on fetch, so snippet only).

### 2.15 LatentView Analytics
- 2025–26 reports are **classic analytics/ML**; no GenAI questions were found [V-snip]. Reported questions:
  - Linear-regression assumptions, RMSE vs MSE, bagging vs boosting, class imbalance, precision vs recall.
  - Python: flatten a nested list (Bangalore, Feb 2026).
  - SQL: joins, UNION vs UNION ALL (Chennai, Jul 2025).
  - PySpark.
- Loop: medium-hard coding, technical round, then HR/PM/client.
- Source: [Glassdoor LatentView](https://www.glassdoor.fr/Entretien/LatentView-Analytics-Entretien-E435479-RVW102876590.htm).

### 2.16 Infosys (GenAI / AI Engineer)
- **AI Engineer** *(? YOE · ? · Jun 2026 · Offer)* [V\*]. Loop: aptitude test, technical test (LLMs/RAG/GenAI), technical interview ("the most important round": project architecture plus trade-off situations), HR. Questions:
  - RAG vs fine-tuning; reranking in RAG; "what retrieval means in LangChain".
  - Why Llama 3.2; issues with local LLM deployment.
  - Docker CMD vs ENTRYPOINT, COPY vs ADD.
  - FastAPI concurrency vs parallelism; MySQL/Postgres indexes; monitoring failed Celery tasks.
  - What AI tools you use.
  - No algorithm questions.
  - Source: [PracHub Infosys](https://prachub.com/interview-experiences/infosys-ai-engineer-interview-aptitude-test-rag-and-deployment-4737).
- **Other Infosys reports** [V-snip]:
  - GenAI Engineer, Mar 2026: multimodal RAG retrieval across text, images, audio, video and tables.
  - "2 coding question … RAG, hallucination and project related questions" (2026).
  - Python GenAI engineer (Jun 2026): Python generators, multithreading, SQL; "Explain rag briefly and what are transformers."
  - R1 on Teams: "normal python coding questions and gen ai questions like rag, llm, agents".
  - Source: [Glassdoor Infosys](https://www.glassdoor.co.in/Interview/Infosys-Interview-E7927-RVW103169118.htm).

### 2.17 Accenture (AI / LLM Ops / GenAI dev)
- **AI Engineer** *(? · ? · Oct 2026 · Offer)* [V\*]. Almost the whole interview was the candidate's RAG project. Questions:
  - E2E architecture and who would realistically use it.
  - "Why RAG instead of fine-tuning?" and "Why not prompt engineering alone?"
  - "How does the design keep the model from making things up?"
  - Collaboration and feedback questions.
  - Source: [PracHub Accenture](https://prachub.com/interview-experiences/rag-project-walkthrough-and-teamwork-questions-36512).
- **LLM Operations Engineer** *(2+ YOE · Pune · 18 Dec 2025 · Selected)* [V\*]. Questions, as listed in the article (via a WebFetch summary, so wording is near-verbatim):
  - Project and architecture:
    - "What are you storing in the Vector Database?"
    - "Is your system single-agent or multi-agent?"
    - "How do you ensure the quality of the output in your system?"
  - Frameworks and agents:
    - "Which framework did you use (LangChain or CrewAI) and why?"
    - "Can agents work asynchronously in CrewAI?"
    - "Can multiple agents work in parallel?"
    - "What is the key difference between a Generative AI system and an Agentic AI system?"
    - "Why is routing required in a multi-agent system?"
  - Fundamentals:
    - "What do you know about Transformer architecture?"
    - "Explain step by step how RAG works behind the scenes"
    - "Have you heard about MCP?"
  - Python and web:
    - Python OOP (`__init__`, underscore conventions, abstraction, an inheritance example).
    - "Can you write a sample function from your RAG Test Case Generator to check output quality or similarity score?"
    - REST PUT vs PATCH.
  - The candidate could not write the code but was still selected.
  - Source: [GFG](https://www.geeksforgeeks.org/interview-experiences/accenture-final-interview-experience-for-llm-operations-engineer-experienced-selected/).
- **Snippets** [V-snip]:
  - "What is agentic ai and ai agents? Which is better? What are retrievers in RAG?"
  - College hire, Bhubaneswar, Nov 2025: design a RAG chatbot for a pharmacy client (dosage and effects of its own drugs).
  - "What is vector embedding and how u achieve it".
  - RAG evaluation metrics.
- Older GFG AI Engineer report (May 2024): overfitting; implement a simple neural net in Python.

### 2.18 Cognizant (GenAI Engineer)
- [V-snip]:
  - R1: "How to create, orchestrate agents. RAG pipeline, evaluation, metrics, python coding questions."
  - R2: sections on "ML, DL, NLP, Gen AI, Cloud, Scenario based".
  - Other questions: define RAG; the effect of temperature; "biggest problems to tackle with generative AI implementation for businesses".
- Source: [LockedIn AI Cognizant GenAI](https://www.lockedinai.com/company-details/CTSH/6e9ef95d-8d7e-4efd-b944-ac86b0cf7873); [Glassdoor Cognizant](https://www.glassdoor.co.in/Interview/Cognizant-Interview-E8014-RVW101783132.htm).

### 2.19 TCS / Wipro
- **Wipro:** one snippet, "Learn well about Gen AI and ML core concepts … RAG, ML Algos, a bit of Python" [V-snip].
- **TCS:** no GenAI-engineer report found.

### 2.20 Off-list India GenAI loops (used for the question bank)

| # | Company *(role · YOE · city · date · outcome)* | What was asked | Source |
|---|---|---|---|
| O1 | **Mastercard** *(AI Eng/SWE-1 · 1y5m · Pune · Sep 2026 · Offer 16L+2L)* | **OA:** HackerRank, 2 medium DSA. **R1:** 2 DSA, projects, LangChain basics, OOP, LLD, design patterns. **R2 (GenAI):** about 30 min on **RAG + MCP**; full RAG pipeline (ingestion, chunking, embeddings, vector DB, retrieval, context construction, generation, evaluation); **MCP host/client/server, tools/resources**; Google ADK, tool calling, agent workflows. **R3 (managerial, technical):** trade-offs and redesign, RAG, MCP, fine-tuning, LLD/HLD. "Simply knowing how to use LangChain … wasn't enough." **Closest profile match to the target candidate.** | [V] [LC 8539984](https://leetcode.com/discuss/post/8539984/mastercard-ai-engineer-interview-experie-u5ak/) |
| O2 | **EPAM** *(Senior AI Eng · ? · ? · Apr 2026 · ?)* | **R1:** financial RAG deep dive (multi-hop, cross-doc retrieval, **table handling, GraphRAG**, adaptive retrieval by query complexity); agent HITL scenario; **an async programming problem**; retrieval eval (**recall, precision, MRR**) and generation eval (**faithfulness, grounding**). **R2:** build a **FastAPI service with Pydantic validation, retry, timeout, error handling**; MLflow; serverless vs AKS; **LangGraph ReAct and reducer functions**; LangSmith. **R3:** eval and observability in production. | [V] [LC 7876633](https://leetcode.com/discuss/post/7876633/epam-systems-senior-ai-engineer-intervie-4l0h/) |
| O3 | **Teradata Cloud AI Eng** *(2 YOE · ? · Oct 2026 · Rejected)* | **R1:** DSA Task Scheduler, K8s, CI/CD. **R2:** design a **rate limiter**; scalable data pipeline. **R3:** design a **RAG system over an organisation's internal data with external tools**: ingestion, chunking, metadata filtering, reranking, **access control**, evaluation and monitoring. **R4:** behavioural. | [V] [LC 8559932](https://leetcode.com/discuss/post/8559932/teradata-cloud-ai-engineer-interview-exp-ic79/) |
| O4 | **Teradata Senior AI Eng** *(3.3 YOE · India · ~Oct 2026 (posted 19 Nov 2026) · Selected)* | **R1:** resume, then HLD of a **RAG chatbot over company documents**. **R2:** Trapping Rain Water. **R3:** agentic AI project, **evaluation metrics, number of users handled**. | [V] [LC 8617905](https://leetcode.com/discuss/post/8617905/my-job-switch-journey-interviews-rejecti-2hmw/) |
| O5 | **Amazon OpenSearch** *(SDE · 3.3 YOE · India · Oct 2026 · Rejected)* | Bar-raiser LLD in 30 min: **"build a vector index with insert(), update() and delete(), along with … embedding and chunking."** | [V] same post |
| O6 | **Deloitte AI Eng** *(? · ? · Oct 2026 · Rejected)* | DSA; vector-similarity-search algorithms; **how cosine similarity is computed** (the candidate "struggled to walk through the math"). | [V\*] [PracHub](https://prachub.com/interview-experiences/vector-database-deep-dive-and-cosine-similarity-math-36509) |
| O7 | **Deloitte** (other snippets) | "Design an agent", embedding models, very large RAG; "RAG vs Agent, shared memory between Agent"; LangChain/LangGraph; **"What is One bit quantization"**; one basic DSA plus transformer architecture in the managerial round. | [V-snip] Glassdoor RVW98570019 / RVW93302370 |
| O8 | **EY** *(GenAI · ? · Hyderabad/Cochin · May 2026)* | "How to prevent hallucination while working with RAG"; R2 a "real time scenario on building chatbots and agents". | [V-snip] Glassdoor RVW104096834 |
| O9 | **PwC** *(Chennai/Mumbai · 2026)* | RAG and performance; **multimodal RAG**; DL; SQL; "explain RAG and the complete flow". | [V-snip] Glassdoor RVW103066787 |
| O10 | **Capgemini** *(Hyderabad/Chennai · 2025–26)* | Coding plus basic LLM; RAG architecture; transformer self-attention. **One rejection "due to lack of deployment experience."** | [V-snip] Glassdoor RVW95903382 / RVW101569544 |
| O11 | **ZS** *(LLM Eng · 14 months AI Eng · ? · ≤Dec 2024 · ?)* | Steps to build a **notebook RAG app**; vector DBs. **Coding:** longest substring appearing at least twice ("banana" gives "ana"); **detect a cycle in a linked list**. Benchmarks: **MMLU, HELM, HumanEval, Big-Bench**. **Top-K / top-P / temperature**. CoT, self-attention, encoder vs decoder, GAN. **Final round:** AWS Bedrock; recent advances (hybrid RAG, multimodal agents, MoE-LLaVA). | [V\*] [GFG](https://www.geeksforgeeks.org/interview-experiences/zs-llm-engineer-interview-experience/) |
| O12 | **KPMG** *(GenAI Eng · Jan 2026)* | "Basic Gen AI questions about caching, chunking etc." | [V-snip] Glassdoor RVW99973192 |
| O13 | **Zemoso** *(GenAI Eng · Hyderabad · Apr 2026 · No offer)* | Embeddings; agents; transformer architecture; **"1000 pages of policy PDFs — how would you approach RAG"**. | [V-snip] Jointaro (429 on fetch) |
| O14 | **HSBC** *(TSE fresher · 0 · India · Oct 2026 · Selected)* | **Codility:** DSA, debugging, and a **vague repo task done with Claude Code (Haiku/Sonnet)**. **Interview:** full RAG pipeline; "What problem does RAG solve?" (hallucination, external context, token savings); 3 easy DSA. | [V] [LC 8558472](https://leetcode.com/discuss/post/8558472/hsbc-tse-interview-experience-fte-2-oas-vzoyl/) |
| O15 | **Atlassian** *(SDE-2 · 3y3m · India · Nov 2026 · Selected)* | **"AI LLD round":** "a massive codebase with AI Agent … implement new APIs", with follow-ups on concurrency and locking. "You are not expected to write any code on your own." | [V] [LC 8646785](https://leetcode.com/discuss/post/8646785/atlassian-sde-2-software-engineer-india-mr16h/) |
| O16 | **Cloudflare** *(Bangalore · Mar 2026)* | Design a **batch pipeline that ingests support tickets and uses a third-party LLM to summarise** them, plus rate-limiting pseudo-code; how you use coding agents and their shortcomings. | [V-snip] LC 7901539 |
| O17 | **Intuit** *(Bengaluru)* | AI theory ("when to chose what, how to optimise, how to prevent misuse"), then "use ChatGPT to solve a given problem". | [V-snip] LC 7171528 |
| O18 | NinjaTech (Ahmedabad), Emplay, Leoforce (Mumbai, Feb 2026), AIONOS (Jun 2026), Celebal, ExcelaCom (Chennai, Mar 2025) | **LangGraph:** "how it works and whether it is needed". Also tokens, Git, production experience, embeddings. **No DSA** at Leoforce. Backend design plus LLM architecture (AIONOS). **LLM system design** (Celebal). RAG ingestion, OSS LLMs, vector search (ExcelaCom). | [V-snip] Glassdoor |

---

## 3. GenAI / LLM question bank

### 3.0 Report Index (IDs used for R counts)

| ID | Report | Evidence |
|---|---|---|
| R01 | Mastercard AI Eng, 1y5m, Pune, Sep 2026 | [V] |
| R02 | EPAM Senior AI Eng, Apr 2026 | [V] |
| R03 | Teradata Cloud AI Eng, 2 YOE, Oct 2026 | [V] |
| R04 | Teradata Senior AI Eng, 3.3 YOE, ~Oct 2026 | [V] |
| R05 | Observe.AI machine coding (LLM gateway), ~Oct 2026 | [V] |
| R06 | Amazon OpenSearch LLD (vector index), ~Oct 2026 | [V] |
| R07 | Emergent Labs circuit breaker, Apr 2026 | [V] |
| R08 | HSBC TSE, Oct 2026 | [V] |
| R09 | Infosys AI Eng, Jun 2026 | [V\*] |
| R10 | Infosys GenAI, Mar 2026 (multimodal RAG) | [V-snip] |
| R11 | Infosys, 2026 (2 coding + RAG + hallucination) | [V-snip] |
| R12 | Infosys Python GenAI, Jun 2026 | [V-snip] |
| R13 | Infosys, Teams R1 (Python + RAG/LLM/agents) | [V-snip] |
| R14 | Accenture AI Eng, Oct 2026 | [V\*] |
| R15 | Accenture LLM Ops Eng, Pune, Dec 2025 | [V\*] |
| R16 | Accenture GenAI dev (agentic vs agents, retrievers, embeddings, RAG eval) | [V-snip] |
| R17 | Accenture college hire, pharmacy RAG case, Nov 2025 | [V-snip] |
| R18 | ZS LLM Eng, 14 months, ≤Dec 2024 | [V\*] |
| R19 | Fractal Sr DS (GenAI) | [V-snip] |
| R20 | Fractal GenAI, Bengaluru | [V-snip] |
| R21 | Fractal scenario round | [V-snip] |
| R22 | Tiger Analytics, 3 technical rounds | [V-snip] |
| R23 | Tiger Analytics, Hyderabad, Jan 2026 | [V-snip] |
| R24 | Tiger Analytics (via Interview Query) | [V-snip] |
| R25 | Cognizant GenAI Eng (R1/R2) | [V-snip] |
| R26 | Cognizant GenAI dev (define RAG, temperature) | [V-snip] |
| R27 | Deloitte AI Eng, Oct 2026 | [V\*] |
| R28 | Deloitte, combined Glassdoor snippets | [V-snip] |
| R29 | EY, Hyderabad/Cochin, May 2026 | [V-snip] |
| R30 | PwC, Chennai/Mumbai, 2026 | [V-snip] |
| R31 | Capgemini, 2025–26 | [V-snip] |
| R32 | KPMG, Jan 2026 | [V-snip] |
| R33 | Zemoso, Hyderabad, Apr 2026 | [V-snip] |
| R34 | ExcelaCom, Chennai, Mar 2025 | [V-snip] |
| R35 | NinjaTech, Ahmedabad | [V-snip] |
| R36 | Emplay | [V-snip] |
| R37 | Leoforce, Mumbai, Feb 2026 | [V-snip] |
| R38 | AIONOS, Jun 2026 | [V-snip] |
| R39 | Celebal | [V-snip] |
| R40 | Composio, Aug 2026 | [V\*] |
| R41 | Cloudflare, Bangalore, Mar 2026 | [V-snip] |
| R42 | Intuit, Bengaluru (AI round) | [V-snip] |
| R43 | Amazon, Bengaluru, May 2025 (LLM round) | [V-snip] |
| R44 | Atlassian SDE-2, Nov 2026 (AI LLD) | [V] |
| R45 | Observe.AI speech role, Nov 2025 | [V-snip] |
| R46 | Sarvam (LinkedIn + Blind, via guide) | [V\*] |
| R47 | Wipro | [V-snip] |
| R48 | Accenture AI Eng (GFG, May 2024) | [V\*] |
| R49 | Meta, Bangalore (AI-enabled coding) | [V-snip] |
| R50 | AtomicAds (AI-allowed build round) | [V] |

### 3.1 Top 30 most-asked (ranked by R, ties by G)

| Rank | Question / prompt | R | Report IDs | G (W/D/T/P) |
|---|---|---|---|---|
| 1 | Explain the full RAG pipeline step by step / why RAG (ingestion, chunking, embedding, vector DB, retrieval, context construction, generation) | 17 | R01 R08 R12 R13 R14 R15 R16 R18 R19 R22 R25 R26 R30 R31 R34 R36 R47 | 4 (W D T P) |
| 2 | Walk through your GenAI/RAG/agent project: architecture, your contribution, why each choice, what you'd change | 16 | R01 R02 R03 R04 R09 R11 R14 R15 R18 R19 R27 R31 R36 R38 R45 R46 | 3 (D T P) |
| 3 | Design an agent / create and orchestrate agents (tool calling, HITL, workflow vs agent) | 12 | R01 R02 R04 R13 R15 R16 R19 R22 R25 R28 R29 R33 | 4 (W D T P) |
| 4 | A DSA problem (usually LC easy/medium) inside the GenAI loop | 11 | R01 R03 R04 R08 R11 R18 R20 R22 R27 R28 R31 | 1 (P) |
| 5 | Evaluate a RAG/LLM system: retrieval (recall, precision, MRR) vs generation (faithfulness, grounding); output-quality checks | 10 | R01 R02 R03 R04 R15 R16 R19 R21 R24 R25 | 4 (W D T P) |
| 6 | Python fundamentals in the AI round: OOP, generators, multithreading, async, FastAPI, pandas, "normal python coding" | 10 | R01 R02 R09 R12 R13 R15 R19 R20 R25 R38 | 2 (W T) |
| 7 | Transformer architecture / self-attention / encoder vs decoder / LLM architecture | 9 | R12 R15 R18 R28 R31 R33 R38 R43 R46 | 2 (W D) |
| 8 | Deployment: Docker, K8s/CI-CD, cloud (Bedrock, Azure, AKS vs serverless), rollback, deployment experience | 9 | R02 R03 R09 R18 R21 R22 R23 R25 R31 | 1 (D) |
| 9 | Framework internals: LangChain retrieval, LangGraph ReAct/reducers, "is LangGraph needed?", CrewAI components, Google ADK | 8 | R01 R02 R09 R15 R20 R28 R35 R36 | 0 |
| 10 | Vector DB internals: what you store, how similarity search works, cosine-similarity maths, vector index CRUD | 7 | R01 R06 R15 R18 R20 R27 R34 | 2 (W T) |
| 11 | AI-assisted coding: drive an AI agent/IDE in a repo or build, then defend the code | 7 | R07 R08 R40 R42 R44 R49 R50 | 0 |
| 12 | Design a RAG system over a company's internal documents (ACLs, metadata filtering, reranking, scale) | 5 | R03 R04 R17 R28 R33 | 3 (W T P) |
| 13 | How do you prevent hallucination / keep answers grounded? | 5 | R08 R11 R14 R21 R29 | 2 (W T) |
| 14 | Chunking strategy (size, overlap, tables) | 4 | R01 R03 R06 R32 | 3 (W T P) |
| 15 | Reranking / retrievers / hybrid search | 4 | R03 R09 R16 R19 | 3 (W T P) |
| 16 | LLM gateway / router / circuit breaker / rate limiter (machine coding or design) | 4 | R03 R05 R07 R41 | 2 (T P) |
| 17 | Embeddings: what they are, how they're generated, which model | 4 | R16 R28 R33 R36 | 2 (W D) |
| 18 | Fine-tuning / RAG vs fine-tuning vs prompting | 3 | R01 R09 R14 | 2 (W D) |
| 19 | Agentic vs GenAI vs "AI agents"; single vs multi-agent; routing and shared memory | 3 | R15 R16 R28 | 2 (W D) |
| 20 | Production monitoring and observability (LangSmith, MLflow, failed Celery tasks, users served) | 3 | R02 R04 R09 | 2 (W P) |
| 21 | Sampling: temperature / top-p / top-k | 3 | R18 R24 R26 | 1 (W) |
| 22 | Multimodal RAG / tables / multi-hop / GraphRAG | 3 | R02 R10 R30 | 1 (T) |
| 23 | MCP: host/client/server, tools/resources | 3 | R01 R15 R19 | 0 |
| 24 | SQL / DB indexes inside AI loops | 3 | R09 R12 R30 | 0 |
| 25 | Caching (prompt caching, "caching, chunking") | 2 | R24 R32 | 2 (T P) |
| 26 | Business framing: who uses it; biggest GenAI implementation problems | 2 | R14 R25 | 1 (P) |
| 27 | Quantization (one-bit) / local LLM deployment issues | 2 | R09 R28 | 0 |
| 28 | Recent advances (hybrid RAG, multimodal agents, MoE-LLaVA) | 1 | R18 | 1 (D) |
| 29 | Write a function to check output quality / similarity score | 1 | R15 | 0 |
| 30 | LLM benchmarks (MMLU, HELM, HumanEval, Big-Bench) | 1 | R18 | 0 |

**Takeaways** [E]
- Actual India GenAI loops are dominated by **RAG pipeline + project deep dive + agents + evals**, plus **one DSA medium** in about 1 in 4 to 1 in 3 of the reports. Many snippets don't mention coding, so the true share is probably higher.
- Practical Python/backend questions (FastAPI, Docker, async) and deployment show up more often than model internals.
- AI-assisted coding rounds (R=7) are a fast-rising 2026 format.
- Prep-guide favourites seen **zero times** in India reports: KV cache, LoRA/QLoRA, SFT vs DPO, vLLM, prompt injection, LLM-judge calibration.

### 3.2 By topic (with tags)

G letters: W = weekday, D = DataCamp, T = techinterview, P = PracHub.

**LLM fundamentals**
- Transformer / attention — R9, G2 ★
- Tokens / context window — R1 (R36), G2 (W D). "Lost in the middle" — G1 (D)
- Temperature / top-p / top-k — R3, G1 ★
- Why LLMs hallucinate — G2 (W T). Prevention is R5 ★
- **KV cache** — R0, G0 among read guides (appears only in un-read snippet guides) [gap]
- MoE / reasoning models / in-context learning — R0–1, G1 (D)
- Benchmarks — R1 ★

**RAG**
- Full pipeline — R17 ★
- Chunking — R4 ★
- Embeddings — R4 ★
- Vector DB / similarity maths — R7 ★
- Rerankers / hybrid (BM25 + dense) — R4, G3 ★. BM25 by name: T only
- ACLs / metadata filtering — R1 (R03), G1 (P)
- Freshness / document updates — G1 (W)
- Debug "right doc exists but wrong answer" — R0, G2 (W P)
- Multimodal, tables, multi-hop, GraphRAG — R3 ★
- Adaptive retrieval — R1 (R02)
- RAG vs fine-tuning — R3 (with fine-tuning), G2 ★

**Agents**
- Agent design — R12 ★
- Tool calling — R2 (R01 R02), G2 (W P)
- ReAct — R1 (R02), G2 (W T)
- LangGraph state and reducers — R1 (R02). "Is LangGraph needed?" — R1 (R35)
- Shared memory between agents — R1 (R28)
- Multi-agent routing and parallel agents — R1 (R15)
- HITL — R1 (R02)
- MCP — R3, G0 ★
- When not to use an agent — G2 (W P)
- Stopping an agent from doing damage / securing agents — G2 (W P)
- "Debug a looping agent" — R0 in India [gap]. P's practice title mentions "runaway loops"

**Evals**
- Retrieval metrics — R3 named explicitly (R01 R02 R16), within the eval row R10 ★
- Faithfulness / grounding — R1 named (R02)
- LLM-as-judge — R0 in India reports, G4 (W D T P)
- "How do you know a change didn't make things worse / can it ship?" — G2 (T P). The phrase "single highest-signal thing" comes from an InterviewBit snippet, not from techinterview
- Output-quality function — R1 (R15)
- Eval platform / harness design — G1 (P). Also the Anthropic blog [E]

**Fine-tuning**
- When to fine-tune — R3 ★
- LoRA — R0, G1 (D)
- SFT vs DPO — R0, G0 [gap]

**Hallucination / guardrails / safety**
- Hallucination prevention — R5 ★
- Prompt injection / securing RAG and agents — R0, G2 (W P)
- Guardrails — G1 (D)
- PII — G1 (W)
- "Prevent misuse" — R1 (R42)

**Cost / latency / serving**
- Caching — R2, G2 ★
- Quantization / local LLMs — R2 ★
- Cut latency and cost — R0, G2 (W P)
- Inference-speed optimisation — G1 (D)
- vLLM / batching — R0 [gap]
- Docker / FastAPI / Celery / AKS — inside the deployment and Python rows ★

**Python coding asked in AI rounds**
- *Reported:*
  - Similarity / output-quality function (R15)
  - Cosine-similarity maths (R27)
  - Async programming problem (R02)
  - FastAPI + Pydantic with retry, timeout and error handling (R02)
  - In-memory LLM gateway with metric routing and fallback (R05)
  - LLM circuit-breaker orchestrator (R07)
  - Vector index insert/update/delete with chunking and embedding (R06)
  - Tool-dependency graph from JSON schemas (R40)
  - Notebook RAG steps (R18)
  - pandas data manipulation (R19 R20)
  - Generators and multithreading (R12)
  - Simple neural net (R48)
  - Sound classification (R45)
  - VAD from scratch (R46)
- *Non-India, for reference:* Harvey asked for a bare-bones embedding/RAG build in Colab, then how to improve recall/hit-rate [V-snip].
- *Guide-only:*
  - T: PDF chunker under a 512-token limit; fix per-row model calls; embedding-cache key and invalidation; dedupe embeddings by cosine threshold; retries on 429 with a token budget
  - W: call an LLM API, parse JSON, add retries, wrap in FastAPI
  - Anthropic blog: retrieval scorer, token-budget allocator, tool-use orchestrator
  - Emergent official syllabus: rate limiter (sliding window, token bucket), EWMA health tracker, state machines
- **BM25 and tokenizer implementations were not observed in any report** [gap]. Still worth about 30 minutes each as cheap insurance [E].

## 4. LLM system design prompt list

**Reported in interviews**
1. Design a RAG system over an organisation's internal data, including integration with external tools (chunking, metadata filtering, reranking, **access control**, eval and monitoring). Teradata, Oct 2026 [V]
2. Design a RAG-based chatbot service answering user queries from a company knowledge base. Teradata Senior AI, ~Oct 2026 [V]
3. Design a retrieval-augmented generation system over a customer's private data. OpenAI FDE (aced.io) [V\*]
4. RAG approach for 1000 pages of policy PDFs. Zemoso, Apr 2026 [V-snip]
5. RAG chatbot for a pharmacy client (dosage and effects of their drugs). Accenture, Nov 2025 [V-snip]
6. Multimodal RAG across text, images, audio, video and tables. Infosys, Mar 2026; PwC [V-snip]
7. Batch pipeline that ingests support tickets and summarises them with a third-party LLM, plus rate limiting. Cloudflare Bangalore, Mar 2026 [V-snip]
8. In-memory LLM gateway: route to the best model on real-time metrics, with graceful fallback. Observe.AI, ~Oct 2026 [V]
9. LLM orchestrator circuit breaker (Claude→OpenAI traffic splitting at error thresholds). Emergent, Apr 2026 [V]
10. Agent that scores a file against rules and labels it qualified/acceptable/unqualified. Harvey (non-India) [V-snip]
11. Vector index with insert/update/delete, embedding and chunking (LLD, 30 min). Amazon India, Oct 2026 [V]
12. Service with two rate-limited downstreams, paid and free tiers, priority and fairness. Nanonets, Apr 2024 [V]
13. Rate limiter (generic). Teradata ×2 [V]

**Official practice prompts (Emergent)** [V]
14. Agent orchestration platform: thousands of agent tasks, retries, priorities, tenant isolation.
15. A/B experimentation framework for AI agent configurations (traffic split, metrics, significance, guardrails).
16. Per-user preview-environment deployment pipeline.
17. LLD: LLM request routing layer (model registry, rate limiter, health tracker, request pipeline).
18. LLD: chat message storage (branches, reactions, tool calls) with context-window retrieval under a token budget.
19. LLD: versioned document store with optimistic concurrency, rollback and compaction.

**Guide-only (not confirmed as asked)** [E]
20. Assistant over 2M support articles with a 2 s latency budget (techinterview).
21. Hindi + English support bot for an Indian bank; screen 10,000 resumes; "your LLM bill doubled" (weekday).
22. Multi-tenant Claude deployment with an eval harness (Perspective blog on Anthropic).
23. API for sampling from large models; batch optimisation; compliance for a regulated customer (Anthropic prep guide snippet).
24. Prompt caching and retrieval system (Anthropic prep list snippet).

---

## 5. FDE / customer-facing round prompts

**Decomposition** (Palantir-style; no official bank exists)
- Scaler's list of candidate-reported prompt types [V\* of blog]:
  - Cut ER wait times (admissions logs, rosters, bed feeds).
  - Faster ambulance response (call, traffic, GPS data).
  - Data platform for an enterprise with hundreds of disparate sources.
  - **Unify fraud detection across a bank's systems inherited from acquisitions.**
  - **LLM-based claim summaries for an insurer under state-level regulation.**
  - Diagnose a launch that missed revenue by 40%.
- Earlier file: "improve NYC traffic", "sync two employee record systems".
- **Rubric** (Scaler): clarify goal/user/constraints first; non-overlapping parts; explicit assumptions; at least two options per decision with trade-offs; adapt calmly to changes.
- **Suggested structure:** frame, success metric, data model (entities and owners), 3–5 workstreams sequenced by risk with a thin E2E path first, stress-test failure modes.
- Source: [Scaler](https://www.scaler.com/blog/palantir-decomposition-interview/).

**Customer simulation** (labs; prep-blog evidence)
- Scenario: "VP of Engineering at a 5,000-person fintech evaluating Claude for an internal copilot". The interviewer plays the buyer in a 45-min discovery call.
- Pushback line: "I'm not sure Claude does anything ChatGPT can't already do — convince me."
- Scored on discovering: their evaluation criteria, past failed AI deployments, hard constraints (compliance, latency, **data residency**), the specific workflow being replaced. Note-taking and reflecting back matter; pitching or opening an editor does not.
- Source: [Perspective blog, May 2026](https://getperspective.ai/blog/anthropic-applied-ai-engineer-interview-process-frontier-lab-2026/markdown). Its "filters ~60%" claim is unsourced [E].

**Product-judgment / behavioural FDE prompts** (aced.io, user-submitted) [V\*]
- "Your largest customer is advocating for a new feature not in your roadmap. What do you do?"
- "How would you explain a technical concept to a non-technical person?"
- "Why do you want to be a forward-deployed engineer?"
- "What is the project you are most proud of?"
- "Tell me about a time you made a mistake."

**Indian FDE-type roles seen**
- Quest AI FDE-3 (Bangalore, Nov 2026): 4 technical + 1 HR, 70 LPA CTC offer, no round details [V].
- Adobe FDE: "AI Assisted Engineering section via Hackerrank and then some scenario based technical engineering" (unanswered forum question) [V-snip].
- Google GenAI FDE L4: DSA rounds (snippet cut off) [V-snip].

**Practice scenarios derived from the above** [E, not reported]. These are written for the candidate's Tokyo enterprise background:
- (a) A Japanese manufacturer's VP wants an internal-docs copilot but data cannot leave Japan. Run discovery.
- (b) Your RAG pilot's answers were "wrong" per the customer's legal team. Triage live with them.
- (c) The customer asks for fine-tuning when RAG plus evals would do. Push back without losing them.

---

## 6. AI-tool policy snapshot (2025–26)

| Policy | Where seen |
|---|---|
| **AI required/encouraged and judged** | Emergent (any assistant; "prompting skills" noted) [V]; Composio take-home (logged) [V]; Atlassian "AI LLD" [V]; HSBC Codility with Claude Code [V]; Intuit "use ChatGPT to solve" [V-snip]; Meta Bangalore AI-enabled coding [V-snip]; AtomicAds build round "AI was allowed" [V]; Adobe FDE AI-assisted HackerRank [V-snip] |
| **AI prohibited** | Anthropic take-homes and live rounds unless stated [V]; Palantir (previous file); Composio's video walkthrough [V] |
| **AI-proctored (anti-cheating)** | Tiger Analytics OA [V-snip] |

[E] Prepare both modes. (1) Drive Cursor/Claude Code fast on an unfamiliar repo and review every diff. (2) Hand-write the same components with no AI: gateway, rate limiter, cosine top-k, chunker.

---

## 7. Gaps
- **AI-native Indian startups have almost no public reports.**
  - None found for: Mad Street Den, Haptik (AI roles), Uniphore (ML), Portkey, TrueFoundry AI roles (TrueFoundry SWE has DSA/LLD/HLD + "design Uber" + chief behavioural), Ema India (techinterview says "no first-hand candidate accounts"; a Naukri Jan 2026 "AI Resident" entry shows 1 round with 2 coding problems but was 403), Gushwork (no content), Krutrim GenAI (only 2024 SDE-2).
  - **Sarvam** rests on 2 undated accounts.
  - Glean India and Databricks India have no applied-AI reports, and their India AI JDs are 6+ YOE.
- **No India reports at all** for OpenAI / Anthropic / Cursor Applied AI or FDE. Loop info is US prep-site material.
- **Glassdoor was not readable directly.** The browser hit a TLS/cert error, and WebFetch returned 403 (tested on one review URL). All Glassdoor content is snippet-level and may be truncated or misattributed. Interview Query and Jointaro returned 429 (Jointaro was retried once and failed again). InterviewBit and Naukri Code360 returned 403.
- **Not covered: r/developersIndia, r/LocalLLaMA hiring threads and Analytics Vidhya question lists.** The search tool refuses reddit.com, and Analytics Vidhya was not searched. Only a second-hand roundup mention of an r/developersIndia thread exists. LeetCode post 8567685 ("GenAI & Agentic AI Roles | Mid-Sized Companies") now shows "Post not exist" (deleted).
- **The GFG GenAI tag is thin.** Relevant GFG posts found: ZS LLM Eng (≤2024), Accenture LLM Ops (Dec 2025), Accenture AI Eng (2024), Amazon AI Eng (undated). No GFG posts for the target startups.
- **Never seen in an India candidate report**, despite being prominent in prep guides:
  - KV cache, LoRA/QLoRA details, SFT vs DPO, vLLM/paged attention, prompt injection, LLM-judge calibration.
  - BM25 or tokenizer implementation.
  - The "debug a looping agent" prompt.
  - Treat these as lower priority for services/GCC loops, but still expected at labs and model companies (Sarvam inference, OpenAI/Anthropic) [E].
- **Tally caveat.** Counts are a manual tally over about 50 reports of uneven depth. Snippet-level reports may understate the questions asked. Several reports are for senior roles (EPAM, Fractal Sr DS, Teradata Senior). The closest level match is **Mastercard (1y5m)** and **ZS (14 months)**.
