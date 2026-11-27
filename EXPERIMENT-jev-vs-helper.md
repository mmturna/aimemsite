# Experiment scope: Jev vs the post-trained helper model

Status: scope only, drafted Nov 25, 2026 for Mert to approve. No training, no API calls, and no spend are authorized by this document. Under the Run 1 decisions (section 10 of 004-DECISIONS-RUN-1.md), any further experiment is proposed separately and stops for approval; this file is that proposal.

Idea (Mert, Nov 25, 2026): try Jev against our post-trained helper model, and against the two combined.

## Phase 1 prep status (Nov 25, 2026)

Gate: the draft four-leg gate in section 3 was APPROVED by Mert on Nov 25, 2026. Phase 2 is gate-approved pending only the TypeSafe key and access route.

Access route, updated Nov 25, 2026: TypeSafe offers no startup, research, or trial credits (their help center, checked Nov 25, 2026), and no YC deal was found. Signups are open at console.typesafe.ai; credit must be purchased ($0.042 per million input tokens). Nothing has been bought. Blocker 2 in section 5 is now only the account, the purchase, and Mert placing the key.

Prep completed Nov 25, 2026 (no Jev key, no paid calls, no GPU runs), in `~/workspace/technical-bear/post-training/jev-vs-helper/`:

- Frozen set located and confirmed: 90 histories (18,000 events, 200 per history, 9 held-out families) in the updater-drift eval staging, local copies sha256-verified against the frozen manifest. Leakage: the DER-84 audit excludes 31 of 6,000 gold bank rows (22 extended, 9 validation, 0 frozen); none of the 31 is in the frozen 90.
- Decision labels built: `labels/frozen90-decision-labels-v1.jsonl`, 18,000 rows derived from the gold patches and gold state diffs (land 17,100; noop 900; supersede 6,834; revoke 910, of which 513 top-level; scope-limit 4,174; active-state changes 870). Gold reconstruction (cumulative diffs applied to record_state) reproduces the gold final state for all 90 histories. 1,279 events carry review flags in 6 classes (conditional overrides 630, scoped revokes 397, unauthorized proposals with changing patches 180, non-applicable scope 60, REVERT ops 10, target updates 2); flagged, not silently decided. One distinction the labels make explicit: only 870 events change the queried entity's active state; the other landings record scoped history.
- Phase 1 runner ready: `phase1_runner.py` scores saved decisions against the labels offline (per-decision accuracy, precision and recall, field and op-type scoring, calibration, cost and latency), and accepts the rollout format the eval boxes already write. Smoke-verified: gold patches as predictions score 1.0; an always-KEEP baseline scores land accuracy 0.05. No frozen-90 helper or frontier per-event outputs exist in this workspace in usable form; they live on the eval boxes and plug into the runner when pulled.
- State-size preflight done: blocker 3 in section 5 does not arise. At all 18,000 events, the compact state a gate would receive is at most about 518 tokens (median 296), and even the full gold state with all field histories is at most about 9,639 tokens, against Jev's roughly 32,000 token state budget. Zero events over budget; no field-sliced gate design is needed on the frozen 90.

Ready the moment a Jev key exists: a Jev client emitting per-event decision rows, scored by the runner against the labels above. Full prep detail: `~/workspace/technical-bear/post-training/jev-vs-helper/README.md`.

## 1. The two systems, from primary sources

### Jev and Jev-Mem

Jev-Mem (Jiang, Li, and Li, University of Texas at Dallas, arXiv:2609.23986, submitted Sep 21, 2026) separates memory control from reasoning. A System One control plane makes the frequent, bounded decisions of memory management; a System Two LLM is invoked only for complex reasoning and answer synthesis. On the write path the controller performs memory typing, redundancy filtering, and semantic, temporal, causal, and entity relation construction. On the read path it performs query routing, retrieval budget allocation, graph traversal, candidate scoring, evidence assessment, and adaptive stopping. Reported on LoCoMo with GPT-4o-mini as the answer model: overall LLM-as-a-Judge score 0.777 against 0.700 for the strongest baseline, memory build time 158 seconds against 1,044 for the fastest competing system, average query latency 0.93 seconds against 1.47. These are the paper's own reported measurements, not independently reproduced here.
Sources: https://arxiv.org/abs/2609.23986 and https://arxiv.org/html/2609.23986v1

The controller is Jev, from TypeSafe AI. Jev answers typed questions against a supplied state and returns probabilities. It does not generate text. The three question types, as documented in the Jev-Mem implementation appendix and in Aera's study: Noul (a yes or no question, returns the probability of yes), Choice (pick one of up to 255 labelled options, returns a probability per option), and Score (place the state on an ordered scale of 2 to 10 levels). Questions in one request are answered in parallel and cannot see each other. Jev-Mem's own decision templates include exactly the judgements this experiment cares about: its periodic consolidation step runs four Nouls assessing redundancy, contradiction, obsolescence, and link usefulness, then a Choice selecting a representation (keep separate, merge, promote, uncertain), with fixed thresholds in the shipped profile (a relation edge at a score of at least 0.60; evidence based stopping requires evidence_sufficient at least 0.95 with missing_evidence and contradiction below 0.15).
Sources: https://arxiv.org/html/2609.23986v1 (sections 3.2, 3.3, and appendix B) and https://github.com/libingzheren/Jev-Mem

One limit matters for everything below. In Jev-Mem, consolidation decisions enrich the graph structure; they do not remove or rewrite the original evidence, and a textual merge or promotion is escalated to System Two. Jev has never, in the published work, decided whether a maintained state entry is still true after the world changed it, and it has never written the replacement. Both of those are this project's problem, not Jev-Mem's tested problem.

### The helper

The helper is the post-training project's trained updater: Qwen/Qwen2.5-7B-Instruct with a QLoRA adapter (rank 16, alpha 32, 2 epochs, learning rate 2e-4, 6,000 gold examples, family-disjoint split), trained to emit a deterministic patch ({"ops": [...]}) that updates a maintained state after each event in a history. Its job is the write itself: read the current maintained state plus the new event, decide what changed, and produce the new state content, including values.
Sources: ~/workspace/technical-bear/post-training/sync/cycles/004-DECISIONS-RUN-1.md and ~/workspace/technical-bear/post-training/sync/LOG.md

Run 1 result on the frozen 90 held-out histories (final, all conditions on the identical frozen set): trained helper exact 66, action 67, divergence 45; frontier updater (frontier-v2) exact 68, action 72, divergence 68, updater cost $95.61 total; untrained base exact 20, action 20, divergence 90. The predeclared gate failed. Leg 1 (action accuracy at least frontier minus 0.05): trained 0.744 against a 0.75 bar, fail by one history. Leg 2 (divergence at most half the untrained rate): 45 against 90, pass exactly. Leg 3 (updater cost per history at most 10% of frontier): trained $0.6248 per history against a $0.1062 bar, fail by about 5.9x on the declared serial serving accounting.
Sources: ~/workspace/technical-bear/post-training/sync/LOG.md (Nov 25, 2026 entries) and ~/workspace/ai-memory-site-v2/RESEARCH.md section on Run 1.

### An independent data point on Jev as a selector

Aera (a company building an agent product; treat this as a vendor-adjacent study, not a neutral replication) replaced an LLM recall selector with Jev over 400 real chats and runs labelled by a hindsight judge. On unattended work over an identical candidate pool, Jev matched the LLM selector's coverage (46% of judged needs) with higher precision (85% against 79%) at 147 ms median against 463 ms, and $0.00017 per case against $0.00028. At chat start with a wider pool it reached 46% coverage at 72% precision. Its own summary of the result: Jev did not find more than the LLM when the LLM had no deadline; the gains were precision, speed, and predictability. Two design lessons transfer directly: per-candidate Noul questions beat a single Choice for ranking a pool (a Choice answers "which one", recall asks "which ones"), and the state is billed once per request even with many questions, which keeps multi-question gates cheap.
Source: https://getaera.app/news/agent-memory-doesnt-need-a-generator-typesafes-jev-vs-llm-on-400-real-tasks

## 2. The comparison, precisely

The two systems overlap on decisions, not on the work itself. The helper's step decomposes into (a) deciding what an event does to the state and (b) writing the resulting patch. Jev can only do (a), and only where (a) is a bounded question. Jev cannot do (b) at all.

Decisions both systems can make, scored against the same gold labels:

| Decision | Helper | Jev | Gold label source |
| --- | --- | --- | --- |
| Event changes the state at all (land vs no-op) | Implicit in emitting a nonempty vs empty patch | One Noul per event | Gold patch empty vs nonempty |
| Which fields change | Implicit in the patch ops | One Noul per candidate field, all in one request (the Aera pattern) | Fields touched by the gold patch |
| Operation type per changed field (set, supersede, revoke, scope-limit, add) | Implicit in the ops chosen | One Choice per changed field over the Paper 2 operation list | Gold patch op types |
| New event supersedes or revokes a retained entry | Implicit: helper must overwrite or remove the old value, and Run 1 forensics show its errors here almost never heal | Noul pair in Jev-Mem's own style: contradiction and obsolescence, per candidate entry | Gold post-state vs pre-state for that entry |
| Retained entry still valid after this event (the gate question) | Not a separate step; validity is whatever the patch leaves behind | One Noul per retained entry at risk: still valid given the event and the current system description | Gold post-state: entry unchanged and still correct |

Decisions only one side can make:

| Decision | Who | Why |
| --- | --- | --- |
| Write the updated state: new values, merged text, the patch itself | Helper (or frontier) only | Jev returns probabilities and labels, never text. It cannot copy a new value out of an event into a patch, and Paper 2 events do not state values in a form deterministic code can reliably extract. |
| Route, score, and stop over a candidate pool at classifier latency | Jev only | Vendor-reported latency 70 to 500 ms per request, Aera measured 147 ms median; the helper generates tokens per event on a GPU session, which is the cost profile that failed gate leg 3. |
| Escalate on low confidence | Jev, structurally | Calibrated probabilities give a threshold rule (act, or hand to a writer). The helper emits one patch with no usable confidence signal. |

The honest framing follows from the table. "Jev vs helper" as a writer contest does not exist: Jev alone cannot run the updater step, so there is no Jev-alone rollout arm. The real contest is over the decision layer, plus one system question: does putting Jev in front of the helper as a gate and router produce a better updater than the helper alone, at a cost the gate in Run 1 said matters? Three designs:

- Helper alone: the Run 1 trained adapter, unchanged. Results already exist.
- Frontier alone: frontier-v2, unchanged. Results already exist.
- Hybrid (the new arm): for each event, Jev answers the bounded questions first (land or no-op; per-field change; supersede and validity Nouls over the retained entries the event touches). Three outcomes per event: (1) Jev is confident the event is a no-op or a clean landing, the helper writes the patch as usual; (2) Jev flags a supersede or validity conflict, the helper writes, and the flagged entries are re-checked against the event before the patch is applied (the gate step); (3) Jev confidence is low or the conflict is unresolved, the event escalates to the frontier updater for that step only. Thresholds are fixed before the run, in Jev-Mem's style (for example: act at 0.85 or above, escalate below 0.60, tune nothing after seeing results).

## 3. Test design

### Phase 1: decision benchmark (no rollouts, no GPU)

Run Jev and the helper over the same frozen evaluation events with gold pre-states, using the existing gold-input single-step diagnostic harness from Run 1 as the helper side. Extract each side's decisions into the five rows of the first table above and score against labels derived from the gold patches.

- Metrics: per-decision accuracy; for land vs no-op and supersede, precision and recall separately (a gate that misses supersedes is worse than one that over-flags, because missed supersedes are the errors that persist); Jev calibration (mean probability on correct vs incorrect calls); cost and latency per event for each side.
- This phase is cheap, fully labelled, and decides whether Phase 2 is worth running. It also produces the one comparison the rollout cannot: Jev's decisions against the helper's decisions on identical inputs.

### Phase 2: rollout on the frozen 90

Same frozen 90 histories, same Paper 2 pipeline, prompt, patch schema, deterministic engine, and scorer as Run 1. Each arm consumes its own maintained state throughout; no resets to gold. Arms: helper alone (existing numbers, rerun only if the harness changes), frontier alone (existing numbers), hybrid (new). Optional fourth arm if budget allows: hybrid gating the untrained base, which separates the gate's contribution from the trained writer's quality.

- Metrics, identical to the project's existing set: exact accuracy, action-only accuracy, state-divergence rate (plus the existing secondary divergence reporting), updater cost per history under the project's accounting (allocated billed cost including startup, idle time, failed attempts, and retries; Jev API charges count as updater cost on the hybrid arm), and latency per event and per history (new reporting, not a gate leg).
- Extended set: the 270-history extended set exists and frontier-extended and untrained-extended are final on it (exact 206 and 60). Run the hybrid there only after the frozen 90, and only once a complete trained-extended result exists to compare against; the extended set is a secondary read, never a substitute for the frozen gate.

### Draft pass/fail rule, for Mert to approve before anything runs

The hybrid passes if all four legs hold on the frozen 90:

1. Action accuracy at least frontier minus 0.05 (the Run 1 leg 1 bar: at least 0.75 against frontier-v2's 0.80).
2. Divergence rate at most half the untrained base's (the Run 1 leg 2 bar: at most 45 of 90).
3. Total updater cost per history, Jev calls included, at most 10% of frontier cost per history (the Run 1 leg 3 bar: at most $0.1062 against frontier-v2's $1.0623). Note what this implies: frontier escalation is the only expensive component, so the escalation rate has to stay low, on the order of one event in twelve or fewer, for this leg to pass. If the approved design expects a higher escalation rate, this leg should be renegotiated before the run, not after.
4. New, Jev-specific: the hybrid must beat the helper alone on at least one of action accuracy or divergence, and lose on neither by more than one history. A gate that only adds cost and latency is a failed result even if legs 1 to 3 pass.

Phase 1 gate to Phase 2: proceed only if Jev's supersede and validity decisions reach at least the helper's extracted decision accuracy on those two rows. Below that, the hybrid has no mechanism to help, and the experiment stops at Phase 1 with a decision-level result.

### What each outcome would mean

- Jev wins (as a decision layer): Phase 1 Jev matches or beats the helper's extracted decisions on landing and supersede labels at a small fraction of the cost and latency, and the hybrid's divergence falls below the helper's 45. Reading: the bounded decisions were never the hard part for a generator to get wrong expensively; a classifier owns them.
- Helper wins: Jev's supersede or validity accuracy lands materially below the helper's (say 5 points or more), or the hybrid beats helper alone on nothing. Reading: these decisions need the semantics of the write itself, not a judgement over it, and Run 1's failure stays a writer problem (leg 1) and a serving problem (leg 3), not a control problem.
- Hybrid wins: the hybrid passes legs 1 and 3, the two legs the helper failed, with divergence no worse than the helper's. Reading: the helper's errors concentrate where a cheap gate can catch or reroute them, and the System One / System Two split transfers from retrieval control to state maintenance. This is the only outcome that changes the architecture, and it is also the outcome that speaks directly to the website's thesis: validity after an update is a separate decision from retention, and it can be bought separately and cheaply.

## 4. Access and cost check

How Jev is actually called, in order of preference:

1. TypeSafe hosted API (the real Jev). The Jev-Mem repo's live mode reads TYPESAFE_API_KEY from a local .env, posts to TypeSafe's API with model jev-latest, and needs a separate OpenAI-compatible key only for the answer model, which this experiment does not use (our writer is the helper or the frontier under the existing harness). Access: create an account in the TypeSafe console and generate a key. Secondary reporting says signups opened to everyone on Sep 27, 2026 and that new signups no longer receive free credits; neither point was re-read on typesafe.ai in this pass, so treat both as NOT VERIFIED from the primary source. Pricing: $0.042 per million input tokens, output free, corroborated by Aera's study quoting TypeSafe's published examples and by secondary pricing pages; NOT VERIFIED by reading TypeSafe's own pricing page in this pass. Aera also reports TypeSafe's privacy policy as stating API input is not used to train models, with no retention period named. Our evaluation histories are synthetic, so data sensitivity is low either way.
   Sources: https://github.com/libingzheren/Jev-Mem (Quick start, Use live models), https://getaera.app/news/agent-memory-doesnt-need-a-generator-typesafes-jev-vs-llm-on-400-real-tasks (section 2), pricing secondary: https://scratchdb.com/tools/jev/
2. The Jev-Mem repo itself (public, MIT licence). What is in the repo: the full pipeline, the decision question templates, the shipped profiles and thresholds, mock mode, and benchmark runners. What is not in the repo: the Jev classifier. The repo is a client of the hosted API, plus two substitutes: --jev-mock (deterministic mock decisions; runs the pipeline offline with no keys, measures nothing about decision quality) and Laya, a local open model backend (Hugging Face; PyTorch or MLX extras; no TypeSafe key; weights download on first use). Laya is a different classifier from Jev and was not benchmarked in the paper, per the repo README. A Laya run is a valid test of the architecture pattern, but its results must never be reported as Jev results.
   Source: https://github.com/libingzheren/Jev-Mem
3. Gateways: secondary sources list Jev through OpenRouter, Vercel AI Gateway, and Cloudflare Workers AI at the same listed price, which would reuse an existing account instead of a new TypeSafe signup. NOT VERIFIED in this pass; check only if the direct route is blocked.
   Source: https://madewithjev.com/jev-access

Cost estimate (assumptions stated; totals NOT VERIFIED until a preflight counts the real inputs):

- Jev calls, Phase 1 and the hybrid arm of Phase 2: one batched request per event covers all questions for that event, with the state billed once per request. Frozen histories run to roughly 200 events at the longest (Run 1 failure onsets span steps 1 to 197); assuming 50 to 200 events per history across 90 histories gives about 4,500 to 18,000 requests. Assuming a serialized state plus event of 2,000 to 8,000 input tokens per request gives about 9M to 144M input tokens, or about $0.40 to $6.00 at the listed price. Even a 10x error in these assumptions keeps Jev spend under about $60.
- GPU and frontier spend, Phase 2 hybrid: one A6000 class session for the helper side (Lambda list price in project records: $1.09 per hour; Run 1's measured A100 session cost was $56.23 as a scale reference) plus frontier escalation calls on flagged events only. A planning estimate of under $100 all-in is reasonable and NOT VERIFIED until preflight timing exists. For scale: cumulative post-training project spend stood at roughly $1,270 to $1,280 in the Nov 25 sync log, against the $5,000 cap Mert set for that project. The cap is a ceiling, not an authorization; this experiment still needs Mert's approval as a separate proposal under the Run 1 decisions.
- One hard constraint to measure in preflight: Jev's request budget. Aera reports about 32,000 tokens shared by the state and the questions; secondary sources put TypeSafe's own limit at 64k per request with 32k for state plus the longest question. Maintained states in this project can be long. If a material share of event states exceed the limit, the gate has to run over field-sliced views of the state instead of the whole state, which changes what is being tested and needs Mert's sign-off (see blockers).

## 5. Blockers and decisions for Mert (4)

1. Approve this scope and the draft four-leg gate in section 3, as a new experiment under the post-training project's $5,000 cap (Run 1 decisions require separate approval for any further experiment).
2. TypeSafe route: create the TypeSafe account yourself and place TYPESAFE_API_KEY in the Secure Vault (paid, no free credits per secondary reporting), or approve the Laya local backend instead, accepting that Laya results are not Jev results.
3. State size preflight: if many maintained states exceed Jev's state limit, approve or reject the field-sliced gate design before Phase 1 runs.
4. Extended set timing: run Jev arms on the frozen 90 only, or also queue the 270-history extended set once a complete trained-extended result exists.

## 6. Where this plugs into the website

This is a pin, not a new load-bearing wall. The site's main argument stays what it is: after an update, retention is automatic and validity is not. Jev vs the helper belongs in a separate "Memory systems" pin, alongside the existing field entries (Jev-Mem already appears in the field view in RESEARCH.md), as the one entry that is ours to test rather than only to cite: a short section stating the question (can a typed classifier own the validity and landing decisions in front of a trained writer?), the design in section 2, and the status (scoped, awaiting approval, nothing run). No numbers from this file go on the page until Phase 1 produces some, and per this repo's AGENTS.md, any factual claim from this file is added to RESEARCH.md before it appears in site copy.

## Decision (Nov 25, 2026): scoped revokes

Decided by Lieutenant at Mert's direction ("figure it out"), from the project's own semantics, not preference:

- The gold data separates the classes itself: 910 REVOKE ops, of which 513 revoke the top-level entry and 397 revoke only within a scope. Paper 2's landing rule is value plus scope; a scoped revoke is a real revocation inside its scope and a non-event for the active top-level entry.
- Only 870 of 18,000 events change the queried entity's active state signature. Collapsing scoped and top-level revokes into one label would train the gate to either over-revoke (corrupting active state, the exact failure the updater project measures) or under-revoke (missing scoped queries).
- Therefore Jev is asked three questions, not one: (1) revoke_any, yes/no; (2) revoke_scope, choice of none, scoped only, or top level; (3) revoke_active, yes/no, whether the active state signature changes.
- Gate behavior: scoped-only revokes are recorded in scoped history and the active entry is kept. Top-level revokes close the active entry. If revoke_scope says top level but revoke_active confidence is low, or the three answers disagree, the event escalates to the helper or frontier before anything is applied.
- Scoring: the runner scores revoke_any and revoke_active separately. revoke_active precision and recall are the load-bearing numbers; a single collapsed revoke score is not reported.
- Runner extension required: optional decision fields revoke_scope and revoke_active, scored separately. Tracked in the prep README.
