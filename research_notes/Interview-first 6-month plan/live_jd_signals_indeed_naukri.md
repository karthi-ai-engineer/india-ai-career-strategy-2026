# Live JD signals: Indeed + Naukri (21 Dec 2026)

Collected through the Indeed connector and a read-only Naukri search page. LinkedIn results are in `live_jd_analysis_linkedin.md`.

## Indeed: full JDs read (India, posted Oct–Dec 2026)

| Company | Role | City | Min exp (stated) | Must-have stack / asks | Notable "preferred" | Posted |
|---|---|---|---|---|---|---|
| Cisco (Supply Chain IT) | Software Engineer – Python, RAG, LLM, GenAI, Snowflake | Bengaluru | 5 yrs (Bachelor's) / 3 yrs (Master's) | Python backend, REST APIs, Snowflake SQL/data modelling, LLMs, RAG, agents, tool/function calling, prompt engineering | MCP / tool-based integrations, K8s/OpenShift, Docker, AI security & governance, Snowflake Cortex | 3 Dec 2026 |
| Apple (IS&T AiDP) | Applied AI Engineer | Bengaluru | 3+ yrs | Python (+ TS/Java/Go), architecting AI systems on cloud | LLM serving/inference, LangChain/LangGraph/CrewAI/AutoGen, RAG, fine-tuning, agent orchestration, **MCP + tool calling + OAuth**, DSA, one distributed system (Kafka/Spark/Flink), customer discovery | 4 Nov 2026 |
| American Express | AI Engineer II (Agentic AI) | Bengaluru | 3+ yrs incl. production LLM/applied ML | Shipped agentic systems users depend on; backend/APIs/data pipelines/cloud; modern LLM tooling; **fluency with AI-assisted/agentic dev workflows** | Regulated industry (fintech), founding-engineer experience, OSS in AI tooling | 15 Dec 2026 |
| Microsoft (CoreAI, Foundry Agents) | Software Engineer II – AI/ML Infrastructure | Bengaluru | 4+ yrs (C#/Java/Python) | Day-to-day AI agents & tool use, internet-scale services, distributed systems, reading large codebases | AI/ML internals, ML pipelines, LoRA deployment, evals, RL for agents | 5 Dec 2026 |
| YouTube (Google) | Forward Deployed Engineer, GenAI | Bengaluru | 4 yrs full-stack + system design | Backend (Java/Python/C++) **and** frontend (JS/TS), SQL/NoSQL, GenAI (LLMs) | Multi-step LLM apps, vector DBs/embeddings, **LLM evaluation pipelines**, SRE/DevOps, MCP servers, multi-agent systems, customer-facing/consulting | 13 Nov 2026 |
| Amazon (Ads AI Core Infra) | SDE II | Bengaluru | 3+ yrs dev + 2 yrs design/architecture | Distributed systems (concurrency, consistency, ordering), AWS (ECS, Fargate, Lambda, Kafka, DynamoDB, OpenSearch, CDK) | Agent orchestration, context optimisation, token cost, eval/feedback loops | 7 Dec 2026 |
| Prodigal (YC, Accel) | Forward Deployed Engineer – AI Agents | Bengaluru (in-office) | **2+ yrs** (preferred 1–3) | **Python + SQL**, LLMs/RAG/prompting, ownership, customer-facing | Production agents, **voice AI**, evals, Databricks/MongoDB | 16 Oct 2026 |
| HighLevel | Forward Deployed Engineer (Managed Agents) | Remote (India) | 4–7 yrs | LLM apps (prompting, tool calling, RAG, orchestration, **evaluation**), REST/webhooks/**OAuth**, customer discovery | Voice AI (telephony, STT/TTS latency), CRM; stack **Node.js/TypeScript · Python** | 17 Dec 2026 |
| Also seen (titles only) | OpenAI Applied AI Engineer (Delhi, Sep 2026); Databricks FDE (Remote, Dec 2026); Avature FDE / Senior FDE – Agentic AI (Bengaluru, Mumbai); Hitachi Energy GenAI/Agentic AI Engineer; Coherent Pixel FDE AI; Accenture AI_API Engineer – Agentic | | | | | |

### What the Indeed sample says [E]

1. **Minimum experience for good AI roles clusters at 3+ years.** Apple, Amex, Amazon and the Cisco Master's route ask for 3, Microsoft SWE II for 4, YouTube FDE for 4. Startups (Prodigal at 2+) are where ~2–2.5 YOE gets through cleanly. At about 2.5 YOE by mid-2027, the candidate is under several stated minimums by ~0.5 year. Indian employers often interview anyway when production agent experience is strong, but that is an estimate and should be tested in Wave 1.
2. **The same core shows up everywhere:** Python + LLM apps (tool calling, RAG, agents) + **evals** + APIs/backend + one cloud. Newer than in Nov 2026: **MCP + OAuth** (Apple, Cisco, YouTube), **AI-assisted dev fluency** as a stated requirement (Amex), **voice agents** (Prodigal, HighLevel), and **token cost/context optimisation** (Amazon, HighLevel).
3. **FDE roles want full-stack:** YouTube asks for TypeScript/JS frontend, and HighLevel's stack is Node/TS + Python. This confirms TypeScript as a must at working level, not optional.
4. **Big Tech SDE II stays distributed-systems-first.** Amazon's Ads role is about concurrency, consistency and ordering, with agents secondary. DSA plus HLD remain the gate.

## Naukri: market shape (21 Dec 2026)

Query: "Generative AI Engineer", Bengaluru, experience filter = 2 years. **436 results.**

| Facet | Top values |
|---|---|
| Top companies | Accenture 60 · Infosys 37 · Capgemini 11 · EY 10 |
| Industry | IT Services & Consulting 218 · Software Product **22** · Recruitment/Staffing 20 · Banking 13 |
| Company type | Foreign MNC 160 · Corporate 54 · Indian MNC 49 · Startup 32 |
| Salary facets | 3–6L: 148 · **6–10L: 237** · 10–15L: 180 (higher bands not shown on page 1) |
| Typical posted ranges | "1–5 yrs", "2–5 yrs"; examples: Hack And Grow 15–30L, Datazymes "AI Engineer – Claude" 16–28L, Next Learn 4–6L |
| Typical skill tags | Python, LangChain/LangGraph, RAG, AWS Bedrock, Azure, Databricks, Docker, CI/CD, prompt engineering |

**Interpretation [E].** Naukri's GenAI market at ~2 YOE is dominated by IT services and consulting, with salaries mostly ₹6–15L. That makes it the safety-lane channel. Product, AI-native and GCC AI roles at ₹25L+ are found mostly on LinkedIn, company ATS boards (Greenhouse, Lever, Ashby, Workday) and YC/VC boards. Use Naukri for safety and practice interviews (Infosys, Fractal, Synechron, Barclays GenAI roles all accept 1–5 yrs), not as the main pipeline.
