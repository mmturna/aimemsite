# V8 log: honing v7 toward the design brief

Branch: design/v8, off main (main holds the v7 page, commit a521152).
Brief: variants/DESIGN-BRIEF-chatgpt.md. Where the brief and the page disagree, the brief wins.
Harness: a Playwright Chromium script kept outside the repository, since AGENTS.md
limits design branches to index.html (and this log, which the task asks for). It takes
full-page captures at 1440 x 900 and 390 x 844, both demo states, grayscale copies,
viewport tiles for reading at native size, and scripted checks: line measure, broken
anchors, citation bidirectionality, return labels, accent count, overflow, clipping,
fonts, and the layout shift on a state switch.

## Iteration 0: baseline read of v7

Scripted measurements on main (a521152):

- Zero em and en dashes; zero hits for the author's name, his papers or projects.
- 55 citation markers, 38 sources. In each demo state, 4 of source [1]'s or [2]'s
  return links point at ids that exist only in the other state (8 dead returns overall,
  e.g. [2] "Demonstration, policy evidence" is dead while the page shows "before").
- Source [2] prints the return label "Exhibit B, boundary" twice, for two distinct claims.
- Demo switch shift is 0 px, but it is bought with fixed min-heights (353 px desktop,
  741 px phone) on the results block, so in the shorter state the caption floats about
  60 px below its table: a caption further from its figure than an entry break.
- Measure (characters per full rendered line). Desktop: entries 55 to 75, abstract 63
  to 75, but body text reaches 76, judgments 77, boundaries 76, captions 79 and question
  notes 83. Phone (limit 30 to 48): abstract and era text pass, but entry paragraphs run
  to 55 (71 lines over 48), boundaries 57, judgments 54, captions 57.
- One reading edge holds: title, definition, abstract, contents and all era and section
  headings at x=324 desktop, x=20 phone. No horizontal overflow at either width.
- Accent is used only on the five evidence underlines.

Five weakest points against the brief:

1. Citation tracing breaks in the demo: 8 bibliography returns are dead in one state or
   the other, and [2] has an ambiguous duplicate label (test 19).
2. Measure fails on the phone for the most-read text, the era entries, and on desktop
   for captions and question notes (test 3).
3. Demo rhythm: the reserved height detaches the caption from its figure (test 9), and
   the phone demo repeats three uppercase labels per row, about 1,700 px of scrolling.
4. Era entries still end on editorial conclusions the cited record does not contain
   (for example "nothing in the system flagged the rules nobody revisited", "a notebook
   that can quietly contain stale or wrong entries", "built to be checked"). The audit's
   rule: end the entry when the evidence ends.
5. Version pinning: most arXiv citations link the unversioned abstract while the entry
   quotes a number (DPR 9 to 19 points, MINJA 98.2 percent, LongMemEval 30 percent,
   LoCoMo 35 sessions). This is the v6 defect class; each number must be pinned to the
   version that contains it.

Plan: iteration 1 citations; iteration 2 measure, rhythm and phone demo; iteration 3
source verification and version pinning; iteration 4 editorial conclusions; iteration 5
brief conformance sweep (title width, captions, contents, exhibits); re-score after each.

## Iteration 1: citation integrity and demo rhythm

- Bibliography returns to state-specific demo claims now carry the state they belong
  to ("Demonstration before the move, policy evidence") and switch the demo to that
  state before jumping. Harness clicks all 8 such returns from the opposite state: all 8
  land on a visible marker, at both widths. Dead returns: 8 to 0.
- Source [2]: "Exhibit B, date of the change" and "Exhibit B, revised instruction at line
  139" replace the duplicated "Exhibit B, boundary".
- Demo height is now locked per row (judgment line and each strategy row take the
  taller of the two states, recomputed on resize) instead of one block min-height, so the
  caption sits directly under the table in both states. Switch shift stays 0 px.
- Phone taxonomy was a squeezed four-column table whose headers overprinted
  ("= CONFIRMED×CONTRADICTED"). It now stacks: each retention form is a heading with its
  three judgment lines labeled "= Confirmed", "× Contradicted", "? Unresolved".
- Passage codes in the taxonomy (A.M1, B.S2, ...) now link to the exhibit passage.
- Witness tags lose letterspacing on mixed-case text; the title runs on one line.
Verdict: test 19 now passes outright; test 9 passes in both states.

## Iteration 2: measure

Desktop caps tightened for captions (440 px), judgments (500), boundaries (460), question
notes (500), entries (492). Phone: entries, judgments and body set at 17/26 with a
332 px cap; boundaries 16/23 at 298 px; captions 15/21 at 308 px.
Result, characters per full line, desktop: every class within 54 to 75. Phone: every
class within 30 to 48. Verdict: test 3 passes.

## Iteration 3: sources checked against the pinned versions

Read the arXiv version histories and the version-1 abstracts or PDFs for every arXiv
citation, and the publisher pages for the product claims.
- Defect found, same class as the v6 Reflexion error: MINJA was dated 5 March 2025
  (version 1) but printed under its version-3 title (24 October 2025). Version 1 is "A
  Practical Memory Injection Attack against LLM Agents". The entry now carries the v1
  title; the source notes the retitle. The 98.2 percent figure is in the v1 introduction
  (it is not in any abstract), so the source now pinpoints it there.
- Defect found: the Jev-Mem entry called Jev "a typed classifier" deciding "what is
  superseded and what is revoked". The paper says a System-One controller handles typing,
  organization, routing, budgets and stopping, realized with Jev, which produces typed
  probabilistic decisions; nothing about supersession or revocation. Rewritten to the paper.
- Pinned: all 17 other arXiv links now point at v1, each checked to contain its claim
  (DPR 9 to 19 points, GPT-3 175 billion and no gradient updates plus Figure 2.1 on v1
  page 7, Generative Agents twenty five agents, MemGPT virtual context management,
  LongMemEval 30 percent, Memory-R1 ADD, UPDATE, DELETE, NOOP, LoCoMo up to 35 sessions,
  RAG index hot-swap without retraining, Zep validity periods and edge invalidation,
  Reflexion v1 97 and 51 percent). Mnemos CHANGELOG pinned to commit 89ab3f6 (was main);
  its 0.3.0 entry states handoffs are never summarized or rewritten.
- Confirmed unchanged: Dreaming chart "Factual recall" 41.5, 67.9, 82.8 (the page's data
  key is named adherence, the chart title is Factual recall); Anthropic Figure 3 Opus 5.5
  0.655 and 0.838, and the 200 lines or 25 KB MEMORY.md limit; Claude memory dates,
  incognito wording and Team and Enterprise retention; ChatGPT memory test of 13 February
  2024 and the 10 April 2025 update; Siri "Mom" from the address book.

## Iteration 4: entries end where the evidence ends

Removed or rewrote 23 closing sentences the cited record does not contain, for example
"nothing in the system flagged the rules nobody revisited" (MYCIN), "its errors were
editorial, visible, and correctable in the open" (WordNet), "the assistant does not
re-verify them" (Siri), "including its failure mode" (ChatGPT), "a notebook that can
quietly contain stale or wrong entries" (Voyager), "a survey that merges them has already
made a small validity error" (Era 5), "built to be checked" (Jev-Mem), "Maintenance is
now documented practice" (Anthropic). Where a closing sentence stays, it restates the
source (RAG index hot-swap, Wikidata open editing, MINJA records retrieved as
demonstrations). The history introduction now explains dating and event labels instead
of two orphan sentences. No new factual claims were added.

## Iteration 5: alignment and residual measure

- Exhibit subtitles ("An observation recorded early in a simulated trajectory ...") sat
  on the outer rule edge, 204 px left of their heading: `.exhibit .exsub` reset the
  column offset with a margin shorthand. Fixed; all 49 column elements now share one
  left edge (324 px desktop, 20 px phone), checked in script.
- Replay note capped at 600 px on desktop (it ran the full 1,200 px frame).
- Phone era-change paragraphs and boundaries were at 49 characters; now 46.

## Final scorecard (captures of the last commit, read at native size)

| # | Test | Verdict | Evidence |
|---|------|---------|----------|
| 1 | Opening | Pass | Title, definition, coverage date, abstract start on the first screen at both widths |
| 2 | Alignment | Pass | One content edge, 324 px desktop and 20 px phone, for all 49 column elements |
| 3 | Measure | Pass | Desktop full lines 54 to 75 characters in every class; phone 30 to 48 |
| 4 | Typeface | Pass | Arial throughout; computed font families: one |
| 5 | Cover furniture | Pass | No images, badges, gradients, folios or buttons in the opening |
| 6 | Contents | Pass | All destinations including five eras printed; contents check finds 0 mismatches |
| 7 | Era boundaries | Pass | Each era prints a range and a change paragraph before its first record; 2023 and 2025 overlaps stated in the era ranges and the history introduction |
| 8 | Scholarly entries | Pass | Sampled paper (Reflexion) and product (ChatGPT memory) show date, event type, credit, citation |
| 9 | Rhythm | Pass | Measured: era break 64 px desktop and 40 px phone, entry break 32 and 24 px, caption 8 px under its table or figure, same in both demo states |
| 10 | Controlled comparison | Pass | One selected revision, fixed question, same three strategies in the same order |
| 11 | Retained bytes | Pass | Saved line identical in both stills; "scripts/" is the only underlined change |
| 12 | Output provenance | Pass | Three responses printed in full; caption names the deterministic editorial replay |
| 13 | Taxonomy | Pass | Every occupied cell names a proposition and linked locator; empty cells print "No cited example."; phone stacks with labels |
| 14 | Layer stack | Pass | Every level holds literal content; stored instruction and current record are separate rows |
| 15 | Exhibit provenance | Pass | Each exhibit prints owner, artifact, revision or time, locator for both witnesses |
| 16 | Annotation precision | Pass | Accent count 5 (before) and 6 (after), each on the compared words only |
| 17 | Grayscale | Pass | Judgments carry words and symbols (=, ×, ?); the time-bounded judgment keeps its cutoff |
| 18 | Open questions | Pass | Each names an existing record and the missing observation |
| 19 | Citation tracing | Pass | 0 broken anchors, 0 one-way citations, 0 duplicate return labels, 8 of 8 state returns land visible |
| 20 | Edges | Pass | Horizontal overflow 0 and clipped elements 0 at both widths, both states |

Static scan of the page: em dashes 0, en dashes 0, author name 0, "Paper 2" 0, "CORVUS" 0,
"post-training" 0. Demo state switch moves nothing below it (0 px at both widths).

## Left for a research branch

Two corrections on the page are not yet in RESEARCH.md, which design branches may not
edit: the MINJA version-1 title, and the Jev-Mem description (RESEARCH.md 6.6 still says
"typed classifier ... in charge of memory control decisions"; the paper's wording is a
System-One controller realized with Jev). ERA-DETAIL.md item 5 carries the version-3
MINJA title against the version-1 date.

## Iteration 6: scroll flow

The page is 17,351 px on desktop and 28,535 px on the phone. Below the contents, the
reader had no way to tell where they were or to get back to the contents.
- Running head: a 40 px bar, paper on a rule, appears once the contents block has scrolled
  away. It holds a link back to the contents and the current position, for example
  "History: five eras · Era 3. Agents keep their own notes". Below 1200 px it shortens to
  "History · Era 3, 2023" (and to "History · Era 3" below 360 px), so it never truncates.
  Checked every 300 px at 1440, 900, 390 and 320 px: no overflow.
- Anchor jumps leave room for the head (scroll-padding-top 56 px). The cited marker, the
  source number or the passage tag that a link lands on gets a 2 px ink outline, so a
  jump shows where it landed. Keyboard focus on links shows the same outline.
- Sources [1] and [2] group their returns ("Demonstration after the move: judgment,
  reuse row, read row, check row · Stack: system record, caption · Exhibit B: ..."),
  which cuts each list from 8 and 11 full labels to a few short ones.
- Entries trimmed to the brief's 60 word limit (MYCIN 69, LongMemEval 61, Claude memory 73,
  Dreaming 66, Anthropic 71 words before), and the Era 5 introduction from 95 to 64 words
  (brief: 45 to 75). Nothing was added. The cuts remove restatements and two
  qualifications (Claude retention settings, the Dreaming summary control).
Harness: 0 broken, 0 one-way citations, 0 overflow, 0 clipped, 0 px shift.

## Iteration 7: history navigation

Browser test finding: Back from a Before return to an earlier After return restored the
URL #cit-2-2 but left Before selected, so the marker did not exist. A hashchange handler
now switches to the state that owns the fragment before scrolling. Checked: forward
chain ends #cit-1-2 Before; Back twice gives #cit-2-2 After with the marker 56 px from
the top; Forward twice gives #cit-1-2 Before.

## Iteration 8: section against era

The History heading and the Era 1 heading sat under identical 1 px ink rules at the same
size, so the eras read as siblings of the major sections. Major sections now open on a
2 px ink rule; eras and exhibits keep 1 px. The difference holds in grayscale.
Harness: 0 broken, 0 one-way citations, 0 overflow, 0 clipped, 0 px shift. Height
17,358 px desktop, 28,542 px phone.

## Scorecard after iterations 6 to 8

All 20 tests still pass. Changed evidence: 9 Rhythm (section and era breaks now differ
by rule weight), 19 Citation tracing (target outline, grouped returns for [1] and [2],
Back and Forward keep the right demo state), 20 Edges (running head checked at 1440,
900, 390 and 320 px, no truncation).
