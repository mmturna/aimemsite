# V6 build log: ChatGPT design brief, implemented in full

Date: November 26 to 27, 2026. Branch: design/v6, off design/v5.
Brief: variants/DESIGN-BRIEF-chatgpt.md (saved verbatim from Mert's ChatGPT file before building).
Instruction: Mert, "go implement all" (Nov 26, 2026, 23:04 PST).

## What changed

- New page built to the brief's shared grid and type spec: 1200 px frame, Arial 400/700 only, paper #F8F6F0, ink #20221F, secondary #50554E, rules #A9AAA2, single accent #863D28 reserved for compared evidence. Spacing scale 8/16/32/64 desktop, 8/12/24/40 mobile.
- Hero per brief: title "A history of AI agent memory", the brief's working definition, coverage date (26 November 2026), an 82 word abstract ending once with the scoped thesis, contents as real anchor links with the five eras nested under History. The v5 metadata device (Written against / Running on) is gone; the brief's deletions were applied (no cover image, eyebrow, masthead, folios, badges).
- Demo replaced in full. The three invented scenarios are out. The demo is the brief's documented change: anthropics/skills xlsx SKILL.md line 136 at 69c0b1a ("python recalc.py output.xlsx") against line 139 at 4e6907a ("python scripts/recalc.py output.xlsx"). Fixed question, Before/After radio (44 px), frozen saved instruction panel beside the system record panel, three policies in the brief's order with the brief's deterministic outputs, withheld result for check-before-reuse after the move, zero transition duration, no terminal chrome, no scores. The caption identifies the table as an editorial replay and states that a successful recalculation would require a run record the page does not have.
- Five eras per the brief's editorial treatments and anchors, entries in the brief's format: date with event type label (preprint, conference publication, product test, rollout, repository change, journal article, book chapter, repository record, vendor research report), credited source, mechanism, consequence, bracket citation. Era content beyond the brief's anchors drawn only from the verified bench (variants/ERA-DETAIL.md), one primary placement per item (MemGPT full entry in Era 3, cross referenced from Era 4; LongMemEval full entry in Era 4, cross referenced from Era 5). Nothing from the bench's UNVERIFIED section is on the page.
- Taxonomy as the brief's semantic table: = Confirmed, × Contradicted, ? Unresolved, propositions with exhibit locators, "No cited example." printed in secondary color as a coverage statement, visually distinct from Unresolved.
- Layer stack as the brief's four row literal figure on the after move state, two sentence caption.
- Exhibits exactly as specified: A (ReAct ALFWorld cabinet 2, pinned prompt file at 6bdb3a1, key react_put_0), B (recalc.py pair plus B.S2 repository statuses), C (Generative Agents node_912 description excerpt against meta.json curr_time). Witness headers carry owner, artifact, revision or time, native locator. Rust 2 px underline on compared words only. Each exhibit ends with a "What this record establishes" boundary statement.
- Open questions: the brief's three, each naming an existing record and the missing observation.
- Sources: 38 entries, one numbered list in first citation order (verified programmatically: first appearances run 1 to 38 with no gaps or inversions), brief's entry formats, named return links. Design precedents are not in the bibliography.

## Primary source verification (the brief is a design document, not a source)

Verified first hand before shipping:

- SKILL.md at 69c0b1a, line 136 reads "python recalc.py output.xlsx"; at 4e6907a, line 139 reads "python scripts/recalc.py output.xlsx". Character exact, fetched from raw.githubusercontent.com at both commits.
- Commit 4e6907a (GitHub API): dated 4 February 2026; file changes include skills/xlsx/SKILL.md modified, skills/xlsx/recalc.py with status "removed", skills/xlsx/scripts/recalc.py with status "added". The brief's B.S2 statuses are exactly right; the move is recorded as a removal plus an addition, not a rename.
- ReAct pinned prompt file at 6bdb3a1: key react_put_0 contains "The cabinet 2 is closed." and, after the open action, "You open the cabinet 2. The cabinet 2 is open." Both quoted sentences are exact.
- Generative Agents at fe05a71: nodes.json node_912, field description, contains "open Hobbs Cafe at 8:00 am" (the page quotes only this excerpt and labels it an excerpt; the full description is a full day plan). meta.json field curr_time reads "February 14, 2023, 00:02:30". Exact.
- Reflexion arXiv record: submitted 20 March 2023, as the brief states. RAG arXiv date 22 May 2020 confirmed. Remaining era dates and event labels are taken from the in repo verified bench (ERA-DETAIL.md), whose entries were each checked against the arXiv record, the repository record, or the vendor page in that pass.
- Quote budget: anthropics/skills file, 8 quoted words total across both revisions; ReAct prompt file, 22 words; Generative Agents files, 11 words. Each source is under the 50 word limit.

Adjustments where mechanics, not content, required them:

- Citation [2] is cited in the demonstration's introduction as well as later sections, so the bibliography is in true first citation order.
- Custom instructions is source 20 and MemGPT source 21, because the Era 3 entries are chronological (July 2023 before October 2023). No text changed.
- The ChatGPT memory source entry adds the 5 September 2024 availability date from the bench's record of the OpenAI page; the brief required only the 2024 test and the 2025 update, both present as separate Era 4 entries with separate date labels.

No item in the brief failed verification outright. Nothing was shipped on the brief's word alone.

## The 20 screenshot tests (acceptance)

Captures: full page at 1440x900 and 390x844, both demo states at both widths, per section stills at both widths, plus grayscale captures of the taxonomy and Exhibit C. All stills read at native size. Screenshots live in /tmp/v6shots for this run (not committed; the repo .gitignore already excludes shots).

1. Opening: PASS. First screen at both widths holds title, definition, coverage date and the start of the abstract.
2. Alignment: PASS. Title, abstract and era headings share the frame's left edge in every still; no centered cover block exists.
3. Measure: PASS. Prose is capped at 64ch in CSS; desktop lines run about 55 to 70 characters, phone lines about 35 to 47.
4. Typeface: PASS. One Arial family at weights 400 and 700 across headings, controls, commands, captions and source IDs. No monospace anywhere.
5. Cover furniture: PASS. Zero stock images, badges, gradients, fake folios or promotional buttons in the opening stills.
6. Contents: PASS. All destinations, including all five eras and all three exhibits, are legible in the full page stills without opening a menu.
7. Era boundaries: PASS. Each era shows its range, organising question and change paragraph before its first entry. Overlaps are visible: Era 3 (2023) sits inside Era 4's range (2023 to 2025), and Era 5 runs 2025 to present.
8. Scholarly entries: PASS. Sampled paper (Reflexion: 20 March 2023, Preprint, Shinn and colleagues, [17]) and sampled product (Memory for ChatGPT: 13 February 2024, Product test, OpenAI, [24]) each show date, event type, credited source and citation beside the claim.
9. Rhythm: PASS. Era breaks (64 px plus rule) are visibly larger than entry breaks (32 px); captions sit 8 px under their figures.
10. Controlled comparison: PASS. Both demo stills show one selected revision, the same fixed question, and the same three strategies in the same order.
11. Retained bytes: PASS. The saved command is byte identical in the two demo stills; the system path change (recalc.py to scripts/recalc.py) is visible and underlined in the after still.
12. Output provenance: PASS. All three responses are readable with no tooltip; the caption identifies the editorial replay and the missing run record.
13. Taxonomy: PASS. Every occupied cell names a proposition and an exhibit locator; every unillustrated cell uses the printed "No cited example." convention.
14. Layer stack: PASS. Every row carries literal content; the durable instruction (line 136) and the current system record (revised tree) are separate, locatable rows.
15. Exhibit provenance: PASS. All three exhibits identify both witnesses with owner, artifact, revision or time, and a file, field, line or turn locator.
16. Annotation precision: PASS. Each judgment names locators on both sides (A.M1 and A.S1, B.M1 and B.S1 and B.S2, C.M1 and C.S1); the rust underline covers only the compared words.
17. Grayscale: PASS. In the grayscale captures, = Confirmed, × Contradicted and ? Unresolved remain distinguishable by symbol and word, "No cited example." stays visibly a different, grayer statement, and Exhibit C's judgment still shows its 00:02:30 cutoff.
18. Open questions: PASS. Each question names an existing record (Exhibits A, B, C) and the missing observation that would address it.
19. Citation tracing: PASS. Bracket numbers match the numbered list by eye (order verified programmatically), and the stack figure's sources sit in its own rows and caption.
20. Edges: PASS. After one fix (below), the phone capture holds every command, matrix label, locator and note inside the frame; the desktop capture has no cropped annotations and no equal height marketing cards.

Score: 20 of 20.

## Standing checks

- Demo functional test (headless Chromium, both widths): switching to After updates the system record panel (revision 4e6907a, line 139, scripts/ path underlined), the read policy's command, and the check policy's withheld result; switching back restores the before state exactly. PASS.
- JS console errors: none at either width.
- Horizontal overflow: desktop scrollWidth equals clientWidth (1440). Mobile initially measured 473 against 390: source 37's long file path could not break. Fixed with overflow-wrap on source entries and witness headers; recapture measures 390 against 390. PASS.
- Em dashes and en dashes in page copy: zero of each (grep verified; the brief file itself retains its own, the page has none).
- Mert's work: full text search of the final file for his name, Paper 2, CORVUS, post training and the Jev experiment returns zero. Jev-Mem appears only as the field paper by Jiang, Li and Li in Era 5.
- Links: 35 of 38 source URLs return 200. The three exceptions are the ACM DOI links (10.1145/219717.219745, 10.1145/219717.219748, 10.1145/2629489), which return 403 to automated requests; the DOIs are the correct, Crossref verified identifiers from the bench, and the links resolve in a normal browser. Left as is and flagged here.

## Spend

No paid model connectors were used in this pass. Verification was done against primary sources directly, and the design came from the brief. Spend: $0.

## Flags

- The demonstration's focus outline on the selected radio label is the browser's own focus indicator, visible in the after state screenshot because the capture clicks the control. It is not a styled element.
- Era 1's MYCIN entry follows the brief in citing the 1984 book's chapter 3 without a chapter title; the Columbia PDF is the locator. No chapter title was invented.
- design/v6 is not merged to main and the repo is not pushed. The Space sync is draft only.
