# Review: "What Memory Keeps After the System Changes"

## 1. Why it reads as AI-generated

The execution is fine. The problem is that **nothing in the design came from the subject.** Every decision is a default, and readers can sense defaults. These are the specific tells:

- **The palette is borrowed, not derived.** #080A0B / #C7CDD0 / #F07855 is someone else's identity. The coral accent decorates links, the progress bar, and chips at once, so it means nothing. A page about validity has no visual grammar for validity.
- **The template stack.** Sticky header, 2px progress bar, sticky scrollspy TOC, hairline tables, and outlined status chips together form the exact kit every model produces when asked for "editorial." The outlined chip is the loudest tell. It is shadcn residue.
- **Uniform rhythm.** Every section has the same hairline, the same h2, the same 17/1.78 body, and the same gap. The page has no pulse. The history spine, the demo, and the open questions all get identical treatment, which tells the reader nobody decided what mattered.
- **Regular-weight headlines at clamp(42, 68).** This is "tasteful restraint" with no contrast. Light display type over dark gray body creates no hierarchy, only size.
- **No trace of an author or of time.** The page argues that state changes over time, yet it carries no dates, no version, no revision marks, and no marginalia. It presents itself as timeless, which contradicts the thesis.

## 2. Moves

**1. Give the page its own version number.** In the header, replace the sticky nav with a stamp, top left: `Page v4 · written against corpus of 2025-03`. Each major section gets a small gray line under its h2, such as `last verified 2025-02-11`. The page then performs its own argument: it retains everything and states how fresh each part is.

**2. Build a four-state validity type system and use it everywhere.** Assign one treatment per validity state from the taxonomy, using only Arial and color:
- **Valid:** ink.
- **Stale:** muted #8D969C with a 1px dotted underline.
- **Superseded:** a thin strike at 40% opacity, with the replacement in superscript.
- **Unknown:** ink with a 6px open circle after the term.

Apply these to claims in prose, demo memory entries, taxonomy cells, and sources. Once defined in the taxonomy figure, the grammar pays off across the entire page.

**3. Reserve the accent for invalidation only.** Make links ink with an underline. The accent then appears only when something becomes invalid: the update event in the demo, the "superseded" marker, and era breaks. Scarcity gives it meaning.

**4. Switch to paper.** Drop the dark scheme. Use paper #EFEDE6, ink #1A1A18, muted #7A776E, accent #C2410C, and a ledger rule of #D6D2C6. Memory, logs, and ledgers are paper artifacts, and a light ground makes the strike and dotted states legible. Dark also makes "stale gray" indistinguishable from body text.

**5. Draw the era spine to time scale.** Run a single vertical rule in the left margin, with each era positioned in proportion to its real date span, not stacked as equal blocks. Long quiet periods should look long. Put the era year in bold Arial at 64px, ink at 12% opacity, behind the era title. Mark papers as filled dots on the rule, projects as open dots, and products as short ticks. The reader sees clustering before reading a word.

**6. Render the demo store as a ledger, not cards.** Use numbered rows with columns for `#`, `written`, `under system`, `content`, and `state`, all in tabular figures. When the system update fires, insert a full-width accent rule into the ledger labeled `system v2 deployed`. Rows above the line keep their content and change their state column. That single line is the thesis.

**7. Use sidenotes instead of the sidebar TOC.** Put a 220px right margin column on desktop for marginalia: citations, the author's asides, and "this changed since v3" notes. Place them inline on mobile, behind a small superscript number.

**8. Turn the taxonomy into a printed matrix.** Use 5 rows by 4 columns with no chips and no boxes. Each cell gets the validity treatment from move 2 applied to its example text, plus a cell number (A1 to E4) that the prose references. Bold the row headers. Set the column headers vertically at 13px uppercase with 0.08em tracking.

**9. Present open questions as an issue log.** Give each question a fields line such as `Q-07 · opened 2024-11 · status: open`, followed by the question. Show resolved ones too, struck through, with a pointer to the answer. Closed questions prove the work moved.

**10. Make the sources a changelog.** List each source with `read` and `rechecked` dates. Mark any whose claim has since been contradicted with the superseded treatment. Present the accuracy labels on the author's own work exactly as they are, in the same column format, untouched.

**Type scale.** Set the h1 in Arial Bold, 76px, line-height 0.98, tracking negative 0.02em. Set h2 in bold at 28px and body at 18/1.55 with a 64ch measure. Use real weight contrast, not just size.

## 3. Motion native to the subject

**1. Going stale.** When the demo update fires, affected ledger rows do not vanish. Their text color eases from ink to muted over 1400ms, staggered 90ms per row top to bottom. A dotted underline then draws left to right over 500ms. The state cell flips text at the end. Retention is visibly automatic, and validity visibly drains.

**2. Reconstruction.** For the strategy that rebuilds an answer, type the answer out at 25ms per character. As each clause appears, the ledger row it came from gets a 2px left accent bar that holds 700ms and fades. Any clause sourced from a stale row arrives already dotted. The reader watches provenance happen.

**3. The page's own decay.** On scroll into each era, its year numeral fades from 12% to 4% opacity over 800ms as the next era's numeral rises. A single counter in the header ticks `system v1 → v5` as you pass era boundaries. Respect `prefers-reduced-motion` on all three: snap to end states.

## 4. Remove

- The 2px progress bar.
- The sticky scrollspy sidebar TOC.
- Every outlined chip.
- The borrowed palette and the coral-on-everything habit.
- Hairlines between every section. Keep rules only where they carry meaning: ledger rows, the era spine, the update line.
- The 1.78 line-height.
- The sticky header beyond the version stamp.
- Any hero that does not state the thesis in one sentence: *"After an update, retention is automatic and validity is not."* Put that sentence in bold at 76px, then the demo directly beneath it, above the fold.
