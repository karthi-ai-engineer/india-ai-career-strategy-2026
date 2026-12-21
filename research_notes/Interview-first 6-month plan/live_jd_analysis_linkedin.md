# Live JD analysis: LinkedIn + company ATS boards (21 Dec 2026)

## Method

- **LinkedIn**: 38 keyword searches (13 role-title searches such as "Forward Deployed Engineer", "Applied AI Engineer", "Agentic AI Engineer", "GenAI Engineer", "SDE II GenAI"; 25 company-targeted searches such as Razorpay, Swiggy, Google, Atlassian, Sarvam, Microsoft), India, **posted in the last 30 days**. That gave 504 unique postings; after a title filter, **368 engineering JDs** were read in full through LinkedIn's public job-posting pages. Read-only: nothing was applied to, saved or messaged.
- **Skill coding** was automatic, using keyword regexes over the full JD text. A skill counts if it appears anywhere, required or preferred. Percentages are therefore "mention rates", not "must-have rates", and run ~10–20 points higher than the hand-coded Nov 2026 analysis.
- **Years** is the first "N years" figure in the JD (usually the headline minimum). Senior/Staff/Lead titles are excluded where stated.
- **Segments**: AIENG = AI/GenAI/LLM/Agent in title (216); FDE = forward deployed/deployment (31); SDE = other software roles (93); ML = ML engineer/scientist (28). "Services" = IT services/consulting/staffing employers (65).
- **ATS boards** (public JSON APIs, 21 Dec 2026): Sarvam (Ashby), Databricks, Glean, HackerRank, Rubrik, DevRev, Razorpay, Groww (Greenhouse), 100ms, Gushwork, Zeta (Lever), Composio (Ashby). 119 India engineering postings.

## 1. Skill mention rates by segment (% of JDs)

| Skill | AI Eng – product/GCC (n=166) | AI Eng – services (n=50) | FDE (n=31) | SDE (n=93) | AI non-senior, non-services (n=143) |
|---|---|---|---|---|---|
| Agents / agentic | **81** | 78 | **84** | 49 | 78 |
| Python | **79** | 80 | 77 | 39 | 80 |
| LLMs | 78 | 86 | 68 | 33 | 73 |
| RAG | **70** | 58 | 52 | 17 | 64 |
| Evals / evaluation | **66** | 52 | **71** | 22 | 64 |
| System design / distributed / scalable | 66 | 78 | 39 | **74** | 52 |
| Guardrails / safety / prompt injection | 48 | 28 | 39 | 19 | 47 |
| CI/CD | 48 | 62 | 39 | 40 | 48 |
| Customer / stakeholder | 47 | 74 | **84** | 44 | 48 |
| Vector DB | 44 | 56 | — | — | 41 |
| Observability / tracing (Langfuse, LangSmith, OTel) | 44 | 36 | 45 | 28 | 41 |
| AWS / Azure / GCP | 42 / 43 / 36 | 50 / 50 / 48 | 35 / 26 / 26 | 32 / 27 / 20 | 43 / 42 / 36 |
| LangChain / LangGraph | 40 / 40 | 50 / 30 | — | — | 38 / 34 |
| Docker / Kubernetes | 38 / 27 | 30 / — | 19 / 23 | 18 / 22 | 37 / 28 |
| MCP | 28 | 26 | 26 | 12 | 29 |
| Fine-tuning (LoRA etc.) | 27 | 28 | — | — | 25 |
| TypeScript / Node | 17 | — | **52** | 19 | 25 |
| SQL | 21 | — | 29 | 18 | 24 |
| "DSA / algorithms" in JD text | 19 | — | — | 27 | — |
| Java | 15 | — | 23 | **43** | — |
| Voice / speech | 13 | — | 26 | — | — |
| vLLM / inference serving | 8 | — | — | — | — |

(— = below the top 24 for that segment.)

**Caveat on the coding.** Several patterns also match boilerplate. "Voice" catches company blurbs (e.g. "give everyone a voice"), "safety" counts as guardrails, generic "evaluation" counts as evals, "client/stakeholder" counts as customer, and "scalable" counts as system design. So the rows for voice, guardrails, customer and system design overstate. The rows for Python, agents, RAG, LangGraph, MCP, TypeScript and Java are specific terms and reliable. The Nov 2026 figures were hand-coded must-have rates, so the two series are **not comparable** for trend claims.

**Readings [E]**
1. **The core is unchanged and confirmed at larger n.** Python + agents + RAG + evals appears in roughly two-thirds or more of every AI segment. This matches the 27 Nov 2026 hand-coded analysis (Python 78%, agents 76%, RAG 63%, evals 63%), now on 368 fresh JDs.
2. **Evals is the differentiator, not a niche.** Even allowing for the generic "evaluation" matches, eval work is named across most AI and FDE JDs. Combined with the interview evidence (evals as the "weed-out" round in applied-AI loops), it is the highest-leverage topic.
3. **FDE = AI core + customer-facing + TypeScript.** 52% of FDE JDs mention TypeScript/Node, a specific term. Customer-facing work is in the role definition by construction. Voice agents appear in specific FDE JDs (Telnyx, Prodigal, HighLevel, 100ms); treat this as a niche, not a requirement.
4. **MCP (~28%) and LangGraph (~40%) are named often enough** to justify one solid project each. Interviewers probe concepts (state, retries, tool loops, auth), not framework trivia.
5. **SDE roles at AI companies remain system-design and Java-heavy** (Java 43%). The AI flavour is secondary. Python candidates must confirm the language rule for machine-coding rounds with the recruiter.

## 2. Minimum experience (first stated figure), AI Eng + FDE, non-senior titles (n=146 with a figure). APPROXIMATE

**Read this table with care.** It is the first "N years" in each JD, taken by regex and not de-duplicated. Rubrik's role is reposted 7 times. The hand check in §3 found the regex figure **wrong for about half of the rows checked**: it picked up "1–2 years with LLMs" inside an 8+ year role, or "50 years" in company blurbs. The true distribution is shifted **upwards**. Use it only as a rough shape: few roles at ≤2, a big cluster at 3, and a long tail at 4–8+.

| Stated min | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8+ |
|---|---|---|---|---|---|---|---|---|---|
| Count | 2 | 8 | 19 | **37** | 23 | 22 | 5 | 8 | 22 |
| Cumulative % | 1% | 7% | **20%** | **45%** | 61% | 76% | 79% | 84% | 100% |

SDE titles (n=84 with a figure): ≤2 yrs 18%, ≤3 yrs 42%.

**What this means for the plan [E].**
- At ~2 YOE now (Dec 2026), a minority of non-senior AI roles are formally open (the regex says ~20%; the true figure is lower). They are mostly FDE and startup roles (§3 Band A). At ~2.5 YOE (Apr–Jun 2027), the "3 years" band, the biggest single bucket, becomes plausible. Indian recruiters often interview candidates about 0.5 year under a stated minimum when the profile matches. That is an estimate to test in the first applications.
- So apply in order: **Band A roles from month 3 (Mar 2027) → Band B "3+" roles from month 4–5 (Apr–May 2027).** Skip 4+-year roles unless referred.

## 3. Roles reachable at ~2–2.5 YOE: HAND-VERIFIED experience lines (21 Dec 2026)

Each minimum below was read from the JD's own experience sentence: LinkedIn public job page, Indeed JD, or the company's ATS JSON. These specific postings will close. The *employers* and *title patterns* are the signal, because they hire this profile repeatedly.

**Band A: open now at ~2 YOE (stated range includes 2)**

| Employer | Title | City | Verified experience line | Link |
|---|---|---|---|---|
| Oracle | Forward Deployed Engineer 2 | Hyderabad | "1–5 years of hands-on software engineering" | https://www.linkedin.com/jobs/view/4502079446 |
| Darwinbox | Forward Deployed Engineer | Hyderabad | "1–4 years of professional software engineering experience" | https://www.linkedin.com/jobs/view/4500824972 |
| Recrew AI | Forward Deployed Engineer | Bengaluru | "1–4 years of hands-on experience" | https://www.linkedin.com/jobs/view/4501312704 |
| Asper.ai | Forward Deployed Engineer | Bengaluru | "1–3 years" (ETL, full-stack, cloud) | https://www.linkedin.com/jobs/view/4499887165 |
| Isomorph AI | Forward Deployed Engineer | Bengaluru | "2–6 years of building and shipping real software" | https://www.linkedin.com/jobs/view/4494320602 |
| MSD (Merck GCC) | Associate Specialist, AI Engineer Agentic Products – FDE | Hyderabad | "Approximately 2–3 years of relevant experience" | https://www.linkedin.com/jobs/view/4503973673 |
| Aistra | Forward Deployed Engineer | Mumbai/Pune | "2 to 5 years shipping production software" | https://www.linkedin.com/jobs/view/4499239334 |
| Sia | Agentic AI Builder | Mumbai | "2 to 6 years of software or AI engineering" | https://www.linkedin.com/jobs/view/4496710192 |
| Grapes Worldwide | Founding Engineer – Agentic AI (Full-stack) | Gurugram | "2+ years shipping production software" | https://www.linkedin.com/jobs/view/4499238374 |
| Cornerstone OnDemand | AI Engineer | Hyderabad | "2+ years of software engineering experience" | https://www.linkedin.com/jobs/view/4504532403 |
| Qure.ai | SDE-III, LLM | Bengaluru | "Experience: 2–5 yrs" | https://www.linkedin.com/jobs/view/4499597316 |
| JioStar | SDE II – FullStack GenAI (frontend-heavy: React/TS) | Bengaluru | "2–4 years" | https://www.linkedin.com/jobs/view/4490460810 |
| Prodigal | Forward Deployed Engineer – AI Agents | Bengaluru | "2+ years" (preferred 1–3) | Indeed JD, 16 Oct 2026 (see `live_jd_signals_indeed_naukri.md`) |
| 100ms | AI Engineer – AI Agents (Healthcare) | Bengaluru | "2–5 years in software engineering … 1–2 years on AI-backed products" | https://jobs.lever.co/100ms/4c9f19c7-4432-4394-ba93-167319c68adc |

**Band B: 3+ stated; realistic from ~2.5 YOE with strong production-agent evidence or a referral [E]**

| Employer | Title | City | Verified experience line | Link |
|---|---|---|---|---|
| Snowflake | Forward Deployed Engineer, Frontier Engineering | Bengaluru/Mumbai | "3+ years of professional software engineering" | https://www.linkedin.com/jobs/view/4491549569 |
| Telnyx | Forward Deployed Engineer, India | Bengaluru | "3+ years building and shipping production software" | https://www.linkedin.com/jobs/view/4466415509 |
| Databricks | Forward Deployed Engineer (FDE) | Remote – India | "3+ years experience in software engineering or data platforms" | https://databricks.com/company/careers/open-positions/job?gh_jid=8876613002 |
| American Express | AI Engineer II (Agentic AI) | Bengaluru/Gurugram | "3+ years … including meaningful production experience with LLMs" | Indeed JD, 15 Dec 2026 |
| RingCentral | Agentic Systems Engineer | Bengaluru | "3+ years … including at least 1–2 years hands-on with LLMs or agentic frameworks" | https://www.linkedin.com/jobs/view/4497169809 |
| Amazon | SDE II, Alexa AI (several); MLE II Field AI Inference | Bengaluru | "3+ years non-internship + 2+ years design/architecture" | https://www.linkedin.com/jobs/view/4488085777 |
| Sarvam | SDE 2, API Platform; SDE 2 (on-prem, MCP) | Bengaluru/Delhi | "3+ years building production backend systems" | https://jobs.ashbyhq.com/sarvam/fd9ca9f7-c546-4264-acc6-ee4e58c0e693 |
| SAP | AI Platform Engineering Specialist | Bengaluru | "3–6 yrs" (title) | https://www.linkedin.com/jobs/view/4496125629 |
| JoVE | AI Engineer | Bengaluru/Delhi | "3+ years in AI/ML development" | https://www.linkedin.com/jobs/view/4498400647 |
| Lucidity | AI Evaluation & Reliability Engineer | Remote | "3–6 years" | https://www.linkedin.com/jobs/view/4495598808 |
| Apple (IS&T) | Applied AI Engineer | Bengaluru | "3+ years" | Indeed JD, 4 Nov 2026 |

**The regex got these wrong: NOT reachable in 2027.** Rubrik Senior AI Engineer (8+), Databricks Specialist Solutions Architect AI/ML (5+), Databricks AI Engineer – AI FDE ("extensive years"), Nextpower Applied AI (BS 5–8), Buildin Founding Engineer (3–10), Ritually Founding Applied AI (3–5), 30 Sundays Applied AI (3–6), Archer LLM Engineer (3 yrs in LLMs), Microsoft SWE II (4+ in the JDs read). Ecolab AI Engineer and HackerRank FDE: no minimum could be verified.

Big Tech and Indian-unicorn senior-titled AI roles (Google Cloud Applied AI, ServiceNow, Intuit, LinkedIn, Uber) were all 5–10+ yrs. In 2027 they are reachable only through the standard SDE-2/L4 ladders, which need the DSA + LLD + HLD loop.

## 4. Company-specific stack notes from live JDs

| Employer | What their India JDs ask for (Dec 2026) |
|---|---|
| Sarvam | Strong Python (asyncio, FastAPI), Go "or willingness to learn", Postgres + Redis (rate limiting, caching), SSE/WebSockets with backpressure, Kubernetes; MCP; on-prem/air-gapped deployment; LLM serving metrics (TTFT, inter-token latency) as bonus |
| Rubrik (AI) | Agent frameworks (Claude Agent SDK, Google ADK, LangGraph); **eval-driven development** (LangSmith, DeepEval, LLM-as-judge, Promptfoo, RAGAS); Supervisor multi-agent, ReAct/Plan-Execute; React/Next.js + FastAPI + Postgres; coding agents. (8+ yrs, so this is a target profile, not a target job) |
| 100ms | LLM engineering, evals, prompting, dataset creation, guardrails, voice turn-taking/latency; Python or JS; 2–5 yrs |
| Databricks FDE | Python/Java/TypeScript, agents, evals, customer; AI FDE lists RAG, LangChain, fine-tuning, PyTorch, MLOps, Spark |
| Snowflake FDE | Python, SQL, clouds, LLM/RAG/agents, evals, observability, guardrails |
| Amex AI Eng II | Agentic systems in production, backend + data pipelines + cloud, Kafka/K8s, **AI-assisted dev fluency**, regulated-industry judgement |
| Amazon SDE II (AI teams) | 3 yrs + 2 yrs design; distributed systems first; AWS (ECS, Lambda, DynamoDB, OpenSearch, Kafka); agent orchestration and token cost second |
| Microsoft SWE II | Mostly 4 yrs; C#/Java/C++/Python; agents/tool use; distributed services |
| PhonePe | Java/C++, system design, 3–5 yrs (no AI-titled roles open) |
| Walmart GT | SE III at 2–4 yrs: Java/Python, Kafka, microservices, DSA; senior roles add LLM/RAG/agents/MCP |
| Uber | AI roles all Staff/Senior (6–12 yrs); SWE II Data at 3 yrs |

## 5. ATS board snapshot (21 Dec 2026)

- **Sarvam**: 24 India engineering openings. Agent/deployment/API-platform roles at 3 yrs; Inference and Kernels performance roles at 2 yrs (CUDA/inference depth required).
- **Databricks**: India AI FDE/AI Engineer roles posted 11–15 Dec 2026. FDE (Remote India) asks 3+; AI FDE asks "extensive"; Specialist SA AI/ML asks 5+.
- **HackerRank**: FDE (Bengaluru, Oct 2026) still open; also Deep Learning Research Engineer (2 yrs).
- **100ms**: AI Engineer – AI Agents (2–5 yrs).
- **Glean**: India SWE roles at 6 yrs. Not reachable in 2027.
- **Razorpay, Groww, Zeta, Gushwork**: no AI-engineer postings on their boards today (Razorpay one Lead SDE; Gushwork an Implementation Engineer at 2 yrs).
- **Composio** (Ashby): see the interview dossier for its take-home format.
- **Not on public ATS APIs**: CRED, PhonePe, Meesho, Swiggy, Flipkart. Use LinkedIn, careers pages and referrals.
