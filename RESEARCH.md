# What Memory Retains After the System Changes
## A research document for Mert Turna's AI memory website (v2)

Prepared: November 25, 2026
Status: Research only. Nothing in this document is published. It is the source base for a website draft being built separately.
Scope note: This version starts from scratch. It does not use runbeforeyouwalk.com as a template. That site was only the initial prompt to make a research site at all.

---

## 1. Executive framing

When a system updates — a fact is revised, a policy is replaced, a tool changes, a model is swapped, the world moves — an agent does not lose its memory. That is the problem. The memory stays, as text, in exactly the words it was written, and the agent reads it back with the same trust it had before the update. So the central question of agent memory is not "can the agent remember?" but "what, precisely, is retained in text and context after an update, which parts of it are still true, which parts are stale but plausible, which parts were never applicable to the new situation in the first place, and which parts must be reconstructed from the underlying record before the agent acts?" Anthropic's November 2026 engineering post gives the field a clean definition to work from: memory is knowledge gained from experience, retained between sessions as readable context, explicitly not weight changes, not in-conversation learning, and not compaction. Riley Ralmuto's Mnemos project pushes the same point from the builder side: an agent keeps what it decides to keep, in its own words, and wakes up reading those words. Mert Turna's three projects then supply the missing stress test. CORVUS shows a retained memory can be entirely correct and still inapplicable. Paper 2 shows that when messages revise, scope, and revoke earlier facts, the retained text does not update itself: state must be reconstructed somewhere (at read time, at query time, or at write time), errors written into maintained state almost never heal, and a benchmark for this can itself be invalid. The post-training project shows the maintenance process itself drifts, and that training the maintainer on gold updates narrowed, but did not close, that drift. Put together: after an update, retention is automatic and validity is not. The website this document supports should be built around that gap.

---

## 2. The starting tweet and its original: verification chain

### 2.1 The link as given

- URL supplied: https://x.com/rileyralmuto/status/2122579675738231170?s=48
- Handle: @rileyralmuto (Riley Ralmuto, also Riley Coyote; GitHub: Riley-Coyote)

### 2.2 Verification status: VERIFIED VIA SEARCH INDEX, with two limits stated

Correction applied November 25, 2026 (v3 pass). The earlier version of this section said NOT VERIFIED. That was superseded by a live browser investigation that could not load X directly but recovered the post from search indexes. The corrected account:

- The post exists. Author: Riley Coyote (@RileyRalmuto). Date: November 17, 2026. Multiple search indexes (DuckDuckGo, Bing, Brave) index the same URL and the same text.
- The post is NOT about memory, and it is not about Mnemos. It is praise for a realtime LLM vector steering tool built by an MIT researcher, which Ralmuto calls, in the indexed text, the coolest thing he has seen someone build in a very long time, and whose realistic use case he sees as long form writing. Paraphrased here; the indexed text is quoted nowhere in full on the site.
- Limit 1: a direct read on X was blocked. X returned a 403 for the post, for the author profile, and for the whole domain in that browser, so no direct read was obtained.
- Limit 2: the indexed text is truncated. It cuts off mid sentence, and the tail was not recovered from any snippet, aggregator, or archive. Nothing after the truncation point is claimed.
- A follow-up post by Ralmuto the same day (status 2122599360148230335, November 17, 2026) links the project on GitHub, which is how the original work below was identified.

So the starting link is a steering post, not a memory post. The memory framing of this document and the site is Mert's framing, not the post's. The post earns its place in this document for a different reason: Spaceship is a worked example of a human steering retained context in realtime, which is an interaction layer on top of retention, not a theory of retention. Section 2.3 covers Spaceship on those terms, and Section 2.4 covers Mnemos, the memory project by the same author that the earlier pass had assumed the post was about.

### 2.3 The original work the post points to: Spaceship

Primary source (project README, GitHub, read in full November 25, 2026):
- Project: Spaceship (Spaceship IDE). Author: Chuanqi Sun, MIT Media Lab (the README ties it to his upcoming MIT Media Lab thesis on coupling semantic and symbolic systems).
- Repository: https://github.com/chuanqisun/spaceship (public, MIT licence, created November 16, 2026)
- Live demo: https://chuanqisun.github.io/spaceship/ (simulator in the browser, with an option to go live using the visitor's own Cerebras and Gemini keys, stored in browser local storage)

Verified claims from the README (paraphrased, no long quotes):

- Conjecture: in the near future, LLM and decision models will reach 60 FPS interactivity, and the project demonstrates interaction paradigms that future would unlock.
- Focus monitor: visualise what the LLM is paying attention to, and use that to guide the human's focus toward what is important.
- Attention lock: force the LLM to pay more attention to specific phrases, so as to bias its future behaviour.
- Future Vector Steering: decompose the task into eigenvectors, tune each independently, and recompose them to influence the incoming text.
- Realtime regeneration: when generation is cheap and fast, explore alternative futures by scrubbing.
- Design notes that matter for honesty: most implementation was done with Claude Code, with the author hands on for UI and UX; the realtime experience required aggressive speculative generation and cache invalidation tied to user interaction (moving the main control backward empties future texts and cancels ongoing requests).

Why Spaceship belongs on this site, and where it stops:

1. Before / today, stated honestly. Before: steering a model's use of context meant editing a prompt, resubmitting, and waiting for a fresh generation; the context was a static input. Today, in this one research prototype: the retained text stays on screen, attention over it is visualised, parts of it can be locked, steering dimensions can be tuned separately, and the output regenerates in realtime as the human steers. That is a prototype claim from one README, not a field wide shift, and the site labels it that way.
2. The mapping to retention is this document's synthesis, not Sun's claim. Attention lock reads as a manual priority and validity signal: a human marks which retained phrases must govern, which is the human version of what a validity gate does automatically in Section 5 of the site. Scrubbing futures reads as exploring alternative reconstructions of the same retained context before committing to one. Focus monitoring reads as making the reader's use of retained text inspectable, which speaks to open question 7 (the reader is half the memory system).
3. The limit: Spaceship steers generation over text in a writing task. It does not test whether retained text is still true after a system update, it has no validity check, and none of its concepts are evidence for any retention claim on the site. It is an interaction layer section only. The site thesis does not depend on it.

### 2.4 The author's memory work: Mnemos

Riley Ralmuto is the solo builder of Mnemos (repository: Riley-Coyote/mnemos-mcp), a local-first MCP server that gives an agent a persistent memory written in the agent's own words.

Primary source (project README, GitHub):
- https://github.com/Riley-Coyote/mnemos-mcp

Verified claims from the README (paraphrased, quotes kept short):

- The agent decides what to keep and writes it in its own words: what it learned about the person, what they decided together, what it got wrong. Each new session, it reads that back before the first user message. That read-back is the product; everything else serves it.
- Memory is one SQLite file on the user's own machine. No account, no cloud dependency. Uninstalling Mnemos leaves the file in place, on the stated grounds that the file is the agent's.
- Memories fade unless they are used. When a memory has nearly faded, the agent is asked what that memory taught it, and the answer is kept as a lesson, so the lesson can outlast the detail.
- Beliefs change only by the agent's own verdict. No other model writes its memory in its place. Captures are signed with the model ID that wrote them.
- A correction or an explicit forget closes the old memory for good; ordinary decay only fades it. (This state distinction — active / dormant / archived, and closed vs. reopenable — is documented in detail in the independent Agent Memory Atlas entry: https://neoneye.github.io/agent-memory-atlas/systems/mnemos-mcp/)
- The agent that helped build Mnemos has kept its memory in Mnemos since July 2026. The README is explicit that the same memories saved as plain files performed about as well on factual recall in their own test; what plain files do not do, in the author's account, is get the agent to keep them and wake with them.

Closest verified posts by the author (via AGI Hunt's index of his X posts, November 2026; treat AGI Hunt as a secondary index, not the post itself):

- November 12, 2026: Mnemos "living memory" submitted to the Nous Research Hermes hackathon, framed as "tell it once, it remembers in every room." First public deliverable of a system described as roughly two years in the making. Index: https://agihunt.info/en/e/1a1cca4cdcf77c1ae74683ac3ce
- November 19, 2026: "Mnemos Ledger," a design for anchoring agent memory and identity on-chain, so memory outlives its machine, with signed history. Index: https://agihunt.info/en/e/1a1f16b4d089838aa708f130848
- November 20, 2026: mnemos-mcp open-sourced (MCP server plus Hermes plugin, Apache-2.0, Python/SQLite). With it, previously withheld blind-evaluated recall tests on up to two years of real work history, same model, same questions, blind judge: Mnemos recall reported at 65% vs. 35%, 41% vs. 14%, and 42% vs. ~22% against Claude Code's native memory across three rounds, i.e. roughly double. These are the author's own tests, not independently reproduced; the Atlas entry notes no result file behind the README figures is committed in the repo. Index: https://agihunt.info/en/e/1a1f6538856bf2b7f5edaf38fd8
- November 21, 2026: mnemos v0.6.7 on the Hermes marketplace (agent decides what to keep, in its own words; memories fade unless used; explicitly remembered items never fade; one local SQLite file per profile, surviving plugin removal), and a separate post calling the hackathon submission a waste of time, money, and sanity after two years of building. Index: https://agihunt.info/en/p/1a1fd9827c5d79228a961f770c2

### 2.5 Why Mnemos matters for the site's question

Mnemos is the purest public statement of the "retention is text" position:

1. What survives a session boundary, a model change, even an uninstall, is a file of sentences the agent wrote about its own experience.
2. Survival is not validity. Mnemos therefore builds machinery around the retained text: fading, lesson extraction at the point of fading, verdict-gated belief change, corrections that close a memory permanently, and signing (which model wrote this, under which system).
3. That machinery is an admission: if you retain text across system changes, you need explicit processes for what happens when the text and the world diverge. That divergence is exactly what Mert's work measures.

---

## 3. Anthropic, "The components of agent memory" (primary source, read in full)

- Author: Lance Martin, Anthropic Engineering
- Published: November 6, 2026
- Primary URL: https://www.anthropic.com/research/components-of-agent-memory
- Character: an engineering report with internal evaluations, not a product launch and not a peer-reviewed paper. All numbers below are Anthropic's own, on Anthropic's own models, with no independent reproduction reported in the post.

### 3.1 The definition (the load-bearing part for this site)

Anthropic defines agent memory, paraphrased closely, as: knowledge Claude gains from experience, including interactions with users and tasks it has been assigned, that it retains between sessions, saved as context it can read later.

It then explicitly excludes three things that are often confused with memory:

1. Changes to model weights (the internal parameters set during training).
2. In-context learning (knowledge gained within a single conversation).
3. Compaction (summaries Claude writes that replace older turns so work can continue in a new context window).

Implication for the "after an update" question: under this definition, a system update (new model, new weights, new harness) does not erase memory, because memory was never in the weights. Memory is the folder of text that carries over. The update changes the reader, not the text. Everything that follows in this document is a consequence of that split.

### 3.2 Memory as a prediction

Anthropic frames a memory note as a prediction about the future: writing down a rule predicts the pattern will recur; writing down a verified fact predicts a future session will want to rely on it without re-checking. Salience judgment — deciding, in the moment, what deserves to survive, before knowing what comes next — is therefore the core skill being tested, not storage capacity.

### 3.3 The four layers

Bottom to top:

| Layer | What it holds | How it is filled | Key risk after an update |
|---|---|---|---|
| Transcripts | A searchable event log of sessions; the raw record | Recorded automatically | Complete but inert: search finds a match, not necessarily the true or current one |
| Memory notes | Salient observations, rules, verified facts, plans, written by the agent | Written in-session; corrected offline | A note wrong from the start, or made wrong by drift, is read and trusted later |
| Memory representations | Organised structures, principally wikis: linked pages the agent writes and maintains about a subject | Built and pruned over many offline sessions | Can grow larger than the source and abstract nothing; concurrent writers can overwrite each other |
| Injected context | A small set of notes loaded into every new session automatically | Promoted up from below by the offline process; loaded by the harness | Highest leverage and highest risk: an incorrect note here is carried into every session, costs tokens every session, and loading a note does not guarantee the agent acts on it |

A fifth element sits beside the stack, not in it: dreaming, offline model inference over the stored records between sessions (the term and the sleep-time compute idea are credited in the post to Letta and UC Berkeley researchers). Dreaming reads transcripts and can write to every layer above them.

Concrete size discipline at the top layer: Claude Code loads only the first 200 lines or 25 KB of its MEMORY.md index at the start of a session. The header is an index of what the agent knows and where to find it, not the knowledge itself.

### 3.4 CL-Bench: what a persistent text directory is worth

Setup: a database question-answering task from Continual Learning Bench (CL-Bench) 1.0, run in Claude Managed Agents. Each question starts in a fresh session. The only thing that persists between sessions is a memory directory. After each answer, the agent is told the correct solution and may write memory to help with future questions.

How models used it differed sharply (all Anthropic's reporting):

- Sonnet 4.6: generated theories about why an answer was wrong, but left a scattering of files of untested guesses.
- Opus 4.7: consolidated notes into a single reference document and began marking facts as checked vs. unconfirmed.
- Sonnet 5: marked each answer confirmed after grading and wrote a correction when wrong.
- Opus 5: first to fully close the loop — entries typically carried a rule, how it knew the rule was true, earlier answers, and warnings about traps discovered.
- Opus 5.5 and Sonnet 5.5: also closed the loop, scoring about the same as Opus 5 with memory, from slightly higher no-memory baselines.

Scores (mean reward, no memory vs. with memory store; reported in the post's Figure 3 and consistent across independent summaries of the post):

| Model | No memory | With memory |
|---|---|---|
| Claude Opus 5.5 | 0.655 | 0.838 |
| Claude Sonnet 5.5 | 0.644 | 0.833 |
| Claude Opus 5 | 0.564 | 0.828 |
| Claude Opus 4.7 | 0.383 | 0.700 |

Steering results, which matter directly for "rules about what to save":

- Merely telling the model a memory folder was available was enough for Opus 4.7 and Opus 5 to gain noticeably.
- Imposing one fixed rule per test about what to write backfired at the frontier: with a "record only failures" rule, both Opus 5 and Opus 4.7 lost much of the performance boost memory otherwise gave them. Anthropic's stated practice for frontier models is simple guidance (write a note when a person asks, or when something is clearly worth remembering) and leave the salience judgment to the model.
- Steering helped older models most: prompting Sonnet 4.6 to read its memory before answering and to test its theories nearly doubled its score. Sonnet 5 did this unprompted, reading memory before answering 9 times out of 10; Sonnet 4.6 did so less than half the time. A memory directory the model never opens is, in effect, disk usage.

### 3.5 Pokemon: salience, and the cost of retaining state the world re-tells you

Setup: Claude playing Pokemon Red, one run each of Sonnet 3.7 and Fable 5 compared at roughly 10,000 steps, each with a memory folder it could read and write.

- Sonnet 3.7 wrote indiscriminately: 413 memory files across 225 folders, an archive of encounters, items, and characters. It earned one badge.
- Fable 5 wrote nine files in two folders plus a single top-level global.md (current goal, a plan for the gyms, and its own rules for using memory). It earned four badges. Opus 5.5, with a similarly small, continuously rewritten folder, beat the game.

Anthropic's own diagnosis, paraphrased: Pokemon's game state changes constantly, so a detailed retained record continuously goes out of date, and the agent spends increasing time combing its own memories instead of playing (at one point Sonnet 3.7 spent 17 steps creating six files and deleting nine, taking no game actions). The useful division Fable 5 found: do not store what the environment re-displays every turn (money, map position — readable off the screen); store what exists only if the agent works it out and writes it down (strategy, plans, tested rules). This is the cleanest published statement of a retention rule for changing systems: retain the derived and the durable, re-read the volatile.

### 3.6 Dreaming corrects memory: the transcript as ground truth

Because notes are written from in-session judgment, a note can be wrong from the start or drift as the environment changes, and a later session will read and trust it. Dreaming is the counter-process: test the note against the original transcript and rewrite it if it fails.

Worked example from the post: during Pokemon, Claude wrote, incorrectly, that a PokeCenter was on the east side of Mt. Moon, then compounded it by marking the mountain done. Acting on the retained note, it walked off a one-way ledge back to the route it came from, three times, and the run ended without reaching Cerulean City. A dreaming pass over that memory folder checked the note against the session transcript, caught the error, and rewrote it; with the corrected note, Claude went back through Mt. Moon and reached Cerulean City.

Design lesson: correction is possible only because the transcript layer was retained underneath the note layer. Delete the raw record and there is nothing to check a stale note against. Retention of the lowest layer is what makes the upper layers repairable after an update.

### 3.7 Dreaming builds representations: the Stainless wiki

Setup: an internal corpus from Stainless, a software company Anthropic acquired in May 2026 — about 350,000 files, roughly 420 million tokens. An evaluation set of 25 questions. Opus 5 agents, over 128 sequential sessions, explored the files and wrote, corrected, and merged linked wiki pages, coordinating through a shared log.

Results:

- Wiki-only answering: performance grew from 13% to 48% of graded criteria as dreaming scaled from 2 sessions to 128.
- Wiki plus search: aggregate score rose from 54% to 61% as the wiki grew, against 53% for search alone, and used about 20,000 fewer tokens per question.
- Task dependence (Harvey LAB legal benchmark plus a merger document set): on 24 merger questions, more than half requiring cross-document synthesis, Claude scored 87% consulting the wiki vs. 73% with search alone. On a LAB task where brief criteria were retrievable from a single document by text search, the wiki showed no clear gain. On another LAB task the wiki grew larger than the source documents themselves — Anthropic's own Borges comparison: a map as large as the empire, abstracting nothing.

### 3.8 Dreaming promotes, focuses, and fills gaps — and can damage memory

- Promotion: dreaming can float notes into injected context so the next session starts with them. Anthropic is explicit about the discipline required: injected memory spends tokens in every session, an incorrect promoted note propagates to every session, and adherence falls as instruction files grow. Much of dreaming's work at this layer is keeping it small, demoting detail downward and leaving links behind.
- Focusing, and a failure caused by shared writing: on a LAB acquisition task, several agents wrote simultaneously to a shared table of contract terms; the table summarised poorly and dropped facts, and a brief generated from that wiki met only 41 of 57 facts (72%). A reflection loop rewrote the wiki-building instructions (each contract gets its own page, written by a single agent, quoting terms word for word rather than summarising into a shared table), and the rebuilt wiki met 100% of the graded criteria, up from 72%.
- Gap filling: a second dreaming pass found nine links pointing to a wiki page that did not exist, repointed them to an existing page for the same document, and added three new pages including an index.

### 3.9 Anthropic's own open questions (end of the post, paraphrased)

- When should memory be created: in-session capture makes details immediately available but pulls attention from the task; dreaming moves the work to the background but its outputs may not be immediately accessible.
- How to keep memory reliably up to date: models make wrong predictions, write rules that are wrong from the start, and memory drifts as the environment changes. Checking all memories continuously is impractical; dreaming likely has to focus on information likely to change, with cadence tuned, for example, by access frequency.
- Whether transcript search alone should be the foundation, with representations as an accelerant, given that maintaining representations costs compute and can accumulate errors and hallucinations.
- The framing limit Anthropic states itself: no model can really know what a future turn will need.

### 3.10 What Anthropic does NOT study

Worth stating on the site, because it is where Mert's work starts: Anthropic's evaluations test retention across sessions of substantially the same task and environment. They do not isolate the case where the underlying system of record itself is revised, scoped, and revoked by later messages, where the retained text is a history of mutually contradicting updates, and where a single consequential action must be taken from the reconstructed current state. Nor do they test a retained memory that was correct in its source case being applied to a different current case. Those are Paper 2 and CORVUS respectively.

---

## 4. Taxonomy: what survives an update

An "update" here means any of: a fact in the world changes; a later message revises, scopes, or revokes an earlier one; a policy, tool, or schema changes; the model or harness reading the memory changes; or the task changes while the memory does not. After any of these, the retained text is unchanged. Its status is not.

### 4.1 Forms of retention (rows)

1. Verbatim text — transcripts, raw histories, source documents. Retained exactly. The ground truth other layers are checked against.
2. Notes — short agent-written observations, rules, facts, plans. Retained exactly as written, including the moment's misjudgment.
3. Representations — wikis, graphs, structured summaries, maintained state snapshots. Retained as a derived structure; derivation choices (what was merged, summarised, overwritten) are themselves retained and mostly invisible later.
4. Injected context — the small always-loaded layer (index files, system-level notes). Retained and re-read in every session, whether or not it is still true.
5. State snapshots — an explicit maintained record of "current state" (Paper 2's write-time state; a database row; a config). Retained as a claim about now, with no internal marker of which updates it has and has not absorbed.

### 4.2 Status after an update (columns)

A. Still valid — the retained item describes the current system correctly and applies to the current case.
B. Stale but plausible — the item was true, the system has moved, and nothing in the text signals that. The most dangerous category, because it reads exactly like A.
C. Inapplicable — the item is true somewhere (its source case, its original scope) and false here: wrong entity, wrong scope, superseded by a narrower override, or a precedent whose remedy does not fit the current state.
D. Must reconstruct — the item cannot be taken at face value at all; current state has to be recomputed from the underlying record (transcript, event history) under the update semantics (scope, authority, revocation, revert) before acting.

### 4.3 The matrix, filled

| Form retained | Still valid (A) | Stale but plausible (B) | Inapplicable (C) | Must reconstruct (D) |
|---|---|---|---|---|
| Verbatim text / transcripts | The record of what was said and done; Anthropic's ground truth for correcting notes | Almost never stale as a record — but a search hit from it can be an old, superseded fact presented without its later revision | A quoted or duplicated old message re-entering as if current (Paper 2 treats duplicates as no-ops for exactly this reason) | Any "current state" question: the transcript contains every version, so the current one must be reconstructed, not retrieved |
| Notes | Verified rules and facts that survive checking (CL-Bench closed-loop entries: rule plus how it was verified) | The Mt. Moon PokeCenter note: wrong, trusted, acted on three times until dreaming checked it against the transcript | A rule learned in one scope applied in another; a plan for a task that has changed | Notes about volatile state (balances, positions, prices) that the environment itself re-reports — Anthropic's Pokemon lesson: re-read, do not retain |
| Representations (wikis, graphs) | Cross-document synthesis a search cannot do (Stainless wiki, 13% to 48%; merger questions 87% vs. 73%) | Pages not revisited since the source changed; summaries that quietly dropped facts (LAB contract table, 72% of facts) | A representation built for one goal used for another; a wiki larger than its source, abstracting nothing | Representations built by concurrent writers, or merged from conflicting sources, need rebuilding from source, not patching |
| Injected context | A small, verified index: what the agent knows and where to find it (MEMORY.md, first 200 lines / 25 KB) | A promoted note that was true at promotion time; it now enters every session unchallenged | Instructions written for a previous task, policy, or user, loaded into a session they do not govern | Anything in this layer whose truth is time-sensitive: because it bypasses search and judgment, it must be re-validated, not merely re-read |
| State snapshots (maintained state) | Write-time state kept by a strong updater: Paper 2 exploratory 0.81 exact match vs. 0.44 for read-time retrieval | The central Paper 2 finding: once an updater writes a decision-relevant error into maintained state, it almost never heals before the decision; periodic re-grounding made corruption worse, not better | State at the wrong scope: a global value read where a narrower override governs, or the reverse (newest does not win under scope and authority) | Snapshots after revocations, reverts, and conditional overrides: the correct value is a function of the whole history, not of the last write |

### 4.4 Rules the evidence supports

1. Retention is free and automatic; validity is neither. Every system above retains text perfectly and validates it only if a separate process (dreaming, a validity gate, a gold engine, a human) does the work.
2. The lower the layer, the safer the retention and the more work at read time. Transcripts do not go stale as records, but they answer nothing by themselves. The higher the layer, the more useful and the more dangerous: injected context acts on every session, so its errors do too.
3. Scope and authority beat recency. "Newest wins" is false in Paper 2's semantics and in real systems: a later general update does not override an earlier specific one, an unauthorised update changes nothing, a duplicate refreshes nothing, and a revert erases as if the event never happened.
4. Derived state must be reconstructible. If a note, wiki page, or snapshot cannot be traced to and checked against the verbatim record, its staleness is undetectable. Anthropic's dreaming works because transcripts are kept; Paper 2's forensics work because a gold engine can recompute state.
5. Some things should not be retained at all: volatile state the environment re-reports (Pokemon), and, at the limit, whole histories — see Section 6.4 on forgetting.

---

## 5. Mert Turna's work, mapped onto the taxonomy

Sources: Paper 2 revised manuscript and reframe proposal in ~/workspace/technical-bear/paper2-revision/; CORVUS paper PDF in ~/workspace/arxiv-submit/corvus-paper.pdf; post-training scoping note, run decisions, and sync log in ~/workspace/technical-bear/post-training/. Status labels are part of the findings and must travel with them onto the site.

### 5.1 Paper 2 — "Where Should an Agent Reconstruct Operational State?"

Status: final revised manuscript (33 pages, revision pass completed November 23, 2026). Submitted to arXiv November 22, 2026 and declined by arXiv moderation November 23, 2026; no public arXiv ID exists. Journal route in progress, primary target TMLR. A reframe (below) is proposed and awaiting the author's decision; it has NOT been applied to the manuscript.

The problem, in the paper's own terms (paraphrased from the abstract and problem formulation):

- Before acting, a tool-using agent must reconstruct the current state of the world from a history of messages that revise, scope, and revoke earlier facts.
- That reconstruction can happen in three places: at read time (the actor infers state from retrieved records), at query time (a separate resolver call produces explicit state), or at write time (an updater maintains state as each event arrives).
- The benchmark is executable: gold state and the correct consequential action are computed by a state engine, not annotated. The engine's semantics are the taxonomy's column D made precise: operations include Set/Replace, AddDelta, Revoke, ScopedOverride, ConditionalOverride, Revert, and Duplicate; scope precedence runs from most to least specific (for example, in the RFQ domain: job over account over supplier over global); unauthorised operations are rejected anti-updates; derived fields are recomputed after every event. Newest does not win: recency is overridden by scope, authority, duplication, and reverts.
- Access at decision time is bounded (at most B characters of memory content), which is what makes the reconstruction location a real trade-off rather than a formality.

Findings, with their exact epistemic labels:

1. Exploratory pipeline comparison (NOT a confirmatory location verdict). On 24 synthetic templates the study itself had already exposed, a write-time pipeline whose updater was a frontier model scored 0.81 exact-match accuracy against 0.44 for read-time retrieval (repeated draws pool to WTS-Strong 119/144 exact vs. RAW 64/144; per-actor ranges 0.792–0.833 vs. 0.417–0.458). The comparison is of two complete pipelines, confounded by information access, schema, and exposure. It must not be presented on the site as "write-time beats read-time."
2. Query time was not validly measured. The original resolver's output never fit the actor's budget (its traces averaged 4,363 characters against a 2,000-character budget; 0/48 as a format failure, not a measurement of resolution quality). A bounded projection of the saved resolver output (QTR-B) scored 0.46 exact match vs. 0.44 for read-time, a difference of +0.02 with an interval spanning zero. Design finding, independent of resolution quality: resolver format and actor budget interact as a hard constraint on query-time reconstruction.
3. Updater forensics (framing-independent, the result the reframe proposes to headline). Once a write-time updater wrote a decision-relevant error into the maintained state, that error almost never healed before the decision. Periodic re-grounding made corruption worse. In taxonomy terms: a state snapshot in column B (stale but plausible) tends to stay in column B; self-correction from inside the same maintained state is not a repair mechanism.
4. The validity gate, and a benchmark that failed its own audit. The paper predeclares a shortcut gate for its own generator: can relevance of an event to the decision be predicted from surface features (text, source role, metadata) rather than from state? The pilot generator leaked badly (text AUC 0.999, source-role AUC 0.996; two state-free heuristics, newest mention and most authoritative source, each reached 66.7% action accuracy). A revised generator (r4) removed the role leak (0.440) but text AUC remained 0.952, and the next revision (r5) still failed the gate (entity-masked text AUCs 0.77–0.88 against a 0.70 threshold). The benchmark is therefore explicitly not frozen, and the pilot comparisons are described in the paper as uninformative about which architecture is better on realistic histories, while remaining informative about failure stages and updater reliability. A confirmatory design on independently authored scenarios is preregistered.
5. Failure staging. Of read-time's errors in the historical taxonomy, most were evidence failures (the required updates never reached the actor in usable form) rather than reasoning failures with complete evidence: RAW was correct in 15/20 cells with a complete evidence slate vs. 6/28 with an incomplete one. Retention had happened; delivery of the still-valid subset had not.

The proposed reframe (REFRAME-PROPOSAL.md, not applied to the manuscript): retitle toward "Reconstructing Operational State for Tool-Using Agents: An Executable Benchmark, a Validity Audit, and an Exploratory Comparison," demote the title question to a motivating question, and headline, in order: the executable benchmark and engine semantics; the validity-audit method with its worked, self-caught failure; the updater-corruption forensics; and the exploratory, confound-labelled pipeline comparison.

Site presentation decision (v3, default taken under Mert's GO, overridable by him): the website presents Paper 2 in the reframed voice, meaning the benchmark, the validity gate, and the forensics are headlined and the title question is treated as the motivating question. That is a presentation default for the site only. It does not change the manuscript, whose reframe remains proposed and not applied, and the site must keep saying so.

Mapping to the site's question: Paper 2 is the "changed systems" half of the project. The system of record changes under the agent, message by message. What is retained is the full contradictory history plus, in the write-time arm, a maintained snapshot. Paper 2's answer to "what survives an update" is: everything survives, including the superseded, the revoked, and the unauthorised; survival is the default, and current truth is a computation over what survived, not a property of any single retained item.

### 5.2 CORVUS — "Successful but Inapplicable Memories in Tool-Using Support Agents"

Status: research note (Protocol v0.6.2), Paper 1. Live page: mertturna.com/corvus.

Question: a past trajectory can be correct in its source case but inappropriate to copy into a similar current case. Does such a precedent reduce decision accuracy relative to a less-similar memory with matched action exposure?

Design: two pinned GPT-4.1 models (GPT-4.1 and GPT-4.1 mini) each solve the same 100 synthetic support tasks under five memory conditions. All non-empty memories describe successful source experiences; the treatment varies only whether the memory's state-specific decision fits the current task. Comparisons are matched on action counts, tool-name multisets, and tool overlap; current request, policy, simulator state, tools, model settings, and scorer are fixed within each comparison.

Result (a bounded null, and it must be reported as one):

- Misaligned-similar and action-matched memories both score 100/100 on critical decisions for GPT-4.1 mini and 99/100 for GPT-4.1. The paired average difference is zero percentage points for each model; GPT-4.1 has one observed loss and one gain, both safe non-completions rather than wrong remedies.
- Exact tool trajectories still differ on 13/100 mini tasks and 6/100 GPT-4.1 tasks in the primary comparison: the inapplicable memory changed behaviour without changing the scored decision.
- The paper states its own limits: this shows no observed average decision penalty on this high-accuracy suite. It does not establish equivalence, does not explain the models' use of memory, and does not imply inapplicable precedents are harmless in other settings. The tasks deliberately remain solvable without memory: CORVUS tests interference from a precedent, not dependence on retained history.

Mapping: CORVUS is column C (inapplicable) isolated. The retained memory is verbatim, successful, similar, and wrong for the current state — and on this suite the models absorbed it without a decision penalty, while their trajectories moved. For the site, CORVUS is the counterweight to any simple "stale memory is dangerous" story: danger is an empirical question with a null result on the record, and the honest version of the site keeps that null visible.

### 5.3 Post-training — train the updater not to drift

Status: Run 1 completed November 21, 2026 and FAILED its predeclared gate. Runs 2 and 3 followed; Run 3's gate evaluation was still in progress at last sync and trending below Run 1, with no verdict until 90/90. Cumulative spend at last report roughly $1,230–1,240 against a $5,000 all-in cap for this project.

Premise (scoping note, November 11, 2026): Paper 2's write-time strategy only won with a frontier-model updater. A weaker updater fell to roughly 0.60–0.66 in calibration, and its maintained state diverged from gold in 13 of 24 histories. Candidate 1, settled with Xiao Liang as lead collaborator: is state updating a narrow, trainable skill, such that a small post-trained updater can match the frontier one?

Run 1 design (locked before training): Qwen/Qwen2.5-7B-Instruct, QLoRA rank 16, alpha 32, 2 epochs, learning rate 2e-4, 6,000 training examples drawn only from training families (family-disjoint split), targets are generator-derived gold patches ({"ops": [...]}), loss on the patch only, no corrupted-state or rollout data in training. Evaluation on a frozen set of 90 held-out histories, each updater consuming its own maintained state throughout (never reset to gold). Predeclared three-leg gate, all three required: (1) trained action-only accuracy at least frontier minus 5 points; (2) trained state-divergence rate at most half the untrained base's; (3) trained updater cost per history at most 10% of frontier cost.

Run 1 result (final, 90/90):

| Condition | Exact | Action-only | Diverged histories |
|---|---|---|---|
| Trained updater (Run 1) | 66/90 | 67/90 | 45/90 |
| Frontier updater | 68/90 | 72/90 | 68/90 |
| Untrained base | 20/90 | 20/90 | 90/90 |
| Full-history baseline | 28/90 | 38/90 | n/a |

- Leg 1 (accuracy): trained action-only 0.744 vs. threshold 0.75 (frontier 0.80 minus 5 points). FAIL, by one history. Paired bootstrap vs. frontier: −0.056, 95% CI [−0.156, +0.044].
- Leg 2 (divergence): trained 0.50 vs. threshold 0.50 (untrained 1.00). PASS, exactly at the bar. Training halved divergence; 40/90 histories never diverged.
- Leg 3 (cost): trained $0.6248 per history vs. threshold $0.1062 (10% of frontier's $1.0623). FAIL, by roughly 5.9x, on serving-cost accounting for the declared serial workload.
- Failure analysis (30 sampled failures): divergence onset spread across all steps, from step 1 to step 197; 117 invalid first attempts, none recovered. Gold-input single-step diagnostics were kept separate from rollout scoring, by design, to distinguish basic update errors from accumulated drift.

Mapping: this is the maintenance process itself as the thing that changes. The "system update" here is every event; the updater is the component entrusted with keeping retained state current, and left untrained it diverged on every single history. Training on gold updates is a real, measurable intervention (divergence halved, accuracy from 20 to 67 action-correct), and it still was not enough on accuracy or cost. For the site: "train the maintainer" is a partial answer to staleness, with a failed gate on the record to prove the partiality.

### 5.4 The three projects as one argument

1. Retention is text (Anthropic's definition; Mnemos's design). What crosses a boundary is words.
2. Words do not track the world (Paper 2). Under revision, scope, and revocation, current state is a computation over retained words, and maintained shortcuts of that computation corrupt silently and persistently.
3. Words can be valid and still wrong here (CORVUS). Applicability is a separate axis from truth, and on one clean suite its decision cost measured zero — a null that disciplines the whole argument.
4. Maintenance is a skill, and it drifts (post-training). The component that keeps retained state current can be trained, measurably improves, and still fails a predeclared bar.
5. Measurement itself must be gated (Paper 2's validity audit). A benchmark whose surface features leak the answer will certify any of the above claims falsely; the gate that caught Mert's own generators is the methodological counterpart to dreaming's transcript check: verify the instrument against the ground truth before trusting what it says about memory.

---

## 6. The wider field, only where it bears on retention after updates

### 6.1 LongMemEval and the knowledge-update ability

LongMemEval (Wu et al., ICLR 2025; arXiv:2410.10813, v2, March 4, 2025) is a benchmark of long-term interactive memory in chat assistants: 500 questions across five abilities (information extraction, multi-session reasoning, temporal reasoning, knowledge updates, and abstention), with histories at roughly 115K tokens (S) and 1.5M tokens (M) per question. The paper's abstract reports commercial chat assistants and long-context LLMs showing a 30 percent accuracy drop on memorising information across sustained interactions. (This replaces an earlier draft line in this document that said 30 to 60 percent; the v2 abstract says 30 percent, and the abstract is what is cited here.)

The knowledge-update slice, corrected and verified November 25, 2026 from the primary sources below:

- By `question_type` in the pinned dataset file, knowledge-update is 78 of the 500 items.
- Abstention is not a separate question type in the data. Per the authors' README, a `question_id` ending in `_abs` marks an abstention item inside one of the six types. Of the 78 knowledge-update items, 6 carry the `_abs` suffix, so the slice is 72 answerable items plus 6 abstention variants, 78 in total. Across the whole file there are 30 `_abs` items (multi-session 12, temporal-reasoning 6, knowledge-update 6, single-session-user 6).
- Verification method: counted directly from the pinned dataset file `longmemeval_oracle.json` (commit-pinned link below) on November 25, 2026: 500 items; type counts temporal-reasoning 133, multi-session 133, knowledge-update 78, single-session-user 70, single-session-assistant 56, single-session-preference 30; knowledge-update `_abs` ids are 6aeb4375_abs, 031748ae_abs, 2698e78f_abs, 2133c1b5_abs, 0ddfec37_abs, f685340e_abs.
- An external Codex research draft reported the same 72 plus 6 split before this verification. The split is now verified independently here; the draft itself is not a source.

Why answer accuracy and retrieval completeness can diverge, from the authors' own evaluation design:

- The authors score two different things with two different tools. Question answering is scored by `evaluate_qa.py`, which judges a system's written hypothesis against the expected answer. Retrieval is scored separately against the dataset's evidence labels: `answer_session_ids` for session-level recall and the `has_answer: true` turn labels for turn-level recall (README, Dataset Format).
- The retrieval evaluation always skips the 30 abstention items, because they refer to non-existing events and have no ground truth answer location (README, Memory Retrieval). So retrieval completeness is computed over a different, smaller item set than answer accuracy.
- It follows that the two numbers measure different failure points and neither implies the other. A system can retrieve every evidence session (complete retrieval) and still answer with the superseded value, a reading failure. It can also retrieve only part of the evidence and still answer correctly when the retrieved part happens to carry the updated value. For knowledge updates specifically, retrieving the session with the old value and the session with the new value are both "evidence" in the labels, so completeness alone does not say which value the reader used. Any claim of the form "retrieval was complete, therefore the update was handled" is not supported by this benchmark's design.

What LongMemEval does and does not show for this site:

- Its updates are user fact changes inside a chat history: a user states a fact in one session and changes it in a later session, and the current value is the later one. That is the closest public analogue to revision inside a retained history.
- It is not a system change. No tool, schema, policy, model, or harness changes in LongMemEval, and nothing in its design tests whether retained text stays valid after the system around it changes. Validity after a system change is therefore NOT VERIFIED by LongMemEval, and the site must not cite it as evidence for that claim. Paper 2 remains the site's source for changed-system behaviour, with its own labels attached.

Two cautions carried from before: headline vendor numbers on LongMemEval and LoCoMo are disputed (the Mem0 and Zep benchmark disagreement is unresolved, and scores are highly backbone-sensitive), so the site cites the benchmark's design and its knowledge-update category, not vendor scoreboards.

Sources:
- Paper: https://arxiv.org/abs/2410.10813 (v2, revised March 4, 2025)
- Authors' code and schema, commit-pinned: https://github.com/xiaowu0162/LongMemEval/tree/9e0b455f4ef0e2ab8f2e582289761153549043fc (README sections Dataset Format and Memory Retrieval, read November 25, 2026)
- Pinned dataset file, counted directly: https://huggingface.co/datasets/xiaowu0162/longmemeval-cleaned/blob/98d7416c24c778c2fee6e6f3006e7a073259d48f/longmemeval_oracle.json

### 6.2 Zep / Graphiti: validity windows instead of overwriting

Zep's temporal knowledge graph (Graphiti) is the field's most direct architectural answer to "what happens to a fact when it is updated": facts are edges with bi-temporal validity windows (when the fact was true in the world, and when the system learned it), so an update invalidates a fact rather than deleting it, and both versions remain queryable with their intervals. In taxonomy terms, Zep refuses to let a retained item pretend to be current: staleness is represented in the data model. Paper reference: arXiv:2501.13956 (vendor-reported results; treat performance claims as vendor claims).

### 6.3 Letta (MemGPT) and sleep-time compute

Letta's tiered design (agent-edited in-context memory blocks, plus out-of-context recall and archival stores) is the origin, with UC Berkeley, of the sleep-time compute idea Anthropic's dreaming builds on: use idle time between interactions to reorganise existing context. Relevance here is the division of labour: in-session writing captures salience at the source; offline passes do the correction and reorganisation that in-session writing cannot. That is the same division Mnemos implements with fading and lesson extraction, and the same gap Paper 2's forensics expose when no such pass exists for maintained state.

### 6.4 Mem0 and MIRIX, briefly

Mem0 represents the extraction-and-CRUD approach: an LLM extracts facts from conversations into a vector (optionally graph) store, with add/update/delete operations decided at write time. Its relevance to this document is as the mainstream write-time position: decide at ingestion what the current fact set is. Paper 2's results are the cautionary evidence for that position when the decider is fallible. MIRIX extends the taxonomy side (multi-type memory: core, episodic, semantic, procedural, resource, knowledge vault) and is worth one line on the site as evidence the field is converging on typed retention with different update rules per type, rather than one undifferentiated store. Neither system's vendor benchmark claims are relied on here.

### 6.5 Forgetting as a feature: Scaling Discovery Requires Forgetting

Tan et al. (arXiv:2610.20563, October 14, 2026; UC Berkeley, Stanford, Bespoke Labs) study automated research agents that plateau as history accumulates and become anchored to early attempts. Their intervention is periodic total forgetting: discard every agent's session and the entire candidate history, keep only the best candidate found so far, and restart fresh from it. Across four tasks (heuristic programming, an algorithmic optimisation problem, kernel optimisation, model-training script improvement), a four-agent team with forgetting beat parallel agents by up to 15% and a single agent by up to 39% at the same budget.

Source: https://arxiv.org/abs/2610.20563

Relevance: the limiting case of the taxonomy. When retained context's column-B and column-C mass grows large enough, the winning move is not better reconstruction but deletion of everything except one verified artefact. Note the asymmetry with agent memory's usual goal: this is discovery search, where history is a liability by design of the task; it does not follow that personal or operational memory should be wiped. The site should present it as the boundary case that defines when retention itself is the problem.

---

### 6.6 Pinned, status only: Jev-Mem and memory systems with a typed control plane

Status: PINNED, November 25, 2026. Scoped as an experiment, not run, no results. This section is a status label and a cross-reference, not a summary of findings.

Jev-Mem (Jiang, Li, and Li, UT Dallas; arXiv:2609.23986, September 21, 2026) puts a typed classifier, Jev from TypeSafe AI, in charge of memory control decisions (typing, routing, scoring, budget, stopping) and reserves the language model for writing and final reasoning. Its relevance to this document is one question: could a fast typed decision layer serve as the validity gate in front of a trained updater, instead of asking a generative model to make every small decision? Mert's post-training project supplies the other side of that comparison: a Qwen2.5-7B helper trained to update maintained state, whose Run 1 failed its predeclared gate on accuracy and cost (Section 5.3).

The full comparison, the access verdict (the Jev classifier is not in the public repository; live mode needs a TypeSafe hosted key), the draft four-leg gate, and the four decisions waiting on Mert are in EXPERIMENT-jev-vs-helper.md in this repository. Nothing from that experiment belongs in site copy, beyond a short status-labelled pin, until Phase 1 produces numbers and those numbers are added to this document first, per AGENTS.md.

Source: https://arxiv.org/abs/2609.23986 ; code at https://github.com/libingzheren/Jev-Mem

---

### 6.8 Reasoning models: what intermediate reasoning is retained and what is discarded

Status: VERIFIED from primary vendor documentation and papers on December 5, 2026 (with Wayback Machine snapshots, commit-pinned repository links, and arXiv versions recorded per entry). Reasoning models produce intermediate reasoning tokens before answering. Across the major APIs, whether that intermediate state is retained across tool calls, turns, or sessions is an explicit protocol contract, and every provider defines conditions under which retained reasoning is dropped or invalidated when the conversation prefix, tools, or model changes.

#### 6.8.1 Anthropic Claude Messages API: `thinking` blocks, `signature`, and preserved thinking

- System and date: Anthropic Claude Messages API (Claude 3.7 through Claude 4.x, 5.x, Fable 5.x, and Mythos 5.x; docs read December 5, 2026).
- Verification status: VERIFIED (primary official documentation).
- What is retained (literal record): Assistant responses carry `thinking` content blocks ahead of `text` or `tool_use` blocks, each with an encrypted `signature` field: `{"type": "thinking", "thinking": "...", "signature": "WaUjzkypQ2mUEVM36O2Txu...."}`. When `display` is `"omitted"` (the default on many models), the `thinking` string is empty, while `signature` still carries the encrypted copy of the full reasoning. On preserved-thinking models, `prefix_mismatch_behavior` controls whether a prefix failure returns a 400 error or drops failing blocks, and the response field `input_transformations` reports which thinking blocks the API dropped or let through.
- Where it sits: In the client-held `messages` array, inside the `content` array of each assistant message, echoed back verbatim on subsequent API calls.
- When it is read: Within a tool-use turn (including interleaved thinking between tool calls), the client must pass every `thinking` block back complete and unmodified alongside its `tool_use` block so Claude can continue building the response. Across assistant turns, Claude Opus 4.5+, Sonnet 4.6+, Haiku 5.5, Fable 5+, and Mythos 5+ keep prior-turn thinking blocks in context by default and bill them as input tokens (overridable via the `clear_thinking_20251015` context-editing strategy). Earlier Opus and Sonnet models and Haiku models through Haiku 4.5 keep only the turn in progress and automatically strip older thinking blocks on the server.
- What is discarded: Raw chain-of-thought text is never returned to the caller (only a summary or an empty `thinking` field). On last-turn-only models, prior-turn thinking blocks are stripped from context automatically. On preserved-thinking models, a thinking block is bound to its exact prefix (`system`, `tools`, and all prior messages), to compatible models, and on newer models (Fable 5.2, Mythos 5.2, Sonnet 5.5, Haiku 5.5) to the originating or linked account: changing the prefix fails the prefix check (400 error or dropped per `prefix_mismatch_behavior`), switching to an incompatible model or account drops those blocks for that request without mutating client `messages`, and redacting secrets or untrusted text from history requires removing every thinking block after their first appearance.
- What the source does NOT establish: The documentation does not publish empirical accuracy measurements showing how often preserved prior-turn thinking helps versus anchors the model to stale assumptions after a task or world-state change.
- Primary sources (all read December 5, 2026):
  - Thinking: https://platform.claude.com/docs/en/build-with-claude/thinking (sections "How thinking works", "Preserving thinking blocks", "Thinking block preservation by model"; Wayback snapshot December 2, 2026: https://web.archive.org/web/20261202130414/https://platform.claude.com/docs/en/build-with-claude/thinking)
  - Preserved thinking: https://platform.claude.com/docs/en/build-with-claude/preserved-thinking (sections "What a thinking block is tied to", "Switch models and back", "Accounts and cloud platforms", "Secrets and untrusted text"; Wayback snapshot November 29, 2026: https://web.archive.org/web/20261129150051/https://platform.claude.com/docs/en/build-with-claude/preserved-thinking)
  - Thinking in tool and multi-turn workflows: https://platform.claude.com/docs/en/build-with-claude/thinking-tool-workflows (sections "The rules this walkthrough applies", "How interleaved thinking changes the flow"; Wayback snapshot November 20, 2026: https://web.archive.org/web/20261120204117/https://platform.claude.com/docs/en/build-with-claude/thinking-tool-workflows)
  - Context windows: https://platform.claude.com/docs/en/build-with-claude/context-windows (section "The context window with thinking"; Wayback snapshot December 3, 2026: https://web.archive.org/web/20261203125416/https://platform.claude.com/docs/en/build-with-claude/context-windows)

#### 6.8.2 OpenAI o1 through o3 and o4-mini: from always-discarded reasoning items to tool-adjacent retention

- System and date: OpenAI o1-preview, o1-mini, o1, o3-mini (2024 to early 2025) contrasted with OpenAI o3 and o4-mini (released April 16, 2025; API docs and cookbook read December 5, 2026).
- Verification status: VERIFIED (primary OpenAI API documentation, commit-pinned OpenAI Cookbook notebook, and April 16, 2025 system card).
- What is retained (literal record): In the Responses API, each reasoning step produces a reasoning item in `output` exposed by an opaque identifier (for example `{"id": "rs_6820f383d7c08191846711c5df8233bc0ac5ba57aafcbac7", "type": "reasoning", "summary": [...]}`), linked across calls via `previous_response_id` (when `store: true`) or replayed in `input`.
- Where it sits: Server-side in the Responses API when `store: true`, referenced by `previous_response_id` or reasoning item IDs in `input`. In the stateless Chat Completions API, no reasoning item is stored or accepted back.
- When it is read: For `o1`, `o1-preview`, `o1-mini`, and `o3-mini`, reasoning items were always ignored in follow-up API requests even if the caller included them in `input`. Starting with `o3` and `o4-mini` in the Responses API, reasoning items adjacent to function calls (specifically between the latest function call and the previous user message) are included in the model's context so the model does not restart its reasoning after a tool round trip.
- What is discarded: Raw reasoning tokens are never exposed via the API (only summarized form, billed as output tokens). In multi-turn conversations without tool calls, prior-turn reasoning tokens are discarded from context between turns. In the Chat Completions API, reasoning items are never included in the model's context, even during multi-step function calling.
- What the source does NOT establish: The April 16, 2025 o3 and o4-mini System Card lists "memory" among ChatGPT product capabilities and describes tool use inside chains of thought (Section 1), but does not specify API-level persistence rules or measure failure rates when a retained tool-adjacent reasoning item becomes stale.
- Primary sources (all read December 5, 2026):
  - OpenAI Reasoning best practices: https://developers.openai.com/api/docs/guides/reasoning-best-practices (section "How to keep costs low and accuracy high"; Wayback snapshot December 3, 2026: https://web.archive.org/web/20261203143913/https://developers.openai.com/api/docs/guides/reasoning-best-practices)
  - OpenAI Cookbook, commit-pinned (archived recipe): https://github.com/openai/openai-cookbook/blob/7f437422/examples/responses_api/reasoning_items.ipynb (sections "How Reasoning Models work", "Encrypted Reasoning Items")
  - OpenAI o3 and o4-mini System Card (April 16, 2025): https://cdn.openai.com/pdf/2221c875-02dc-4789-800b-e7758f3722c1/o3-and-o4-mini-system-card.pdf (Section 1 "Introduction", Section 2 "Model Data and Training")

#### 6.8.3 OpenAI Responses API (GPT-5.6 and GPT-6.x): `encrypted_content`, `reasoning.context`, and prefix-edit drops

- System and date: OpenAI Responses API for GPT-5.6, GPT-6.1 Sol, and GPT-6.2 (docs read December 5, 2026).
- Verification status: VERIFIED (primary official documentation).
- What is retained (literal record): Reasoning items in the response `output` array include an opaque `encrypted_content` property by default in stateless or Zero Data Retention (`store: false`) mode (the legacy `include: ["reasoning.encrypted_content"]` parameter is accepted for compatibility but no longer required). Cross-turn reuse is controlled by `reasoning.context` (`"auto"`, `"current_turn"`, or `"all_turns"`), and each response reports the effective mode in `reasoning.context`.
- Where it sits: Server-side when `store: true` (via `previous_response_id` or a conversation object), or client-side in the replayed `output` items when `store: false` or under Zero Data Retention (where `encrypted_content` is decrypted in memory for the request, never written to disk, and discarded after generation).
- When it is read: Pre-GPT-5.6 models default to `reasoning.context: "current_turn"` (active-turn reasoning only). GPT-5.6 models and GPT-6.1 Sol support and default to `reasoning.context: "all_turns"`, rendering available compatible reasoning items from earlier turns into the next sample whenever the request supplies prior response items. OpenAI's deployment checklist advises using `all_turns` when task goals, assumptions, and priorities remain stable, and using `current_turn` when earlier reasoning is no longer relevant and might anchor the model to an outdated approach.
- What is discarded: Raw reasoning text is never returned by the API. Under `current_turn`, prior-turn reasoning is not rendered into later turns. Persisted reasoning can be reused only within the same compatible model family. Starting with newer frontier models (documented for GPT-6.2), any prefix edit (modifying earlier messages, shortening past tool outputs, editing `tools` or `text.format` instead of appending `configuration_update` or `additional_tools`, or custom non-append compaction), certain model changes including downgrades, or end-user or organization changes causes the API to drop subsequent reasoning items.
- What the source does NOT establish: The documentation does not report quantitative error rates for outdated-approach anchoring under `all_turns` or specify an automated validity check to decide when a caller should switch from `all_turns` to `current_turn`.
- Primary sources (all read December 5, 2026):
  - Reasoning models guide: https://developers.openai.com/api/docs/guides/reasoning (sections "How reasoning works", "Preserve reasoning across calls", "Preserve reasoning without stored responses", "Keeping reasoning items in context"; Wayback snapshot December 3, 2026: https://web.archive.org/web/20261203150138/https://developers.openai.com/api/docs/guides/reasoning)
  - Keep the prefix unchanged: https://developers.openai.com/api/docs/guides/keep-prefix-unchanged (sections "What is a prefix change?", "How to update integrations to avoid prefix changes"; Wayback snapshot December 3, 2026: https://web.archive.org/web/20261203190201/https://developers.openai.com/api/docs/guides/keep-prefix-unchanged)
  - API deployment checklist: https://developers.openai.com/api/docs/guides/deployment-checklist (section "Use `reasoning.encrypted_content`"; Wayback snapshot December 3, 2026: https://web.archive.org/web/20261203190045/https://developers.openai.com/api/docs/guides/deployment-checklist)

#### 6.8.4 DeepSeek API (`thinking` mode) and DeepSeek-R1 paper: `reasoning_content` ignored in plain chat, required with `tools`

- System and date: DeepSeek `/chat/completions` API in thinking mode (`deepseek-flash`, `deepseek-v4-pro`; docs read December 5, 2026) and DeepSeek-R1 technical report (arXiv:2501.12948v1, January 22, 2025; revised January 4, 2026).
- Verification status: VERIFIED (primary official API documentation and arXiv paper).
- What is retained (literal record): In thinking mode, the API returns plaintext chain-of-thought in `reasoning_content` at the same level as `content` inside `response.choices[0].message`: `{"role": "assistant", "content": "...", "reasoning_content": "...", "tool_calls": [...]}`. In the DeepSeek-R1-Zero training template (arXiv:2501.12948v1, Table 1), reasoning is delimited inline with `<think> ... </think> <answer> ... </answer>`.
- Where it sits: DeepSeek's `/chat/completions` endpoint is stateless; the client holds the `messages` list and sends the accumulated history on each request.
- When it is read: Retention into model context depends strictly on whether the request carries the `tools` parameter. When `tools` is present, the client must pass back `reasoning_content` from all previous turns (including turns where the model made no tool call) and across sub-requests within a tool-calling turn; omitting it returns a 400 error, and the API concatenates the passed `reasoning_content` into the model's context.
- What is discarded: When a request does not carry the `tools` parameter, `reasoning_content` from previous turns does not need to be passed back; even if the client includes it in `messages`, the API ignores it and does not concatenate it into the next turn's context.
- What the source does NOT establish: Neither the API documentation nor the DeepSeek-R1 paper evaluates what happens to answer accuracy when a retained `reasoning_content` trace from an earlier tool-enabled turn contains an assumption later contradicted by a user correction or tool update (the paper itself notes that its ~800K supervised training samples are mostly single-turn and leaves multi-turn dialogue expansion to future work).
- Primary sources (all read December 5, 2026):
  - DeepSeek Thinking Mode guide: https://api-docs.deepseek.com/guides/thinking_mode/ (sections "Input and Output Parameters", "Multi-turn Conversation", "Tool Calls"; Wayback snapshot November 24, 2026: https://web.archive.org/web/20261124165123/https://api-docs.deepseek.com/guides/thinking_mode/)
  - DeepSeek Multi-round Conversation guide: https://api-docs.deepseek.com/guides/multi_round_chat/ (stateless `/chat/completions` contract; Wayback snapshot October 23, 2026: https://web.archive.org/web/20261023080816/https://api-docs.deepseek.com/guides/multi_round_chat/)
  - DeepSeek-R1 paper: https://arxiv.org/abs/2501.12948v1 (Table 1 training template and Section 2.3.3 / supervised data multi-turn note; latest revision https://arxiv.org/abs/2501.12948)

#### 6.8.5 Google Gemini API (`generateContent` and Interactions API): `thought_signature`, no TTL, and silent omission on edits

- System and date: Google Gemini 3, 3.5, and 4 thinking models across `generateContent` and the Interactions API (Google Cloud and Google AI Studio docs read December 5, 2026).
- Verification status: VERIFIED (primary official documentation).
- What is retained (literal record): In `generateContent`, responses attach an encrypted, variable-length `thought_signature` field to content `Part` objects (for example inside `functionCall` parts or the final part of a response). In the Interactions API, reasoning is isolated into dedicated `thought` steps in the `steps` array: `{"type": "thought", "signature": "EpoGCpcGAXLI2nx/...", "summary": [{"type": "text", "text": "..."}]}` (where `signature` is always required and `summary` is optional).
- Where it sits: In `generateContent` (stateless) and Interactions API stateless mode, the client stores and replays the returned `Part` objects or `thought` steps in subsequent requests. In Interactions API stateful mode (`store: true`, `previous_interaction_id`), the server stores and passes thought signatures across turns automatically. Thought signatures have no platform-enforced expiration or TTL, so clients can store and replay them across sessions.
- When it is read: On Gemini 3 and later models, `thought_signature` generation is always on (even at `thinking_level: MINIMAL` or `include_thoughts: False`), and omitting or corrupting a required `thought_signature` on a `functionCall` part in the current turn returns a 400 (`INVALID_ARGUMENT`) error. For parallel function calls in one response, only the first `functionCall` part carries the signature; for sequential calls across steps, each carries one. For Gemini 3.5 Flash and later models, thoughts from previous turns are preserved in conversation context by default when sent back unmodified within the same conversation, model, and project.
- What is discarded: Raw internal thought tokens are never exposed (only encrypted `thought_signature` and optional `summary`). When a client modifies earlier turns in `contents`, changes system instructions or tool declarations mid-conversation, or passes signatures across incompatible model families or tiers (for example Gemini Flash-Lite receiving Flash or Pro thoughts) or across Google Cloud projects, the request still succeeds, and the service silently omits the mismatched thoughts from the model's context while preserving visible text and tool calls.
- What the source does NOT establish: The documentation does not report how silent omission of mismatched thoughts affects downstream task accuracy after a mid-conversation instruction or tool update, nor does it provide a response-side flag confirming whether a replayed prior-turn signature was accepted or silently omitted.
- Primary sources (all read December 5, 2026):
  - Google Cloud Thought signatures: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/thinking/thought-signatures (sections "Why are they important?", "Thought preservation", "Thought signatures from other models", "Constraints and limits", "How to use thought signatures"; Wayback snapshot November 22, 2026: https://web.archive.org/web/20261122001123/https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/thinking/thought-signatures)
  - Google AI Studio Thought signatures (Interactions API): https://aistudio.google.com/docs/thought-signatures (Wayback snapshot November 19, 2026: https://web.archive.org/web/20261119002210/https://aistudio.google.com/docs/thought-signatures)
  - Google AI Studio Gemini thinking (Interactions API): https://aistudio.google.com/docs/thinking (sections on `thought` steps, `summary` vs `signature`, and `thinking_level`; Wayback snapshot November 30, 2026: https://web.archive.org/web/20261130105539/https://aistudio.google.com/docs/thinking)

## 7. Open questions

1. Verification cadence. Anthropic leaves dreaming's cadence open (focus on information likely to change; tune by access frequency). Nobody has a principled schedule for re-validating retained text against a changing system of record. Paper 2's re-grounding result (periodic re-grounding made corruption worse) warns that the obvious schedules can backfire; why, and under what conditions, is open.
2. Who checks the checker. Dreaming uses the same kind of model that wrote the notes to correct them, against transcripts. Paper 2's gate uses surface-feature classifiers against a gold engine. Is there a general theory of which ground truths are strong enough to audit which layers?
3. Applicability at scale. CORVUS isolates inapplicability with fixed, supplied memories and finds a bounded null on decisions with real movement in trajectories. Does the null survive lower base accuracy, evolving memory banks, and retrieval in the loop (the settings CORVUS explicitly excludes, and Xiong et al. 2026 study)?
4. Query-time reconstruction, measured validly. Paper 2 could not measure it: resolver output did not fit the actor budget. A resolver designed for the budget from the start, on an ungated-leak benchmark, is still missing.
5. A confirmatory reconstruction study. Mert's preregistered design (independently authored scenarios, leak-free generator, retrained ranker) is the route from an exploratory pipeline comparison to a location verdict. It has not been run.
6. Trained maintainers, second generation. Run 1 halved divergence and failed on accuracy (by one history) and cost (by ~5.9x). Open: whether rollout-aware training (the DAgger-style and corruption-recovery variants Run 1 deliberately excluded) closes the accuracy leg, and whether serving-cost accounting, not model quality, is the real binding constraint on small updaters.
7. Identity across model updates. Mnemos signs memories with the writing model's ID and lets a different model wake up reading them. When the reader model changes, which retained items change meaning? Anthropic's CL-Bench model ladder (same directory, very different use of it by different models) suggests the reader is half the memory system. No benchmark isolates reader-change as the update.
8. Provenance as a first-class field. Zep keeps validity intervals; Mnemos keeps authorship; Paper 2's engine keeps an evidence closure for every decision field. Should every retained item be required to carry its provenance and validity conditions, and what does that cost at the injected-context layer where tokens are scarcest?
9. When to forget on purpose. Between Mnemos's gradual fading and Tan et al.'s total wipe sits an unmapped middle: scoped, scheduled invalidation of retained text when its source system changes. Who declares the invalidation — the system that changed, the memory's owner, or the agent?

---

## 8. Proposed website outline (derived from this research)

Working title direction (for the author's call, not decided here): something in the family of "What Memory Keeps" / "After the Update" / "Retained". The site is a research explainer built around one question, not a manifesto and not a paper list.

1. The question. One screen. After a system updates, what text does the agent still hold, and what is it worth? State Anthropic's definition (memory is retained readable context; not weights, not in-conversation learning, not compaction) as the ground rule the whole page uses.
2. What survives. The five forms of retention (transcripts, notes, representations, injected context, state snapshots), each with a concrete artefact: a MEMORY.md index capped at 200 lines / 25 KB; a Mnemos SQLite file that survives uninstall; a wiki page; a maintained state snapshot.
3. The four fates. The status taxonomy (still valid / stale but plausible / inapplicable / must reconstruct) presented as a table, with one vivid case per cell: the Mt. Moon note (stale), a scoped override beaten by a newer global message (inapplicable by scope), the CORVUS replacement-vs-refund precedent (inapplicable by case), a revoked fact that must be recomputed from the history (must reconstruct).
4. Changed systems (Paper 2). Revision, scope, revocation, revert, authority, duplicates — why newest does not win; read-time vs. write-time vs. query-time reconstruction; the 0.81 vs. 0.44 exploratory comparison with its confound label attached; query time's budget failure; updater errors that almost never heal.
5. The gate. How do you know a memory result is real? Paper 2's validity audit (leak AUCs, the gate its own generators failed, benchmark not frozen) beside Anthropic's dreaming-as-verification (notes checked against transcripts). One principle: verify against a ground truth that does not share the system's failure mode.
6. Correct but wrong here (CORVUS). Source validity vs. target applicability; the bounded null, reported as a null; trajectories moved (13/100, 6/100) even when decisions did not.
7. Training the maintainer (post-training). The updater as a trainable component; Run 1's gate, all three legs, failed overall; divergence halved, accuracy missed by one history, cost missed by ~5.9x. Presented as a result, not a setback narrative.
8. The field in one view. LongMemEval's knowledge-update slice; Zep's validity windows; Letta/sleep-time compute as dreaming's origin; Mem0 as the mainstream write-time position; forgetting (Tan et al.) as the boundary case where the answer is to retain almost nothing.
9. Open questions. Section 7 of this document, shortened. End with what would change the picture: a valid query-time measurement, a confirmatory reconstruction study, a reader-change benchmark.
9b. Steering retained context (added v3, default decision by Mert's GO). Spaceship as an interaction layer on top of retention: focus monitor, attention lock read as a manual validity and priority signal, scrubbing futures read as exploring reconstructions, plus a toy slider demo labelled as inspired by Future Vector Steering and not Sun's system. Not the site thesis.
10. Sources and status. Every claim on the page labelled: published paper / engineering report / unpublished manuscript / author's own unverified test. Including, explicitly, that Paper 2 is an unpublished revised manuscript with no public preprint, and that the originating post was verified via search index only (X direct read blocked, indexed text truncated) and is about Spaceship, not memory: the page models the provenance discipline it advocates.

Design constraints carried from Mert's existing research site: Arial or plain sans-serif, no em dashes in site copy, affiliation omitted, no hype language, numbers always with their conditions.

---

## 9. Source index

Primary:
- Anthropic (Lance Martin), "The components of agent memory," November 6, 2026. Read in full for this document. https://www.anthropic.com/research/components-of-agent-memory
- Riley-Coyote, Mnemos README (mnemos-mcp). https://github.com/Riley-Coyote/mnemos-mcp
- Sun, Chuanqi, Spaceship README and citation file, GitHub, 2026. Read in full November 25, 2026. https://github.com/chuanqisun/spaceship ; demo https://chuanqisun.github.io/spaceship/
- Turna, "Where Should an Agent Reconstruct Operational State?" revised manuscript, abstract, problem formulation, validity audit, exploratory results, and REFRAME-PROPOSAL.md. Local: ~/workspace/technical-bear/paper2-revision/
- Turna, "Successful but Inapplicable Memories in Tool-Using Support Agents" (CORVUS), research note, Protocol v0.6.2. Local: ~/workspace/arxiv-submit/corvus-paper.pdf
- Post-training scoping note (2026-11-11), Run 1 decisions (004-DECISIONS-RUN-1.md), and sync LOG.md gate verdict. Local: ~/workspace/technical-bear/post-training/
- Tan et al., "Scaling Discovery Requires Forgetting," arXiv:2610.20563, October 14, 2026. https://arxiv.org/abs/2610.20563
- Wu et al., LongMemEval, ICLR 2025, arXiv:2410.10813. https://arxiv.org/abs/2410.10813 ; authors' code and schema, commit-pinned, https://github.com/xiaowu0162/LongMemEval/tree/9e0b455f4ef0e2ab8f2e582289761153549043fc ; pinned dataset file counted directly November 25, 2026, https://huggingface.co/datasets/xiaowu0162/longmemeval-cleaned/blob/98d7416c24c778c2fee6e6f3006e7a073259d48f/longmemeval_oracle.json
- Jiang, Li, and Li, Jev-Mem, arXiv:2609.23986. https://arxiv.org/abs/2609.23986 (pinned in Section 6.6; experiment scope in EXPERIMENT-jev-vs-helper.md)

Secondary (used only where flagged in the text):
- AGI Hunt index of Riley Ralmuto's X posts, November 12–21, 2026. https://agihunt.info/en/e/1a1f6538856bf2b7f5edaf38fd8 and linked entries.
- Agent Memory Atlas, Mnemos entry (independent code-level audit). https://neoneye.github.io/agent-memory-atlas/systems/mnemos-mcp/
- Independent summaries of the Anthropic post used to cross-check the CL-Bench figure values (the post presents them graphically): dev.to explainers, November 2026; genaibrief.com research explainer; eneralabs.com blog.

Verified via search index only (not a direct read):
- The X post at https://x.com/rileyralmuto/status/2122579675738231170 (Riley Coyote, November 17, 2026) and its follow-up linking the Spaceship GitHub repository (status 2122599360148230335). See Section 2.2. X itself returned 403 in the browser investigation; the indexed text is truncated, its tail is not claimed, and no claim in this document depends on the truncated tail.
