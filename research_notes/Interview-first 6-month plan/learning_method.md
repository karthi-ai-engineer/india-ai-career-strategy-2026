# The learning method: how to study (not what to study)

For: a working engineer with ~2 years of experience, ~20 h/week, preparing 18 Jan – 4 Jul 2027 (24 weeks, Monday to Sunday).
Covers: DSA (Python), LLD / machine coding, HLD (system design), GenAI / agentic AI, behavioural stories, and 2 projects.
Researched on 21 Dec 2026. Evidence labels: **strong** = many studies or meta-analyses agree; **moderate** = real but smaller or more variable effect; **weak** = little direct evidence, or practitioner advice / correlational data only.

---

## (a) The 10 rules

1. **Test yourself; don't re-read.** Close the notes and recall: re-solve, re-draw, explain from memory.
   *Why:* Practice testing is one of only two techniques rated "high utility" in the biggest review of study methods. Re-reading and highlighting were rated "low". **Strong.** (Dunlosky et al. 2013; Roediger & Karpicke 2006; Adesope et al. 2017)

2. **Space your reviews and never cram.** Come back to each problem or concept after gaps that keep getting longer (the schedule is in section b).
   *Why:* Spaced practice is the other "high utility" technique. Longer gaps help you remember for longer. **Strong** for spacing in general. The exact gaps (1-3-7-14-30 days and the like) are a **heuristic**, not a proven optimum. (Dunlosky 2013; Cepeda et al. 2008)

3. **Try before you look, but set a time limit.** Struggle for 15–25 minutes, then take a hint or read the solution.
   *Why:* Trying a problem before being taught beats being taught first (g ≈ 0.36). This is a "desirable difficulty": effort that feels slow but makes learning stick, like rules 1, 2 and 6. Struggling well past the point of progress wastes time, though. **Moderate.** (Sinha & Kapur 2021; Bjork & Bjork 2011; NeetCode: "look at the solution if you're not making progress after 15–20 minutes")

4. **For a brand-new pattern, study 1–2 solved examples first, then switch to attempting problems yourself.**
   *Why:* Worked examples help most when a topic is new. The benefit disappears, or reverses, once you know the basics ("expertise reversal"). **Moderate.** (Renkl & Atkinson 2003; Kalyuga et al. 2003)

5. **Explain out loud why each step works, as if to an interviewer.** This is the "Feynman" habit.
   *Why:* Self-explanation improves learning (g ≈ 0.55). There is no direct research on the "Feynman technique" itself; self-explanation is the tested version. Interviews also grade how you communicate. **Moderate.** (Bisra et al. 2018; Tech Interview Handbook)

6. **Learn one pattern at a time first, then mix patterns.** Start mixing in **week 8**, with a weekly timed set of random problems from patterns you've already learned.
   *Why:* Mixing (interleaving) teaches you to *choose* the right method, which is the real interview skill. It works best when categories look alike, as LeetCode patterns do. Average g ≈ 0.42, but results vary a lot between studies. **Moderate.** (Brunmair & Richter 2019)

7. **Spend practice time on your weak spots, and get feedback.** Keep a mistake log and fix your top 2 repeated mistakes each week.
   *Why:* This is the core of "deliberate practice". How much practice explains skill is **contested**: under 1% of the variance in professions, 12% across all fields (Macnamara 2014), and more under re-analysis. Treat it as sensible, not magic. **Moderate / contested.**

8. **Build something tiny for every concept.** A 50–150 line demo beats 3 articles.
   *Why:* Building is retrieval plus elaboration: you must produce the idea, not just recognise it. There is no direct trial of "build to learn" for AI topics. **Weak** (practitioner consensus plus rules 1 and 5).

9. **Rehearse the real conditions: a timer, talking aloud, and another person watching.**
   *Why:* At interviewing.io, Google candidates who did more mock interviews passed phone screens more often (69% with 2 mocks vs 76% with 3). People with 5+ real interviews also did better. This is **weak** evidence: correlational, self-selected, a single platform. (interviewing.io)

10. **Protect sleep and the habit:** fixed study slots, if-then plans, 1 rest day a week, and never miss two days in a row.
    *Why:* Sleep supports memory consolidation, best shown for skills (**moderate**, older reviews: Stickgold & Walker 2007). If-then plans ("If it's 7 pm Mon–Thu, I open my tracker") raise follow-through, d ≈ 0.65 (**moderate**, Gollwitzer & Sheeran 2006). New habits took an average of ~66 days to become automatic. Missing one day did not break the habit, but frequent misses did (**weak**, one small study, Lally et al. 2010).

**On quantity, honestly:** in interviewing.io's data (~700 users, 100k+ interviews), the number of problems solved correlated only **r = 0.27** with interview performance. Gains kept coming up to about **500 problems** and flattened after that, so their advice is "aim for ~500". Hard problems counted for about 2× as much as mediums. With ~7 h/week of DSA, this plan reaches about **100 new problems**, each fully reviewed. That is well short of 500. Treating full review as more valuable than raw count is **my judgment, not their finding**. Your 2 years of experience help. If you have spare hours, put them into DSA first. (interviewing.io, Mroczka)

---

## (b) The DSA loop

### One problem, step by step

| Step | What you do | Time limit |
|---|---|---|
| 0. Worked example (only the first 1–2 problems of a NEW pattern) | Read the solution or watch the NeetCode video *first*. Close it. Code it from a blank file. Then do the normal loop on the next problem. | 30 min |
| 1. Restate | Write the input, output, constraints, 2 examples and 2 edge cases (empty, one element, duplicates, negatives…). | 3 min |
| 2. Plan out loud | Say the brute force and its Big-O. Then find a better idea and **name the pattern** ("sorted + pair → two pointers"). No code yet. | 7 min |
| 3. Code | Write clean Python. | 15 min |
| **Hard stop** | Total attempt time: **Easy 15 min / Medium 25 min / Hard 40 min.** If you've made no progress by minute 15, take **one** hint (topic tag or first line of the approach), then 5 more minutes. | — |
| 4. Test | Walk through your examples and edge cases by hand, then submit. | 3 min |
| 5a. If solved | Read the best solution anyway. Note any better idea. | 5 min |
| 5b. If stuck at the hard stop | Read the solution until you can explain **why** it works (≤20 min). **Close it. Re-code from a blank file now** (≤15 min). | 35 min |
| 6. Log | Add one row to the tracker (section f): pattern, colour, a one-line "trigger → technique", mistake type, next review date. | 3 min |

**Colour rating, used for scheduling:**
- 🟢 **Green:** solved alone, optimal, within the time limit.
- 🟡 **Yellow:** solved, but needed a hint, went over time, or was not optimal.
- 🔴 **Red:** needed the solution.

### Re-solve schedule (tiered, so reviews don't swamp you)

| Colour | Review 1 | Review 2 | Review 3 | Review 4 |
|---|---|---|---|---|
| 🟢 Green | Day 7: **plan-only** (say the approach and Big-O in 2 min) | — graduated | | |
| 🟡 Yellow | Day 3: **re-code from blank** | Day 14: plan-only | — graduated | |
| 🔴 Red | Day 1: re-code | Day 4: re-code | Day 11: re-code | Day 30: plan-only, then graduated |

- **Re-code** = blank file, timer on, solve in ≤12 min (medium) without looking.
- **Due on a non-DSA day (Tue, Thu, Fri)? Do it on the next DSA day** (Mon, Wed, Sat, Sun). Being 1–2 days late is fine, because the exact gaps are a heuristic.
- **If a review fails** (can't do it, or over time), the problem becomes 🔴 and restarts at Day 1.
- **Graduated problems** go into the "mixed pool". **From week 8**, once a week (in the Sunday DSA block), pull 2 random ones and solve each in 25 min with tags hidden.
- **Reviews come before new problems, on every DSA day.** Cap: **2.5 h of reviews a week.** If you go over the cap, stop adding new problems until it's back under.

**Workload check (why this fits):** at ~6 new problems a week (about 2 green, 2 yellow, 2 red):
re-codes = 2 yellow × 1 + 2 red × 3 = 8 × ~12 min ≈ 1.6 h; plan-only checks = 6 × ~5 min ≈ 0.5 h. **Reviews ≈ 2.1 h/week**, under the cap.
New problems take the rest of the ~6.75 h of DSA: ~6 × ~45 min ≈ 4.5 h.

**Realistic count over 24 weeks:**
- Weeks 1–8: ~6 new a week. Week 6 is a light week (no new problems) and week 8 starts the mixed sets. → ~40
- Weeks 9–16: ~4 new a week, because the mixed set and the 2nd mock take DSA time; week 12 is light. → ~28
- Weeks 17–24: ~3 new a week; week 18 is light. → ~21
- **Total ≈ 90–110 new problems** (more if many come out 🟢), plus ~50 mixed-set re-solves.

**Hards:** from week 10, make 1 of each week's new problems a **popular hard** in a pattern you're solid on (interviewing.io: hards count for about 2× a medium).

**When you're ready (NeetCode's bar):** you can solve most *unseen* mediums in 20–25 min while talking.

---

## (c) The concept loop (GenAI / agentic AI, HLD building blocks)

Use it for one concept per session, e.g. "chunking strategies", "RAG eval metrics", "tool calling", "consistent hashing", "Kafka partitions".

| Step | What you do | Time |
|---|---|---|
| 1. Pre-test | Before reading, write what you *think* the concept is and why it exists. Being wrong is fine: it primes learning. | 3 min |
| 2. Read | Read **one** primary source: official docs, the original paper's intro, or one top engineering blog. Write 5 bullet notes **in your own words** with the source closed. | 25 min |
| 3. Tiny build | One file, 50–150 lines, that shows the concept working. For example: chunk a PDF 2 ways and compare retrieval hit-rate on 5 questions; a 2-tool agent loop; an LLM-as-judge on 10 examples; a consistent-hash ring with 3 nodes. Push it to a `concepts/` repo. If it isn't done in 45 min, finish it in the next session. | 45 min |
| 4. Explain in 2 min | Set a phone timer and explain out loud, no notes: **what it is → why it exists → how it works → trade-offs / when NOT to use it → one number** (cost, latency, a typical value). Record it. Re-listen once. | 5 min |
| 5. Flashcards | Make 3–5 Anki cards, written as questions. Prefer *why* and *when* cards ("When would you pick BM25 over dense retrieval?") over pure definitions. | 5 min |
| 6. Revisit | Anki schedules the cards. In the Sunday review, re-explain 1–2 concepts from the past weeks. Reuse old demos in your projects where you can. | auto |

Anki settings: turn FSRS on, desired retention 90% (Anki's suggested start), **max 10 new cards a day, ≤15 min a day.** Delete any card you keep failing that doesn't matter for interviews.

---

## (d) The system design loop and the LLD loop

### System design (HLD) loop: one problem across two sessions

Fixed framework every time (Hello Interview "Delivery"): **Requirements (5) → Core entities (2) → API (5) → [Data flow (5)] → High-level design (10–15) → Deep dives (10)** ≈ 35–45 min.

**Session 1 (~1 h 45 min):**
1. **Building blocks first.** If the problem needs a block you can't explain in 2 min (cache, queue, sharding, CDN, rate limiter…), run the concept loop on it first.
2. **Attempt cold:** 45 min, timer on, on paper or Excalidraw, following the framework, talking out loud. No peeking.
3. **Compare:** read a strong answer key (Hello Interview breakdown, ByteByteGo, or a real engineering blog). Mark your gaps in red: missed requirement, wrong datastore, missing bottleneck, no numbers. (30 min)
4. **Log the gaps:** each gap becomes 1 flashcard or 1 line in the mistake log. (10 min)

**Session 2 (Sunday, 3 days later, 1 h):**
5. **Redo from a blank page in 35 min**, recorded and explained out loud. Then spend 10 min checking whether the red gaps are now fixed.
6. **Redraw an older problem:** in the same block, take the design from 2 weeks ago and redraw it plan-only in 15 min.

Plus: **one real architecture a week** (an engineering blog, e.g. Discord, Uber, Swiggy, Zerodha). This sits **outside the 20 h**: read it on your commute or at lunch (~30 min). Right after, write 5 lines in your phone notes: problem → design → the one trade-off they made.

### LLD loop: two formats, practise both

**Format A: LLD design round (~35 min, Hello Interview LLD framework):**
Requirements (5) → Entities & relationships (3) → Class design (10–15) → Implementation of the key methods (10) + trace one scenario (2) → Extensibility (5).

**Format B: machine-coding round** (60–120 min of working, runnable code; Indian candidates commonly report this round. That comes from interview-experience posts, not from research):
1. **Build v1:** timer at **90 min**. Get working code, clean classes, a small `main()` demo, and no over-engineering. Use patterns only where they clearly help.
2. **Compare:** read a reference solution. List what was cleaner (naming, separation, how state changes flow, error handling). (20 min)
3. **Rebuild from scratch the next Saturday (7 days later)**, target **60 min**. Same problem, no looking.
4. **Extension drill:** add one new requirement (undo, a new pricing rule, concurrency) in **20 min**. This tests whether your design really was extensible.
5. **Log:** time taken, mistakes, and one design lesson. A problem is "done" when the rebuild works in ≤60 min.

**Saturday LLD block (2 h), alternating:**
- **Week A:** a new machine-coding problem: build v1 (90 min) + compare (20 min) + log (10 min).
- **Week B:** rebuild last week's problem (60 min) + extension drill (20 min) + one Format A design round on a new problem (35 min) + log (5 min).

That works out to one new machine-coding problem and one design round every 2 weeks (~12 of each over 24 weeks).

---

## (e) Weekly rhythm (20 h/week alongside a full-time job)

### Default week

| Day | Hours | Blocks |
|---|---|---|
| Mon | 2 | Anki 15 min · **DSA** 1 h 45 (due reviews first, then new) |
| Tue | 2 | Anki 15 min · **GenAI concept loop** 1 h 30 · **Behavioural**: say one STAR story aloud, recorded (15 min) |
| Wed | 2 | Anki 15 min · **DSA** 1 h 45 |
| Thu | 2 | Anki 15 min · **HLD** 1 h 45 (building block or Session 1 of a design) |
| Fri | 0 | **Rest day** (minimum day at most) |
| Sat | 6.5 | Anki 15 min · **DSA** 2 h · **LLD** 2 h · **Project** 2 h · **Behavioural** 15 min (refine one story) |
| Sun | 5.5 | Anki 15 min · **Mock interview** 1 h (weeks 1–5: a self-recorded mock on one unseen medium; peer mocks from week 6) · **DSA** 1 h 15 (the 50-min mixed set lives here from week 8) · **HLD** Session 2 + old redraw, 1 h · **Project** 1 h · **Weekly review** 1 h |

**Totals:** DSA 6.75 · HLD 2.75 · LLD 2 · GenAI 1.5 · Project 3 · Anki 1.5 · Behavioural 0.5 · Mock 1 · Review 1 = **20 h**. (The architecture blog is extra: ~30 min on your commute.)

**Shift by phase (the master plan sets the content):**
- **Weeks 1–8:** keep the default. Mock slot = a self-recorded mock until week 5; first peer mock in week 6.
- **Weeks 9–16 (applications start around month 3–4):** **2 mocks a week.** Take the extra hour from DSA new problems, not from reviews.
- **Weeks 17–24:** **2–3 mocks a week**, few new topics, mostly mixed sets, redos and polishing the projects and stories.
- **Light weeks: 6, 12, 18 (~14 h).** No new topics: clear reviews, do one full mock, and catch up anything you skipped.

### Weekly review ritual (Sunday, 1 h)
1. **Score (5 min):** hours done, new problems, reviews done/due, mocks, Anki streak.
2. **Mistake-log scan (10 min):** find the **top 2 repeated mistake types** and write one concrete fix for each ("Before coding, write 3 edge cases").
3. **Blank-page recall (10 min):** from memory, write this week's patterns, concepts and design ideas on one page. Then check against your notes. Gaps → flashcards.
4. **Teach-back (10 min):** explain 1 concept and 1 system design building block, 2 min each, recorded.
5. **Plan next week (15 min):** put due reviews into the days, pick the week's weak area, check the master plan's targets.
6. **Career admin (10 min):** update the story bank and the application tracker.

### Minimum day (bad day, sick, late work): 30 min, no guilt
- Anki 10 min, **plus**
- 1 due DSA review (plan-only is fine) **or** a 2-minute out-loud explanation of one concept.
That keeps the chain alive. Rule: **a minimum day is a success; zero days are what break habits.**

### Habit rules (practical; partly evidence-based)
- Same slot, same place, every study day. Write your if-then plan: *"If it's 7:00 pm Mon–Thu, I sit at my desk and open the tracker."*
- Sleep 7+ hours. Never trade sleep for study.
- Phone in another room during blocks. Work 50 min, rest 10 min.

### Missed a week? Reset rule (practical, not research-based)
1. **Don't double up.** Never try to do two weeks in one.
2. **Day 1 back:** clear overdue reviews only, red ones first, capped at 2 h. Downgrade overdue green and yellow problems to plan-only checks.
3. **Skip the missed week's new material**, except anything the master plan marks "must-have". Move that to the next light week.
4. **Rejoin the calendar at the current week.**
5. Missed 2+ weeks: drop the lowest-value items first (extra hards, optional topics, project polish), never mocks or reviews.

---

## (f) Templates

### DSA tracker (one row per problem; keep it in a Google Sheet or this table)

| # | Date | Problem (link) | Pattern | Colour 🟢🟡🔴 | Time (min) | Trigger → technique (1 line) | Mistake type | Next review | Review history |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 2027-01-18 | LC 1 Two Sum | Hash map | 🟢 | 9 | "find pair with sum" → store complement in dict | — | 01-25 (plan) | |
| 2 | 2027-01-18 | LC 11 Container With Most Water | Two pointers | 🔴 | 25+ | "max area, two ends" → move the shorter side inward | Wrong pattern | 01-20 (Day 1, rolled to Wed) | 01-20 ✅ 10 min · 01-23 ✅ · … |

Sort by **Next review** on every DSA day. Anything due on or before today gets done first.

### Mistake log (one row per mistake, in DSA, LLD, HLD or mocks)

| Date | Area (DSA/LLD/HLD/AI/Behav) | Problem / question | Mistake type | What happened (1 line) | Fix rule for next time | Seen again? |
|---|---|---|---|---|---|---|
| 01-18 | DSA | LC 11 | Wrong pattern | Tried brute force with nested loops | "Max/min over pairs in an array → try two pointers first" | |
| 01-23 | HLD | URL shortener | Missed NFR | Forgot read:write ratio | Always ask about read/write ratio and scale in the first 5 min | |

**Mistake types (pick one):** Misread problem · Wrong pattern · Didn't know technique · Off-by-one / boundary · Missed edge case · Too slow (complexity) · Python syntax / API · Ran out of time · Didn't communicate · Missing requirement / NFR · Over-engineered.

### Concept tracker (AI and system design concepts)

| Concept | Source read | Demo link | 2-min explain recorded? | Anki cards made | Re-explained (dates) |
|---|---|---|---|---|---|
| Hybrid search (BM25 + dense) | docs link | concepts/hybrid.py | ✅ | 4 | 02-07, 03-07 |

### Mock debrief (fill in within 10 min of every mock or real interview)

| Date | Type | Platform / person | Question | Result (strong/ok/weak) | 3 things that went well | Top 2 things to fix | Added to mistake log? |
|---|---|---|---|---|---|---|---|

---

## (g) Mock interview plan

**Why:** interviews test performing under a clock while talking. You can only practise that live. The evidence that mocks help is weak but consistent, and peer feedback finds blind spots solo practice misses. (interviewing.io)

| Weeks | Mocks/week | What |
|---|---|---|
| 1–5 | 1 (self) | **Self-recorded mock:** an unseen medium, 35 min, talking the whole time, screen + voice recorded. Watch the first 5 min back and note filler, silence, jumping into code too early. |
| 6–8 | 1 peer | First peer mocks. Rotate **DSA → HLD → behavioural → LLD**. |
| 9–16 | 2 | 1 DSA + 1 rotating (HLD / LLD / behavioural / GenAI system design). Applications start: **real interviews count as mocks.** |
| 17–24 | 2–3 | Full loops: one weekend day = DSA + HLD back-to-back. Target companies' known formats. |

**Free options, use these first:**
1. **Exponent Practice (formerly Pramp):** free peer mocks (coding, system design, behavioural). The free tier has a monthly credit limit; check the current number when you sign up.
2. **Friends and colleagues:** swap mocks one for one with 2–3 people preparing too. Use a shared doc plus Excalidraw. Give each other the debrief template.
3. **Self-recorded mocks:** always available, zero cost.
4. **Optional, paid, later:** 1–2 expert mocks (e.g. interviewing.io) in weeks 14–20, for your weakest area only.

**Rules for every mock:**
- Unseen question, real time limit, camera on, talk the whole time.
- Fill in the debrief within 10 min. The **top 2 fixes go into next week's plan.**
- When you're the interviewer, take it seriously. Watching others is useful practice too.

---

## (h) Sources (web pages checked on 21 Dec 2026, unless marked "not checked")

**Learning science**
- Dunlosky, Rawson, Marsh, Nathan & Willingham (2013). *Improving Students' Learning With Effective Learning Techniques.* Psychological Science in the Public Interest 14(1), 4–58. Practice testing and distributed practice rated "high"; interleaving and self-explanation "moderate"; re-reading and highlighting "low". https://pubmed.ncbi.nlm.nih.gov/26173288/ · summary: https://www.psychologicalscience.org/news/releases/which-study-strategies-make-the-grade.html
- Roediger & Karpicke (2006). *Test-Enhanced Learning.* Psychological Science. https://pubmed.ncbi.nlm.nih.gov/16507066/ · press release (one-week retention 61% tested vs 40% study-only): https://source.washu.edu/2006/03/repeated-testtaking-better-for-retention-than-repeated-studying/
- Adesope, Trevisan & Sundararajan (2017). *Rethinking the Use of Tests: A Meta-Analysis of Practice Testing.* Review of Educational Research 87(3). 272 effect sizes; testing beats restudy. https://rex.libraries.wsu.edu/esploro/outputs/journalArticle/Rethinking-the-Use-of-Tests-A/99900601154801842
- Cepeda, Vul, Rohrer, Wixted & Pashler (2008). *Spacing Effects in Learning: A Temporal Ridgeline of Optimal Retention.* Psychological Science 19(11). The best gap grows with how long you need to remember. https://pubmed.ncbi.nlm.nih.gov/19076480/
- Brunmair & Richter (2019). *Similarity Matters: A Meta-Analysis of Interleaved Learning.* Psychological Bulletin 145(11). g = 0.42, highly variable. https://pubmed.ncbi.nlm.nih.gov/31556629/
- Bisra, Liu, Nesbit, Salimi & Winne (2018). *Inducing Self-Explanation: A Meta-Analysis.* Educational Psychology Review. g = 0.55. https://doi.org/10.1007/s10648-018-9434-x · summary: https://www.bps.org.uk/research-digest/self-explanation-powerful-learning-technique-according-meta-analysis-64-studies
- Sinha & Kapur (2021). *When Problem Solving Followed by Instruction Works: Evidence for Productive Failure.* Review of Educational Research. g ≈ 0.36 (≈ 0.87 after a publication-bias adjustment). https://doi.org/10.3102/00346543211019105
- Renkl & Atkinson (2003), *Structuring the Transition From Example Study to Problem Solving*, Educational Psychologist 38 (fading). Kalyuga, Ayres, Chandler & Sweller (2003), *The Expertise Reversal Effect*, Educational Psychologist 38, 23–31. Chapter overview: Renkl, "Learning from worked-out examples and problem solving", in *Cognitive Load Theory* (Cambridge UP, 2010): https://cambridge.org/core/books/cognitive-load-theory/learning-from-workedout-examples-and-problem-solving/DBA85CE81E9A7B1B090547D12E2F2A04 · plain-language overview: https://en.wikipedia.org/wiki/Expertise_reversal_effect
- Macnamara, Hambrick & Oswald (2014). *Deliberate Practice and Performance … A Meta-Analysis.* Psychological Science. 26% games … <1% professions. https://pubmed.ncbi.nlm.nih.gov/24986855/
- Bjork & Bjork (2011). *Making Things Hard on Yourself, But in a Good Way: Creating Desirable Difficulties to Enhance Learning.* In *Psychology and the Real World*. PDF hosted by the Bjork Lab (UCLA); the link resolves to a PDF, but its text was not machine-readable: https://bjorklab.psych.ucla.edu/wp-content/uploads/sites/13/2016/04/EBjork_RBjork_2011.pdf
- Stickgold & Walker (2007). *Sleep-Dependent Memory Consolidation and Reconsolidation.* Sleep Medicine. https://pmc.ncbi.nlm.nih.gov/articles/PMC2680680
- Gollwitzer & Sheeran (2006). *Implementation Intentions and Goal Achievement: A Meta-Analysis.* Adv. Exp. Soc. Psych. 38. d = 0.65. https://www.socmot.uni-konstanz.de/publications/implementation-intentions-and-goal-achievement-meta-analysis-effects-and-processes
- Lally, van Jaarsveld, Potts & Wardle (2010). *How are habits formed.* European Journal of Social Psychology. Habit formation took an average of ~66 days (range 18–254, the top extrapolated); one missed day didn't matter. UCL summary: https://www.ucl.ac.uk/news/2009/aug/how-long-does-it-take-form-habit · https://scienceblog.com/missing-a-single-day-didnt-significantly-set-back-the-forming-of-a-new-habit-in-a-ucl-study-which-found-new-daily-habits-took-an-average-of-66-days-to-become-automatic/
- Brown, Roediger & McDaniel (2014). *Make It Stick: The Science of Successful Learning.* Harvard University Press. (Book, ISBN 9780674729018; publisher page not checked.)
- Oakley & Sejnowski. *Learning How to Learn* (Coursera, Deep Teaching Solutions). Free course on chunking, focused vs diffuse thinking, and recall. https://www.coursera.org/learn/learning-how-to-learn

**Interview practice**
- NeetCode. *How to use NeetCode effectively.* 15–20 min rule; re-solve hard problems from scratch; readiness = unseen mediums in 20–25 min. https://neetcode.io/courses/lessons/how-to-use-neetcode-effectively
- Tech Interview Handbook (Yangshun Tay). *Coding interview prep.* Study one topic, then practise it right away; explain aloud before coding; ~100 h to be well prepared. https://www.techinterviewhandbook.org/coding-interview-prep/ · study plan: https://www.techinterviewhandbook.org/coding-interview-study-plan/
- interviewing.io (Mroczka). *How well do LeetCode ratings predict interview performance?* Problems solved r = 0.27; plateau around 500; hards ≈ 2× mediums. Undated on the page. https://interviewing.io/blog/how-well-do-leetcode-ratings-predict-interview-performance
- interviewing.io. *How do I know if I'm ready to interview at FAANG?* Mock count vs Google phone-screen pass rate (69% → 76%); 5+ real interviews helped. https://interviewing.io/blog/how-know-ready-interview-faang
- Hello Interview. *System Design Delivery framework.* https://www.hellointerview.com/learn/system-design/in-a-hurry/delivery · *How to prepare:* https://hellointerview.com/learn/system-design/in-a-hurry/how-to-prepare · *LLD Delivery:* https://www.hellointerview.com/learn/low-level-design/in-a-hurry/delivery
- Exponent. *Pramp is joining Exponent* (peer mocks now on Exponent Practice). https://tryexponent.com/blog/pramp-joining-exponent · https://www.tryexponent.com/blog/introducing-exponent-practice
- Anki FAQ (FSRS) and FSRS wiki on desired retention. https://faqs.ankiweb.net/what-spaced-repetition-algorithm · https://github.com/open-spaced-repetition/fsrs4anki/wiki/The-optimal-retention
- Community opinion (weak evidence; consistent with the above): LeetCode Discuss, "How to Leetcode Effectively", https://leetcode.com/discuss/general-discussion/443629/how-to-leetcode-effectively · Blind threads on mock frequency, https://www.teamblind.com/post/how-many-mock-interviews-do-you-do-a-week-dddkgwf4
