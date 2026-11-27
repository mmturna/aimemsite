# V5 build log: design/v5

Built November 26, 2026, on branch `design/v5`. NOT merged to main. Mert's call pending.

## Direction

- Locked picks (Mert, Nov 26, 2026): Hero B (light editorial register), Eras A (vertical time-scaled timeline).
- Animation variants rejected by Mert. Centerpiece is artifact exhibits: literal memory text and system text with line-level carry-over annotation. No decorative animation; the Hero B state line is rendered static.
- STOP AND CORRECT (Mert, Nov 26, 2026, verbatim): "this is not at all about my research, never mention my work this is a historic artifact very respectable. mine is to be frank hobby level at this point." All of Mert's work removed from the page: no Paper 2, no CORVUS, no post-training, no Jev experiment, no work panel, no byline, author invisible. Original Exhibit 1 (frozen-90 data) cancelled and replaced. Jev-Mem remains only as a field paper (Jiang, Li, Li) in Era 5.

## Base

`design/v5` branches off `design/overhaul` HEAD (15f2939), not off main, because main lacks the approved era spine and content the rebuild preserves. Flagged for Mert.

## Exhibits

1. **Generative Agents memory stream** (Park et al., UIST 2023, arXiv:2304.03442, HTML v2 fetched and verified Nov 26, 2026). Records quoted exactly and tagged Quoted; structure paraphrased. Quoted total for this source on the page: 48 words (inside the 50-word limit; the after-stream repeats two records, and repeats were counted). Verdict: append-only stream, carry-over total, validity an outcome of retrieval.
2. **MEMORY.md format** (Anthropic, Nov 6, 2026: index, first 200 lines or 25 KB loaded at session start). Format real and documented; file contents constructed for the page and labeled constructed inside the artifact headers. System change is the demo Scenario 1 API change (constructed). Annotated: index lines kept; refunds.md line 1 stale (endpoint removed), line 2 kept, line 3 kept as policy, incomplete as procedure.
3. **LongMemEval knowledge-update item** (Wu et al., ICLR 2025, arXiv:2410.10813). Literal dataset text NOT reproduced: a direct fetch of a dataset row failed (HF datasets-server rows endpoint returned 404 on Nov 26, 2026), so the brief's sanctioned fallback is used: a schematic of the item type's structure, labeled as this page's wording on the exhibit itself. Counts (72 answerable + 6 abstention of 78 by type) from the pinned dataset file, counted directly in earlier verified research; retrieval and answer accuracy scored separately, retrieval scoring skips abstention items.

## Eras

Eras A spine markup (rail with year marker, ghost numeral, dates; Era 5 rail dashed; overlap marker for the MemGPT Era 3/4 boundary; tail). Content enriched from `variants/ERA-DETAIL.md` verified bench only; UNVERIFIED bench items excluded. One primary placement per item (MemGPT in Era 4, cross-referenced from Era 3; Zep, Mem0, Graphiti, LangMem, sleep-time compute in Era 4, argued from in Era 5 prose only). Cyc carried with its verified 1995 CACM citation (DOI 10.1145/219717.219745); its start year and size figures are not stated (unverified per bench).

## Sections

Renumbered: 1 ground rule, 2 five forms (2.5 rewritten field-only), 3 taxonomy (state-snapshot cells and transcripts inapplicable cell rewritten without the author's results), 4 where reconstruction happens (rewritten: write time via Anthropic dreaming rationale, read time via LongMemEval split scoring, query time as design pattern in 5.5), 5 the field in one view (5.1 LongMemEval, 5.2 Mnemos, 5.3 Letta/sleep-time, 5.4 forgetting, 5.5 gate workflow, 5.6 Spaceship steering), 6 open questions (rewritten field-only, 10 items), 7 sources and status (field entries only). Demo script functionally identical; only its real-case and why strings were edited to field sources and new section numbers, plus the scrollspy section list. Figures 1 and 2 SVGs recolored to the light register; Figure 2's state-snapshot stale cell text replaced.

## Paid critique passes (this rebuild)

Logged in `variants/model-passes/v5-critique-openai-exhibits.txt` and `v5-critique-anthropic-register.txt`.

- OpenAI gpt-5.5, exhibits critique: prompt 2,556 tokens, completion 5,869 tokens, total 8,425.
- Anthropic claude-opus-5, register critique: input 4,957 tokens, output 9,644 tokens (5,808 thinking).

Applied: provenance labels moved inside artifact headers; Exhibit 3 annotation rebuilt on the taxonomy tags (superseded / kept as context / added) and the retrieval-behavior line removed from the artifact into the verdict; Exhibit 1 absolutes softened and quoted lines tagged; Exhibit 2 annotation precision (stale line covers both claims; duplicate-charge line tagged kept as policy, incomplete as procedure); duplicated thesis paragraph cut; contents strip completed with Sections 4 and 6; glance table fourth column made descriptive; card 01 covers all four fates; card 02 finding rewritten; thread 5 rewritten; scope paragraph rewritten as provenance, not defence.

Not applied, flagged for Mert: the Anthropic pass called the hero metadata device (Written against: Payments API v1 / Running on: Payments API v2) a gimmick because the API is the demo's constructed example, and proposed naming the page's real source dependencies instead. The device is part of the locked Hero B variant, so it was kept as approved; Mert's call.

## Verification

- Screenshot loop (`~/workspace/overhaul-tools/shot.js` and `scrollshot.js`): hero, demo, all three exhibits, eras 1/4/5, taxonomy, sources read at 1440; hero and exhibits read at 390. Exhibits read as documents. No page-level overflow at 1440 or 390 (document scrollW equals clientW at both widths; the at-a-glance table scrolls inside its own panel by design, as in the approved overhaul build). Zero JS errors.
- Functional tests (`functest.js`): 65/65 passed. Demo end to end, steering demo, codebox, anchors, scrollspy, progress bar.
- Rules audit on the final file: zero em dashes, zero en dashes; Arial/Helvetica sans throughout (monospace only for artifact text and code, as in prior approved builds); status labels intact.
- Removal audit, full-text search of the final `index.html`: "Mert" 0, "Turna" 0, "Paper 2" 0, "CORVUS" 0, "Where Should an Agent" 0, "Successful but Inapplicable" 0, "post-training" 0, "Phase 1" 0, "jev-1.14" 0, "revoke_active" 0, "frozen 90" 0, "4,363" 0, "This page's work" 0. "Jev" occurs exactly once: the Jev-Mem field paper entry in Era 5.

## Commits on design/v5

- f45ea2e: full rebuild (register, spine, exhibits, removal).
- 1fa88db: paid critique fixes.
- 61dd089: Exhibit 1 quotation trim to 48 words.

## Space sync

Space `ai-memory-after-updates` (draft, never shared) sync dispatched via artifact.edit against the final canonical file, same pattern as the v3, v4, and overhaul syncs.

## Open flags

- Branch base is design/overhaul, not main (see above).
- Hero metadata device kept as locked; Anthropic critique's objection recorded above for Mert.
- LongMemEval literal item text not shown (404 on the rows endpoint); schematic fallback used and labeled, per the brief's sanctioned fallback.
- Site title, eventual location, merge, and GitHub push remain Mert's open decisions from earlier rounds.
