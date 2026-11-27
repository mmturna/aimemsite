# AI memory site v2: notes

Draft only. Not published, not shared, nothing sent externally. This version starts from scratch and replaces the discarded v1 ("Remember Before You Reason"). runbeforeyouwalk was treated as an idea only, not a template.

## Pinned: memory systems, Jev vs the post-trained helper (Nov 25, 2026)

Pinned separately from the main retention argument, per Mert's direction ("put a pin in Jev and memory systems with it", then "maybe we try Jev vs our post trained helper model"). Scope written and committed as EXPERIMENT-jev-vs-helper.md in this repo. Summary: Jev (the TypeSafe typed classifier behind Jev-Mem, arXiv:2609.23986) cannot write state, so there is no Jev-alone updater arm; the scoped experiment is a decision-level benchmark on the frozen 90 (Phase 1, labels derived from gold patches) plus one new rollout arm, a hybrid with Jev gating and routing in front of the Run 1 trained helper, escalating low-confidence or conflicted events to the frontier (Phase 2), judged by a draft four-leg gate that mirrors the Run 1 gate and adds a must-beat-the-helper leg. Status: scoped only, nothing run, no spend. Waiting on Mert for the four blockers listed in the experiment file (approve scope and gate, TypeSafe key route or Laya substitute, field-sliced gate if states exceed Jev's limit, extended set timing). Website treatment when it lands: a short "Memory systems" pin section, status-labelled, no numbers until Phase 1 produces some, and claims move into RESEARCH.md before site copy per AGENTS.md.

## v4 changes (Nov 25, 2026, branch design/research-v4, NOT merged to main)

Mert approved both tracks; this is the website track. The external Codex passes (design preview and LongMemEval research draft) were produced in a separate sandbox and their files were never available here, so both passes were rebuilt in this repo from the current site and from primary sources, per AGENTS.md.

Research pass:
- LongMemEval Section 6.1 in RESEARCH.md rewritten and verified first-hand on November 25, 2026. Knowledge-update slice: 78 items by question_type, of which 72 are answerable and 6 are abstention variants (question_id ending in _abs), counted directly from the pinned dataset file (commit-pinned HF link in RESEARCH.md), with the 6 ids listed there. The external draft reported the same split; it is not cited as a source.
- Accuracy vs retrieval divergence explained from the authors' own design: evaluate_qa.py judges written hypotheses; retrieval is scored separately against answer_session_ids and has_answer turn labels, and retrieval scoring always skips the 30 abstention items. Complete retrieval therefore does not by itself show an update was handled.
- Limit stated in RESEARCH.md and on the site: LongMemEval updates are user fact changes inside a chat history, not system changes. Validity after a system change is NOT VERIFIED by LongMemEval.
- Correction carried with it: the paper's abstract (v2) reports a 30 percent accuracy drop; an earlier line in RESEARCH.md and on the site said 30 to 60 percent. Both now say 30 percent, citing the abstract.
- Jev-Mem pin added to RESEARCH.md as Section 6.6, status-labelled (pinned, scoped, not run, no results), cross-referencing EXPERIMENT-jev-vs-helper.md instead of duplicating it.
- Site copy updated to match: Section 8.1 rewritten (72 plus 6 split, divergence, NOT VERIFIED limit, commit-pinned code link and pinned dataset link), and demo scenario 2's real-case text corrected the same way. NOTES.md's older demo section below still says "78 of 500" in its historical v2/v3 log; that log is left as written, this section is the current state.

Design pass:
- Clearer hero: a bordered hero panel directly under the title with a one-line lede and three columns (The question, The finding, Start here, with links to the demo, the matrix, and sources).
- Retention by validity matrix promoted: a short "At a glance" matrix panel (5 forms by 4 fates) now sits before the demo, and Section 3 carries the anchor id "taxonomy"; the sources section carries id "sources" for the hero links.
- Show the code: the demo now has a disclosure, "Show the JavaScript this demo runs", whose code block is printed at page load from the live function objects (renderNotes, renderSystem, fillCard, resetScenario), so the displayed code cannot drift from the code that ran. The disclosure also states that strategy outcomes are data in the SCENARIOS array and that no model or network call runs.
- Arial throughout, as before. Zero em dashes and zero en dashes in index.html, and none in the lines added to RESEARCH.md or NOTES.md on this branch.

Checks on this branch:
- JS syntax: node --check passes on the extracted script.
- DOM smoke test (node shim): ALL PASS. All 3 changed-system scenarios end to end (ask locked before update, unlocked after, 3 cards and real-case panel render, reset relocks), steering checks (default checked fact, low grounding drop plus gate warning, gate preset applies its weights), and the new demoCode checks (renderNotes and fillCard source text present).
- HTML tag balance clean (div, main, table, details, pre, svg).
- No headless browser is installed in this VM, so no rendered mobile screenshot check was run. Mobile safety is by construction: hero grid collapses to one column under 760px, the glance matrix sits in an overflow-x container with a 620px minimum table width, figures remain in overflow containers, and h1 shrinks to 28px on small screens. A rendered check at phone width is still outstanding and is marked NOT VERIFIED here.

Remaining after v4:
- Merge decision: this branch is Mert's / Lieutenant's to merge, per AGENTS.md. Nothing published.
- Demo scenario 4 (abstention) still not built.
- The rendered mobile check above.
- Title, v3 defaults, Runs 2 and 3, and where the page lives: unchanged from the v3 list below.

## v3 changes (Nov 25, defaults taken under Mert's GO, all overridable)

Defaults applied, flagged on the page where they appear:
1. Spaceship folded in only as a steering / interaction layer (new Section 8.6), on top of the retention core. Thesis unchanged: after an update, retention is automatic and validity is not.
2. Audience: research peers first, readable to builders second. Stated on the page under the thesis.
3. Post-training numbers stay, honestly labelled as before.
4. Paper 2 presented in the reframed voice on the site: benchmark / validity gate / forensics headlined, title question treated as the motivating question. The manuscript itself is unchanged and the page says the reframe is a proposal not applied to it.

Correction applied first: the Riley Ralmuto post (Nov 17, 2026) is NOT about memory. Verified via search indexes (a direct read on X was blocked, 403 for the whole domain in that browser; indexed text is truncated and its tail is claimed nowhere). It praises a realtime LLM vector steering tool; the original project is Spaceship by Chuanqi Sun, MIT Media Lab (github.com/chuanqisun/spaceship, demo chuanqisun.github.io/spaceship). RESEARCH.md Section 2 was rewritten (2.2 corrected status, new 2.3 on Spaceship from its README read in full, Mnemos moved to 2.4, relevance to 2.5), and the site's Section 10 sources note now states the correction openly, including that the earlier draft's "not verified / points to Mnemos" account was wrong on both counts.

Also in v3:
- Figure 1, layer stack diagram (Section 2): five retention forms as a stack, leverage and risk if stale increasing upward, inline SVG.
- Figure 2, taxonomy graphic (Section 3): the 5 by 4 matrix as a colour grid with short labels, inline SVG, full sourced table kept below it.
- Steering toy (Section 8.6): three sliders (factual grounding, procedure, tone) recompose a fixed-sentence retained context output in realtime, with weight bars, a low grounding warning, and three preset buttons as a scrubbing miniature. Labelled on the page as a toy inspired by Future Vector Steering, not Sun's system, no model runs.
- Open question 10 added: steering versus validity.
- Site is now about 88 KB, 27 external source links. Checks: 0 em dashes, 0 en dashes, JS syntax valid, tag balance clean, DOM smoke test passed for all three original scenarios plus the steering toy (default output, low grounding drop and warning, both presets tested).

## Quality bar applied (Nov 25, second pass)

The site and these notes were raised to the standard of two references Mert supplied:
- ~/workspace/user/files/The_K_List.pdf: primary sources linked for every claim, full historical arc, threads throughout, key unlocks named explicitly, anchoring quotes, a SOTA workflow section with actual code, approaches compared, explicit open questions and next things to write.
- ~/workspace/user/files/Robotics_and_Embodied_Intelligence.pdf (Kamali / Poole, Oct 2026): opening quote, clear thesis in the intro, and per subsystem a rigorous "How it was before / How it is today" treatment, dense inline citations, figures and code, honest tradeoffs, no filler.

How that maps onto this site:
- Anchoring definition up top as a blockquote (Anthropic's definition, paraphrased, credited, status-labelled).
- Thesis in one line ("after an update, retention is automatic and validity is not") plus a Threads box listing the 5 threads that run through the page, each with its section pointer.
- Before / today arc for each of the 5 forms of retention (transcripts, notes, representations, injected context, state snapshots), each ending in a named key unlock where the evidence supports one.
- Every factual claim carries an inline primary source link and, for research claims, a status label (Engineering report / Published paper / Vendor paper / Preprint / Unpublished manuscript / Research note / Project result / Author's own tests).
- A SOTA workflow section with actual code: the check-before-act validity gate in Python pseudocode, with the two design properties (separate truth and scope checks; flags returned with the answer) explained.
- Explicit open questions section: 9 questions, each with what blocks it, ending with what would change the picture.
- Depth over length where they conflicted: the page is about 67 KB of HTML, long by design.

Source base: ~/workspace/ai-memory-site-v2/RESEARCH.md (about 51 KB, companion research doc). The site is a rendering of that document's Sections 1, 3, 4, 5, 6, 7, and 8, with its source index carried into the site's Section 10.

## Working title

Used on the page: "What Memory Keeps After the System Changes"

Alternatives (from RESEARCH.md, undecided): "What Memory Keeps", "After the Update", "Retained".

## What the demo implements

Self-contained vanilla JS in index.html, no external assets, works offline. Verified again after the rewrite with the DOM smoke test: all three scenarios run end to end (load, update, ask, three strategy cards plus the real-case panel render).

Each scenario is now tied to a real case from RESEARCH.md, shown in a "Real case" panel under the results:
1. Tool change (payments API v1 to v2). Real case: Paper 2's query-time budget finding (resolver output averaged 4,363 characters against a 2,000 character actor budget; the toy gate is deliberately small enough to fit).
2. Price and status change. Real cases: Anthropic's Pokemon retention rule (volatile state the environment re-reports should be re-read, not retained) and LongMemEval's knowledge-update slice (78 of 500 questions).
3. Procedure replaced with a scope condition. Real cases: CORVUS's own damaged-item remedy pair, and Paper 2's ScopedOverride semantics.

Design choices: the ask button stays disabled until the update is applied (before it, all strategies agree). The demo still has no abstention outcome in its three scenarios; abstention is covered in prose (Section 4) and in the workflow code (Section 8.5). A fourth scenario where the gate cannot settle the question remains the obvious demo addition.

## What is toy vs what is sourced

Toy (invented, labelled as a toy on the page):
- The three demo scenarios, their notes, prices, dates, policies, and verdicts.
- The check-before-act code in Section 8.5. It is the page's synthesis, stated as such on the page, not code from any cited paper.

Sourced, with numbers carried exactly as RESEARCH.md verified them:
- Anthropic, "The components of agent memory", Nov 6 2026: definition and exclusions; memory as prediction; CL-Bench table (0.655 to 0.838, 0.644 to 0.833, 0.564 to 0.828, 0.383 to 0.700); steering results including the record-only-failures backfire and Sonnet 4.6 read-rate; Pokemon (413 files / 225 folders / one badge vs nine files plus global.md / four badges; the Mt. Moon correction via transcript check); Stainless wiki (about 350K files, about 420M tokens, 13% to 48% wiki-only, 54% to 61% wiki plus search vs 53% search alone, about 20K fewer tokens per question, merger 87% vs 73%, contract table 41 of 57 facts at 72% fixed to 100%, the Borges map risk); MEMORY.md cap of 200 lines or 25 KB; dreaming credited to Letta and UC Berkeley. https://www.anthropic.com/research/components-of-agent-memory
- Paper 2 (local manuscript): engine semantics and operation list; scope precedence; exploratory 0.81 vs 0.44 (pooled 119/144 vs 64/144; per-actor ranges); query-time format failure (4,363 vs 2,000 characters, 0/48) and QTR-B 0.46 vs 0.44 (+0.02, interval spanning zero); updater forensics (errors almost never heal; re-grounding made corruption worse); validity gate AUCs (pilot text 0.999, role 0.996, heuristics 66.7%; r4 role 0.440, text 0.952; r5 entity-masked 0.77 to 0.88 vs 0.70 threshold; benchmark not frozen; preregistered confirmatory design); failure staging (15/20 complete-slate vs 6/28 incomplete). Status labels travel with every number: unpublished revised manuscript, no arXiv ID, TMLR is a target only, reframe proposed and NOT applied to the manuscript (v3 site presentation adopts the reframed voice as a flagged default; the manuscript title and text are unchanged).
- CORVUS (local PDF): 100 tasks, two pinned GPT-4.1 models, five conditions, 100/100 and 99/100, zero percentage point paired difference, one loss and one gain (safe non-completions), trajectory differences 13/100 and 6/100, bounded null with the paper's own limits quoted in substance.
- Post-training Run 1 (local records via RESEARCH.md): full results table (66/67/45 trained, 68/72/68 frontier, 20/20/90 untrained, 28/38 full-history), all three gate legs with thresholds (accuracy 0.744 vs 0.75 fail by one history, CI minus 0.156 to plus 0.044; divergence 0.50 vs 0.50 pass exactly; cost $0.6248 vs $0.1062 fail by about 5.9x), failure analysis (onset step 1 to 197; 117 invalid first attempts, none recovered), training config summary. Runs 2 and 3 are mentioned in RESEARCH.md but the site states Run 1 only, with a "later runs are separate decisions" note, because Run 3 had no verdict at last sync.
- Mnemos (GitHub README): own-words memory, one local SQLite file, survives uninstall, fading plus lesson extraction, verdict-gated beliefs, model-ID signing, correction closes for good. Recall figures (65 vs 35, 41 vs 14, 42 vs about 22) labelled on the page as the author's own tests, not independently reproduced, no result file committed. https://github.com/Riley-Coyote/mnemos-mcp and the Agent Memory Atlas audit.
- Field: LongMemEval design and knowledge-update slice (arXiv:2410.10813, vendor scoreboards explicitly not cited); Zep / Graphiti bi-temporal validity windows (arXiv:2501.13956, vendor paper); Mem0 write-time CRUD position (arXiv:2504.19413, vendor paper); Tan et al. forgetting (arXiv:2610.20563, up to 15% over parallel, up to 39% over single, presented as a boundary case with the asymmetry stated).

Corrected in v3 (see the v3 section at the top of this file): the X post at the link Mert supplied (status ID 2122579675738231170, Nov 17, 2026) was verified via search indexes, is about Spaceship rather than memory, and its indexed text is truncated. The site paraphrases it, claims nothing past the truncation, and cites Spaceship from its README as a primary source. Mnemos remains cited separately as the same author's memory project.

## Checks run on this pass

- File size 67,285 bytes. Em dash count: 0. En dash count: 0.
- JS syntax validated; HTML tag balance checked (div, main, table, ul, ol, pre, blockquote all balanced).
- DOM smoke test: ALL PASS across all three scenarios, including the new real-case panel.
- 23 external source links in the page.

## Artifact status

The Space at slug ai-memory-after-updates carried the v2 deep version (build audit passed in that pass). A v3 edit syncing it to the current standalone file (Spaceship section and steering toy, both figures, corrected sources note, reframed Paper 2 presentation) was requested in the v3 pass. The standalone index.html in this folder is the canonical, verified version; the parent agent should present the artifact card from whichever build handoff is latest and note which content version it carries.

## Checks run on the v3 pass

- File size 88,238 bytes. Em dash count: 0. En dash count: 0.
- JS syntax validated with node --check; HTML tag balance clean.
- DOM smoke test (node shim): ALL PASS across all three original scenarios, plus steering toy checks (default output contains the checked fact, grounding below 20 drops it and shows the gate warning, presets A and B apply their weights).
- 27 external source links in the page. Figures are inline SVG inside overflow containers, tables stack or scroll at phone width, steering grid collapses to one column under 760px.

## Remaining open questions for Mert

1. Title: working title or one of the RESEARCH.md alternatives.
2. Demo scenario 4: the abstention case (still not built; abstention remains covered in prose and in the Section 8.5 code).
3. The four v3 defaults, each flagged on the page: Spaceship as steering layer only, research peers first, post-training numbers staying, Paper 2 in the reframed voice on the site. Any of them can be reversed without rebuilding the rest.
4. Runs 2 and 3: whether to add their outcomes once Run 3 has a verdict.
5. Where the page lives (for example mertturna.com under a memory path) and its relation to mertturna.com/research and mertturna.com/corvus.
6. Whether the truncated tail of the Riley post matters: if Mert can open it on X, the Section 10 note can be upgraded from verified via index to a direct read. Nothing on the page depends on the tail.
7. Steering toy fidelity: it assembles fixed sentences. A version that steers a real small model would need an API key and a budget call, and is not built.
