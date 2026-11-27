# Agent Memory History Spine: Two Treatments

## Treatment A: Vertical Spine

**Layout**
- The page is 1200px max width. A continuous 1px rule sits at x=120px, colored #C7CDD0 at 30% opacity, running the full height of the history.
- Spacing is time-scaled at 140px per year from 2014 to 2026.
- Era 1 has an open start. Above 2014, the rule breaks with two 12px diagonal slashes and the label "earlier" at 11px.
- Era cards sit right of the rule, from x=168px to 1200px. Each card's top edge aligns with its start year on the rule.
- Cards are not boxed. Each is marked by a 1px top border at 15% ink and nothing else.
- Card height is set by content, but the gap below a card is set by time. Era 3 (one year) therefore sits tight against Era 4.

**Era numerals**
- Arial Bold 120px, #C7CDD0 at 8% opacity, positioned at x=0 and overlapping the rule.
- The era title sits over the numeral at 28px regular, #C7CDD0, line-height 1.15, max 22ch.
- The date range sits above the title: 12px, uppercase, letter-spacing 0.12em, #F07855.

**Three columns**
- Grid is `grid-template-columns: 5fr 3fr 3fr; gap: 32px;`. Papers get the most width because they carry the argument.
- Column heads are 11px uppercase, 0.14em tracking, 50% ink. They print once per card, not as a sticky header.
- Items are 15px/1.4. The year goes right-aligned in a 40px slot before the name, with `font-variant-numeric: tabular-nums`, at 55% ink.
- Era 1 Products reads "none defining" at 40% ink. The cell is not left blank, so the absence is stated.
- Era 1 Projects reads "Hand-built knowledge bases" with a small "category" tag (10px, 1px outline), so it is not mistaken for a named project.

**Era 5 boundary**
- At 2025 the rule changes from solid ink to a 1px dashed #F07855 line (`stroke-dasharray: 4 4`).
- At the 2026 position, a full-width accent rule crosses the page, labeled "now, 2026" at 12px.
- Below that line the rule continues 200px and fades to transparent. Nothing is drawn past it.
- The "This page's work, with its labels on" panel sits directly under the now line, indented to x=168px.
- Each of the four items carries its status as a literal label: 11px uppercase, 1px #F07855 outline, 2px 6px padding.
  - Paper 2: UNPUBLISHED, REVISED
  - CORVUS: BOUNDED NULL
  - Run 1: GATE FAILED
  - Jev: PINNED, NO RESULTS
- The labels are not colored green or red. All four use the same accent, because none is a success state.

**Interaction**
- Minimal. Hovering an item underlines it at 1px, offset 3px.
- As each card enters the viewport, its year segment on the rule brightens to 70% ink, so the rule fills as you read.
- `prefers-reduced-motion` disables the fill and shows the rule at 70% throughout.

**Hand-made detail**
- The 2023 overlap is drawn honestly. Between the 2023 and 2024 positions, the rule splits into two parallel lines 6px apart, one for Era 3 and one for Era 4, and rejoins at 2024.
- A margin note at 11px, 45% ink, sits beside the split: "Eras 3 and 4 overlap here."
- No template does this, because templates assume eras tile.

## Treatment B: Horizontal Strip

**First viewport**
- The top 96px is an overview band showing the whole arc, 2014 to now, at 100vw. It does not scroll.
- The axis is 1px ink at 40%. Era bands are alternating fills at 3% and 6% ink, each labeled with its numeral and its first two title words at 11px.
- Era 5 is filled with a gradient running from 6% to 0% as it moves right.
- The visible window of the main strip is drawn on the overview as a 1px #F07855 rectangle. Dragging that rectangle pans the strip.
- Before any scrolling, the reader sees the full arc and knows where they are within it.

**Main strip**
- Height is 420px collapsed and 640px expanded.
- Uses `scroll-snap-type: x mandatory`, with each panel set to `scroll-snap-align: start`.
- Panel widths follow content weight, with a minimum of 48vw:
  - Era 1: 64vw
  - Era 2: 56vw
  - Era 3: 48vw
  - Era 4: 88vw
  - Era 5: 100vw
- Era 4 is widest because it holds five papers.

**The graphic**
- The axis runs at y=240px, 1px #C7CDD0 at 50%, continuous across all panels.
- Year ticks are 1px by 8px, with era boundaries drawn as 1px by 28px ticks.
- Items sit in three lanes:
  - Papers above the axis, as 1px vertical stems 24 to 96px tall, staggered to avoid collisions.
  - Projects on a lane 32px below the axis.
  - Products on a lane 72px below the axis, as 6px by 6px squares filled #F07855.
- Products are the only filled marks, so consumer arrival reads as punctuation.
- Labels are 13px horizontal text, set at the stem tip.
- Clusters show density directly. The three 2023 papers stand as a tight group of stems. Era 4's five papers spread across three years.

**Scroll affordances**
- The next panel always peeks 10vw from the right edge, with a 1px vertical era boundary visible.
- A counter at the bottom right reads "2 / 5" at 12px tabular figures.
- Left and right arrow keys move one panel. Shift plus wheel pans.
- At either end, a 40px gradient to #080A0B appears only when more content exists in that direction.

**Expand**
- Clicking the era title (24px, inside a `button`) grows the panel height from 420 to 640px over 200ms ease-out.
- The expanded area below the products lane shows three lists, Papers / Projects / Products, in a `3fr 2fr 2fr` grid at 14px/1.4.
- Only one panel expands at a time. `aria-expanded` is set on the button.
- The axis does not move during expansion, so the graphic stays a stable reference.

**Era 5**
- There is no closing boundary tick. Past the 2026 tick, the axis turns to `stroke-dasharray: 4 4` in #F07855 and runs to the panel's right edge, fading out over the last 30vw.
- A vertical accent line at the 2026 position runs the full strip height, labeled "now".
- The work panel ("This page's work, with its labels on") sits right of the now line, in the space where the future would be.
- Its four items use the same outlined status labels as Treatment A, stacked at 14px. This states plainly that these are unresolved.

**Hand-made detail**
- Every label position is set by hand in a small data file, not computed: `{ id: "reflexion", dx: -4, dy: -62, leader: "angled" }`.
- Where 2023 is crowded, the leader lines bend at chosen angles so each label reads in sequence. The result looks drawn, because it was placed.
