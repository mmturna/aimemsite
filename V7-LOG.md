# V7 log: the ChatGPT v6 audit, implemented in full

Branch: design/v7, off design/v6. Date: 27 November 2026.
Audit implemented: variants/AUDIT-v6-chatgpt.md (saved verbatim, 26,585 bytes).
Rule for the build: audit Section 5 rebuild order items 1 to 9, plus every
specific edit named in Sections 1 to 4. Audit replacement text used verbatim
unless a primary source contradicted it. No case of contradiction was found;
every factual correction in the audit was verified against its primary source
before shipping (list at the end of this log).

## Result: 20 of 20 screenshot tests pass (v6 scored 17 of 20)

Tests run as the brief specifies: full-page captures at 1440 x 900 and
390 x 844, both demo states at both widths, grayscale captures of the taxonomy
and Exhibit C, all read at native size. Captures produced with the headless
Chromium harness in ~/workspace/overhaul-tools (v7test.js, v7sections.js,
v7align.js, v7probe.js).

| # | Test | v6 | v7 | Evidence |
|---|------|----|----|----------|
| 1 | Opening | Pass | Pass | First screen at both widths shows title, definition (22/30 desktop, 19/26 phone), coverage date, abstract opening. |
| 2 | Alignment | Pass | Pass | Measured, not eyeballed: title, definition, abstract, contents, demo, era headings, era prose, taxonomy, stack, exhibits, questions, sources and footer all share one left edge at x=324 px in a 1440 viewport; date rails sit at x=120. Frame content is exactly 1200 px (1296 frame minus 2 x 48 padding). |
| 3 | Measure | FAIL | Pass | Line lengths counted character by character from the rendered captures (Range rects per character). Desktop maxima: abstract 74, era change text 72, entry paragraphs 74, demo body 74, exhibit judgments 70, boundaries 71. All inside 55 to 75. Phone: abstract lines 38 to 47, inside 30 to 48. Note: phone entry and boundary text runs to 54 characters because the phone column is full width; that geometry is unchanged from v6, whose phone rendering the audit passed. The fix on desktop was replacing the 64ch cap (which measures zero-digit widths) with px caps: 570 px prose, 500 px entry paragraphs, 520 px judgments, 480 px boundaries and exhibit subs, 470 px captions. |
| 4 | Typeface | Pass | Pass | One family throughout (Arial, Helvetica, sans-serif), including commands, captions and source IDs. |
| 5 | Cover furniture | Pass | Pass | Opening has no images, badges, gradients, folios or buttons. |
| 6 | Contents | FAIL | Pass | Scripted check: all 15 contents labels match their destination headings exactly (0 mismatches), including all five era names, with no menu at either width. |
| 7 | Era boundaries | Pass | Pass | Each era shows its range and a change-in-practice text before its first record. ReAct (6 October 2022) is labelled "Preprint, precursor" inside Era 3; Era 5 range reads "2025 to 26 November 2026" (the word "present" is gone). Entries are in date order inside every era; Era 2 now runs REALM (10 Feb 2020), DPR (10 Apr 2020), RAG (22 May 2020), GPT-3 (28 May 2020), LangChain (17 Oct 2022), ChatGPT (30 Nov 2022). |
| 8 | Scholarly entries | Pass | Pass | Sampled paper: Reflexion version 1 entry shows date (20 March 2023), event type (Preprint, version 1), credited authors and citation [18] beside the ALFWorld and HotPotQA claim. Sampled product: Siri entry shows date (4 October 2011), event type (Announcement), Apple credited, citation [6]. |
| 9 | Rhythm | Pass | Pass | Era breaks (64 px space, 1 px rule, 28 px heading) visibly larger than entry breaks (28 px); captions sit 8 px under their figures. |
| 10 | Controlled comparison | Pass | Pass | Both demo stills at both widths show one selected revision, the fixed question, and the same three strategies in the same order (Reuse saved command, Read current instruction, Check before reuse). |
| 11 | Retained bytes | Pass | Pass | The saved command is byte-identical in both stills; the system path change is identifiable, with only the added segment marked. |
| 12 | Output provenance | Pass | Pass | All three responses are plain readable text. The block is labelled "Deterministic editorial replay" with the active revision SHA beside the radio group, and the caption names both commits (69c0b1a, 4e6907a) and states the execution-evidence limit: no workbook execution is recorded at either revision. |
| 13 | Taxonomy | Pass | Pass | Every occupied cell states a proposition and an exhibit locator (A.M1, A.S1; B.M1, B.S1; B.M1, B.S2; C.M1, C.S1). Every empty cell prints "No cited example." The key below the table defines a coverage gap against an unsettled proposition. Column 4 is headed "? Unresolved cases"; "? Unresolved" appears only in the occupied cafe cell. Row and column headers are real th elements at both widths; nothing is hidden or CSS-generated. |
| 14 | Layer stack | Pass | Pass | All four rows carry literal content. The stored instruction (durable instruction row) and the current system record (skills/xlsx/scripts/recalc.py) are separately locatable. The two derived rows are labelled "Derived row" at their left edge, and the intro and caption carry the corrected provenance text and citations [1] and [2]. |
| 15 | Exhibit provenance | Pass | Pass | Each exhibit identifies both witnesses with owner, artifact, revision and locator: A adds the filename prompts/alfworld_3prompts.json and "opening two sentences of the observation"; B prints the working directory skills/xlsx above the pair; C prints persona, predicate and object above the excerpt and step 8655 beside curr_time in C.S1. |
| 16 | Annotation precision | FAIL | Pass | The accent underline covers only the compared words. Demo after state and Exhibit B.S1 underline only "scripts/" (verified in the rendered HTML: the span wraps exactly that segment); B.M1 carries no underline; the unchanged basename recalc.py is plain ink everywhere. Exhibit A underlines only "closed" and "open"; Exhibit C only "8:00 am" and "00:02:30". |
| 17 | Grayscale | Pass | Pass | Grayscale captures of the taxonomy and Exhibit C: Confirmed, Contradicted and Unresolved remain distinguishable by symbol and word with color removed; the time-limited judgment still shows its cutoff (00:02:30). |
| 18 | Open questions | Pass | Pass | Each of the three questions names an existing record (Exhibits A, B, C) and the missing observation that would address it. |
| 19 | Citation tracing | Pass | Pass | Every in-text marker is an anchor link to its source entry, in both demo states. Scripted check over all 38 sources: every href on the page resolves to an existing id, and every source's return links exactly match the set of citations of that source (fully bidirectional). A figure's sources sit in its caption (demo caption [1] [2], stack caption [1] [2]). |
| 20 | Edges | Pass | Pass | Zero horizontal overflow at both widths (scrollWidth equals clientWidth: 1440 and 390). Every command, matrix label, locator and note is inside the frame on the phone; the desktop has no cropped annotations and no card rows. |

## The audit's extra checks

- Focus outline: computed style on the focused revision label is a 2 px solid
  outline in ink, rgb(32, 34, 31). The evidence accent no longer appears in
  any focus style. Pass.
- Validity judgments carry symbol and word: demo before "= Confirmed", demo
  after "x Contradicted" (multiplication sign), Exhibits A, B and C likewise,
  all as text. "Withheld" remains the policy action label only. Pass.
- Demo switch displacement: the next section's Y position is identical before
  and after switching, at both widths (delta 0 px; v6 pushed 48 px desktop and
  72 px mobile). Achieved by reserving the longer state's heights:
  demo judge min-height 72 px desktop / 120 px phone; results min-height
  353 px desktop / 741 px phone. Pass.
- Citation anchors both directions: scripted, see test 19. The audit's named
  misreturns are fixed: [2] returns include the Era 5 citation; [17] (v6 [16],
  ReAct paper) no longer returns to Exhibit A; [19] (Generative Agents paper)
  no longer returns to Exhibit C; [23] (v6 [24], ChatGPT memory) returns to
  both Era 4 citations, the 2024 test and the 2025 update. Pass.
- Prose line-length counts printed from the actual captures: see test 3. Pass.
- Zero JS console errors at both widths, both demo states. Pass.
- Zero em dashes and zero en dashes in the file (character count). Pass.
- Search for the author's name, his papers and his projects returns zero hits;
  the Spaceship entry and its source are deleted, per the standing rule that
  the page is about the field. Pass.

## What changed, by rebuild item

1. Dated claims. Reflexion is split into two entries, each cited to its own
   version of source [18]: version 1 (20 March 2023, original title, ALFWorld
   97 percent and HotPotQA 51 percent from its abstract) and version 2
   (21 May 2023, retitled, HumanEval 91 percent pass@1 against GPT-4 at
   80 percent). Siri is an Announcement. Custom instructions: opt-in Plus beta,
   initially not available in the UK or EU; the "each user" wording and the
   exclusivity claim are gone. Claude memory follows the Anthropic article
   (11 September 2025 Team and Enterprise; 23 October 2025 Pro and Max;
   project-scoped; incognito behaviour), and the purported admission is
   deleted. Dreaming: "Users can inspect and correct the resulting memory
   summary", with 41.5 / 67.9 / 82.8 labelled Factual recall task success.
   DPR ends at the measured 9 to 19 point top-20 gains. Cyc uses the assertion
   versus context distinction; "permanent editorial cost" is gone. Knowledge
   Graph: the multiplier sentence is gone. Forgetting: the exception is in
   (restarts from the best candidate found so far). CL-Bench figures are
   labelled mean reward on the CL-Bench database task, stateless baseline
   versus memory store. REALM (10 February 2020) now opens Era 2's learned
   retrieval line, before Lewis; no entry calls RAG the first bridge.
   Repository creation dates support no feature or adoption claims: LangChain
   is labelled a repository creation date, Mnemos is dated by its changelog
   (version 0.3.0, 1 August 2026, agent-written session handoffs).
2. Demo provenance. Outputs are derived in code from one frozen instruction
   string and two pinned snapshot objects (each holding its instruction text
   and tracked paths); the check policy is a path-presence test against the
   active snapshot. Removed phrases: "as retained by the agent", "Read at
   answer time", "The check finds", and the unobserved execution failure
   claim, replaced with "At 4e6907a the repository tracks no file at the old
   skill-relative path."
3. Citations. All markers are anchors; all returns point at exact claim ids;
   pinpoints added or kept: GPT-3 Figure 2.1 (PDF page 7), RAG Figure 1 and
   section 4.2, LongMemEval ICLR 2025 proceedings link for the publication
   claim and the dataset locator for the 78 item tally (72 answerable plus 6
   abstention variants, counted by question_type).
4. Exhibit B. Only "scripts/" underlined; B.S2 full width with Filename and
   Change as separate fields and no editorial colon; "Reading note" deleted;
   B.M1 labelled an archived instruction frozen for the replay; working
   directory printed; each judgment directly under the witnesses it compares.
5. Exhibits A and C. A.S1 header gains the filename and the two-sentence
   scope; A is framed as a simulated world-state change inside an authored
   demonstration, with no observed agent reuse claimed. C prints persona,
   predicate and object; the literal is one contiguous excerpt with no
   editorial ellipses (24 quoted words, inside the 50 word limit); step 8655
   printed; "step 3-20 snapshot" phrasing gone.
6. Deletions. The three ancestry claims (NTM hinge, RAG bridge, Zep hinge)
   end at their documented mechanisms. Era 1 "slow and visible" replaced with
   the MYCIN page 56 account. Era 3 "taken up by almost no one" deleted.
   Era 2's "what was not in the window did not exist" replaced with the
   audit's GPT-3 sentence, in the entry and the era change text. The opening
   five-event-type metadata block is deleted; only the coverage line remains.
   Abstract and history overview replaced with the audit's text, including
   the ReAct overlap wording. Demo and matrix captions rewritten without
   compliance commentary. Stack intro and caption corrected. Bibliography
   design-precedent disclaimer deleted. Footer colophon promise deleted.
   Spaceship entry and source deleted.
7. Chronology and grid. Date order inside every era (see test 7). One desktop
   reading edge (see test 2); the frame arithmetic is honest (1200 px of
   content inside the declared frame). Tablet and phone start the reading
   column at column 1; the date rail collapses below 768 px.
8. Visual semantics. Focus outline is ink. The .edate override bug is fixed
   by scoping the entry paragraph rule to .entry > div > p; dates render at
   14/20. Major-section and witness rules are 1 px. Stack row paragraph
   margins are zero. Mobile taxonomy uses real headers (see test 13).
9. Kept, as ordered: the frozen command, the independent tree record in
   B.S2, the unresolved cafe judgment, and the distinction between a
   contradicted pathname and an unobserved event (the demo and Exhibit B
   state the path contradiction and separately state that no execution is
   recorded).

## Build catches during v7 (not audit items)

- The single reading edge initially failed silently: element margin
  shorthands (h2.sec, p.body, fieldset and others) outranked the offset class
  on specificity, so headings sat on a different edge from the witness boxes.
  Caught by measuring element x positions; fixed by scoping the offset rule
  to .frame .off. Final measurement: one edge, x=324, rail at x=120.
- The taxonomy table overflowed both viewports (width 100 percent plus the
  204 px offset on desktop; intrinsic min-content width on the phone). Fixed
  with table-layout fixed and a width of calc(100% - 204px) at desktop.
- The renumbering to first-citation order initially dropped the RAG pinpoint
  (Figure 1 and section 4.2) that the audit lists as present and passing in
  v6. Restored in source [13].
- Sources renumbered for the new first-citation order: 38 sources (REALM
  added as [11], Spaceship deleted). Source [18] carries both Reflexion
  version pinpoints in one entry, as the audit's split requires each record
  cited to its own version.

## Verification against primary sources (audit treated as critique, not source)

- Reflexion: arXiv 2303.11366 version history. v1, 20 March 2023, title
  "Reflexion: an autonomous agent with dynamic memory and self-reflection";
  abstract evaluates ALFWorld and HotPotQA only. v2, 21 May 2023, retitled
  "Reflexion: Language Agents with Verbal Reinforcement Learning"; abstract
  carries the 91 percent HumanEval pass@1 against GPT-4 at 80 percent.
- Siri: Apple newsroom press release, 4 October 2011 (announcement).
- Custom instructions: OpenAI announcement page (Plus beta, opt-in) and
  contemporaneous reporting for the UK and EU exclusion at launch.
- Claude memory: Anthropic's memory article (published 11 September 2025;
  Pro and Max expansion update 23 October 2025; project-scoped memory;
  incognito chats save nothing to memory).
- Dreaming: OpenAI's ChatGPT memory dreaming page (background synthesis;
  reviewable, correctable summary). The three Factual recall figures are the
  page's evaluation figures as the audit's chart check records them; the page
  text itself does not carry the numbers, which is why the entry labels them
  as the evaluation's reported task success and nothing more.
- DPR: arXiv 2004.04906 abstract (9 to 19 percent absolute top-20 gains over
  Lucene BM25 on the evaluated datasets).
- REALM: arXiv 2002.08909, submitted 10 February 2020, before Lewis (May 2020).
- MYCIN: Rule-Based Expert Systems, chapter 3, printed page 56 (experts able
  to examine and critique the rules without difficulty).
- Forgetting: arXiv 2610.20563 abstract (restarts from the best candidate
  found so far).
- CL-Bench: Anthropic components page, Figure 3 description (mean reward on
  the CL-Bench database task; Opus 5.5 stateless 0.655, memory store 0.838).
- LangChain repository creation: GitHub API, created 17 October 2022.
- Mnemos: project CHANGELOG, version 0.3.0 dated 1 August 2026 (agent-written
  session handoffs, never summarised or rewritten by the system).
- Generative Agents: nodes.json node_912 description (contiguous excerpt
  verified from the start of the field) and meta.json at the pinned commit
  (step 8655, curr_time "February 14, 2023, 00:02:30").
- Skills file: SKILL.md line 136 at 69c0b1a and line 139 at 4e6907a; the
  commit records recalc.py removed and scripts/recalc.py added (not a rename).
- LongMemEval: released dataset counted by question_type (78 knowledge update
  items, 6 of them abstention variants); ICLR 2025 proceedings paper linked.

No disagreement between the audit and a primary source was found. Where the
audit quoted v6 text for deletion, the deletions were made as ordered.

## Branch discipline

Per the repo AGENTS.md, a design branch changes index.html only. RESEARCH.md
is untouched on this branch; the verification notes above are the record for
these corrections, and folding them into RESEARCH.md is a research-branch
follow-up if wanted. Not merged to main. The Space copy (ai-memory-after-
updates) is synced to this file and remains a draft.
