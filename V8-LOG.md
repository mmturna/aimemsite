# V8 log: honing v7 toward the design brief

Branch: design/v8, off main (main holds the v7 page, commit a521152).
Brief: variants/DESIGN-BRIEF-chatgpt.md. Where the brief and the page disagree, the brief wins.
Harness: tools/capture.py (Playwright Chromium, full-page captures at 1440 x 900 and
390 x 844, both demo states, grayscale copies, viewport tiles for reading at native
size, metrics.json with scripted checks). Run: `~/.venvs/pw/bin/python tools/capture.py OUTDIR`.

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
