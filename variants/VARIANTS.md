# A/B variants for Mert's pick

Built Nov 26, 2026, after the design/overhaul page was rejected as "too ai, not enough detail/effort". Three pairs, each a standalone mockup page with real copy and real data from the current site, screenshotted at 1440px wide with the headless Chromium tooling. Nothing here touches index.html, any branch, or the Space. Mert picks first; mixing across pairs is allowed and noted where the models suggested it.

Files: variant HTML in this folder, screenshots in `shots/`, the raw model passes in `model-passes/`, the capture script at `shots/capture.js`.

## How the paid models were used

Eight calls across the two frontier models, in three rounds: a diagnosis round, a concept round, and a cross-critique round where each model reviewed the other's concepts and the build followed the critiques, not just the concepts.

- Round 0, diagnosis: Claude Opus 5.5 on why the overhaul reads as AI-generated. Its core charge: nothing in the design came from the subject; the palette was borrowed, the kit (sticky header, progress bar, scrollspy TOC, outlined chips) is the default editorial template, and the page argues state changes over time while presenting itself as timeless. Its moves (validity grammar, accent reserved for invalidation, the page carrying its own version and recheck stamps, ledger instead of cards, time-scaled spine) are distributed across all six variants.
- Round 1, concepts: GPT-5.5 designed Hero A, Hero B, and both animation treatments. Claude Opus 5.5 designed both era treatments.
- Round 2, cross-critique: Claude Opus 5.5 refined the animation spec and both heroes; GPT-5.5 stress-tested the era treatments for screenshot legibility. Specific critique points changed the builds, listed per pair below.

Two model errors were caught and corrected in build, not shipped: GPT's Hero B concept rewrote The question / The finding / Start here in its own words (the build restores the page's real copy verbatim), and GPT's animation concept invented demo data (a $48.00 amount, a reason code "APPROVED_REFUND", different note contents). The build uses the site's actual Scenario 1 data exactly, as the Anthropic refinement pass insisted.

## Spend log

All calls billed to Mert's own API accounts through the custom.openai and custom.anthropic connectors. Token counts are the usage figures the APIs returned; prices are whatever the accounts' current rates are, not estimated here.

| # | Model | Purpose | In | Out |
|---|-------|---------|----|----|
| 1 | claude-opus-5-5 | Diagnosis: why the overhaul reads as AI | 790 | 3,499 |
| 2 | gpt-5.5 | Hero A concept | 368 | 3,298 |
| 3 | gpt-5.5 | Hero B concept | 409 | 2,436 |
| 4 | claude-opus-5-5 | Era treatments A and B concepts | 1,042 | 3,899 |
| 5 | gpt-5.5 | Animation treatments A and B concepts | 537 | 3,824 |
| 6 | claude-opus-5-5 | Animation refinement, build timing tables | 877 | 3,373 |
| 7 | gpt-5.5 | Era treatments screenshot stress test | 538 | 1,763 |
| 8 | claude-opus-5-5 | Hero refinement, gimmick and costume audit | 829 | 2,748 |

Totals: Anthropic 3,538 in / 13,519 out. OpenAI 1,852 in / 11,321 out. Prompts and full outputs are saved in `model-passes/`.

## Pair 1 · Hero

### A · Dark steel, refined — `hero-a-dark-steel.html` / `shots/hero-a-dark-steel.png`

What it is: the overhaul's dark register, evolved rather than replaced. Flat #080A0B ground (the concept's grain and radial lift were cut on the Anthropic refinement: grain on near-black is a template signature and banding shows in screenshots). Two-tone title at 88px: line 1 bright, line 2 quieter, with a 12ch witness rule above the second line. The header itself carries a version stamp: "Page v4 · Written against system v12 · Running on v13". Beside the byline, a quiet metadata block stolen from Hero B on the refinement's advice: Written against / Rechecked ("text retained, validity reopened") / Status labels. The hero's one motion is the memory state line under the metadata: a retained note ("To refund an order, call refunds.create(order_id, amount).") sits between hairlines while the system flips v12 to v13 once, about 2.6 seconds in, and the status settles on "stale" in the accent and holds. No loop, no green: the refinement killed the loop, the green "valid", and the 2px drift, because a screenshot catching "valid" states the opposite of the thesis. The screenshot therefore always shows the settled stale state. The word "Keeps" ghost layer from the GPT concept was cut entirely: at display size it reads as a font bug. The trio below is printed columns with 01 / 02 / 03 indices and vertical rules, no boxes.

Model contribution: GPT-5.5 concept and CSS sketch; Claude Opus 5.5 refinement removed three of its five devices and added the metadata block. The build follows the refinement.

### B · Light editorial — `hero-b-light-editorial.html` / `shots/hero-b-light-editorial.png`

What it is: the Robotics white paper register. One warm paper ground (#F6F3EC), no bordered sheet (the refinement called the sheet-on-paper a screen pretending to hold a document, so the build uses one ground and real margins). Running head with true information only: author and subject left, "November 2026 · Version 4 · Rechecked Nov 26, 2026" right; the concept's "P. 01" folio was deleted as costume, since a web page has no page one. Title set as a paper title: Arial Bold with the second half in regular weight. Right metadata column: Author, Date, Status, Written against (Payments API v1, policy set of Nov 10), Running on (v2, Nov 25), Rechecked, and the state line stolen from Hero A, rendered static: "Retained text: Unchanged · Status: Stale" with Stale in the oxide accent (#8A3B2E). The lede is a plain lede (the concept's epigraph treatment was cut: an epigraph quotes someone else; the author's own lede in that slot is cosplay). The thesis sits in a formal ABSTRACT block with a 3px accent rule, the one formal device the refinement said was earned. Contents strip uses dotted leaders, but they connect section titles to real descriptors (toy illustration, definition, survey, framework, "unpublished ms.", labels), not to invented page numbers. The three front-matter sections carry the page's real copy. Footer is a version stamp, not a folio.

Model contribution: GPT-5.5 concept and CSS; Claude Opus 5.5 refinement removed the folio, the epigraph, and the sheet; the build restores real copy where the concept had rewritten it.

### Verdict, Pair 1

B, and not close, for the page as it actually exists. Both models converged on this independently: the refinement's one-screenshot test gives B the title, the thesis, the version metadata, and the contents in a single frame, all legible at thumbnail size, while A's strongest device only exists over time. B also answers the "too AI" charge structurally: its specificity is information (versions, recheck dates, status), not styling. A is the better mood and the safer evolution if Mert wants to keep the dark identity the reference site set; its settled state line is genuinely good and B already steals it in static form. My recommendation: B as the hero, with A's state line kept exactly as B renders it. If the dark register is non-negotiable, A is buildable as-is and its screenshot is honest.

## Pair 2 · Era timeline

### A · Vertical, time-scaled — `eras-a-vertical.html` / `shots/eras-a-vertical.png` (full page)

What it is: one continuous 2px spine at the left, year ticks at 2014, 2020, 2023, 2023, 2025, ghost era numerals at 104px and 7% opacity anchored to the spine, era titles and "what changed" prose right of it, and the three defining columns (Papers 5fr, Projects 3fr, Products 3fr) unboxed under each era. Spacing follows the GPT refinement's compression (112px per year rather than 140) so the arc nearly fits one tall capture. The hand-made details survived build: between Eras 3 and 4 the spine splits into two parallel lines with the note "Eras 3 and 4 overlap here. The spine splits rather than pretend they tile." From Era 5 the spine turns dashed accent. A 3px accent rule labeled "Now · 2026" crosses the page, the "This page's work, with its labels on" panel sits under it with all four status labels in the same accent outline (none green, none red, per the concept: none of the four is a success state), and below the panel the dashed spine continues and fades to nothing. Era 1 states its gap honestly: products "None defining", projects carry a "Category" tag. The screenshot is the full page, because this treatment is a document.

Model contribution: Claude Opus 5.5 concept (spine, split, dashed present, label discipline); GPT-5.5 stress test set the scale compression and tick strengthening.

### B · Horizontal scroll-snap strip — `eras-b-horizontal.html` / `shots/eras-b-horizontal.png`

What it is: a 96px overview band showing the whole 2014 to now arc with era bands, years, and an accent window marking what the strip below is showing; then the strip itself: five scroll-snap panels of varying width (Era 4 widest at 82vw, Era 5 at 94vw), each with its own drawn axis. Papers stand as stems above the axis in fixed lanes, projects sit below it, products land as filled accent squares, so density and consumer arrival read before any text does: Era 3's three 2023 papers crowd, Era 4's five spread. Clicking an era title expands its Papers / Projects / Products lists (one open at a time); arrow keys pan; a counter reads "5 / 5". Era 5 has no closing tick: the axis turns dashed accent at the full-height NOW line and fades rightward under the words "the axis does not close", and the work panel with its four labels sits in the expanded area. The screenshot is the staged presentation state the GPT stress test prescribed: Era 5 open and in frame, a sliver of Era 4 at the left edge, the overview window spanning Eras 4 and 5. Three label collisions found in the first capture (overview year against wrapped titles, the Forgetting label against the Anthropic label, the PAPERS lane label) were fixed and recaptured.

Model contribution: Claude Opus 5.5 concept (lanes, overview window, unclosed axis, hand-placed labels); GPT-5.5 stress test prescribed the presentation state and the lane discipline that made it screenshot-safe.

### Verdict, Pair 2

A for the page, B for a presentation. GPT's stress test called this correctly and my captures confirm it: A survives being judged from a still because every device (spine, split, dashes, now rule, fading tail) is legible without interaction, and its full-page screenshot reads as one argued document. B is the more original object and the better five minutes live, but its screenshot only works staged, and even staged, most of the arc is off-frame; the overview band ends up doing the communicating. If Mert wants the eras to be the page's signature visual moment rather than its spine, B is the risk worth taking. My recommendation: A on the page; keep B's overview band as a candidate mini-map above A's spine, which neither model suggested and the builds show would fit.

## Pair 3 · Animation and visual richness

### A · Animated figures — `anim-a-animated-figure.html` / `shots/anim-a-animated-figure.png`

What moves: the real Figure 2 taxonomy matrix (the site's own 5 by 4 SVG, same geometry, same cell texts) runs a 10.2 second cycle. Cells fade in neutral and unclassified ("retained"), a phase strip under the figure tracks the four beats (Retained, The update, Resolution, Settled), an accent bar labeled "system update" sweeps the matrix in 0.8 seconds, and then cells resolve row by row into their column states: color fill, colored border, and the state as a word (VALID, STALE, INAPPLICABLE, RECONSTRUCT) in every cell, so color is never the only signal. Two cells carry extra marks: in Notes / Stale the word "trusted" is struck through as the cell resolves, and State snapshots / Stale gets a doubled border. The settled state then holds for most of the cycle before a quiet reset. The layer stack figure beside it is deliberately static, its rails carrying each layer's worst case; the Anthropic refinement cut the concept's second animation (stack separating and recompressing) as competition for attention. Under prefers-reduced-motion the figure loads settled. The screenshot is the settled state, captured via the page's `?still` hook, and it is the state any late reader sees. Motion verified live in Chromium: sweep bar at 0.9 opacity mid-pass, all 20 state badges present after resolution.

Model contribution: GPT-5.5 concept (sweep, resolution wave, cell call-outs); Claude Opus 5.5 refinement made the settled matrix the resting state, killed the pulse and the layer-stack animation, and specified the end state cell by cell.

### B · Auto-playing demo — `anim-b-autoplay-demo.html` / `shots/anim-b-autoplay-demo.png`

What moves: the site's Scenario 1 demo as a bench instrument on a 16 second timeline that is a pure function of time (no chained timers, so pause, step, and scrub cannot desync). Staging (notes N1 to N3, the v1 system, the question), a baseline beat where N1 is shown matched to the system it was written against, then at 2.5s an accent banner drops: "SYSTEM UPDATE · payments API v2 deployed · memory store untouched". The v1 call is struck and tagged "v1 removed"; the v2 call fades in whole (no character typing, which the refinement flagged as reflow jitter) with "reason_code required" tagged. N1 gets a "VALIDITY UNKNOWN" badge; its text does not change. Then the three lanes land in sequence: Raw (refunds.create, verdict "Wrong · method removed"), Write-time (refunds.issue with an empty dashed reason_code slot where the missing field belongs, verdict "Still wrong · reason_code missing"), Gate (gate flags printed first: N1 stale, N2 kept, N3 supplies the duplicate charge; then the full call with reason_code: duplicate_charge, verdict "Correct · checked at query time"). Verdicts carry glyphs and reasons, not color alone: the two reds are distinguishable at a glance because the write-time lane's empty slot sits directly above the gate lane's filled one. From 9.4s to 14.6s nothing moves; the screenshot is captured at 11.5s inside that hold, via the `?still=11500` hook, and shows the finished comparison. Controls: pause, restart, and a scrubber with phase ticks (Update, Raw, Write-time, Gate, Hold); any pointer interaction pauses autoplay. All data is the site's real scenario verbatim; the concept's invented amounts and codes were removed. Motion verified live: clock advancing, lanes landing in sequence, banner and badges on schedule.

Model contribution: GPT-5.5 concept (bench staging, lane sequence, manual control); Claude Opus 5.5 refinement supplied the revised timing table, the static hold window, the empty-slot device, and the data correction.

### Verdict, Pair 3

B, clearly, as the page's centerpiece; A as its figure treatment. They are not really substitutes: B animates the argument, A animates a reference graphic. B's hold frame is the single strongest screenshot in this whole set: it shows the update, the untouched store, and all three verdicts at once, and it makes a visitor stop scrolling. Its risk is real but bounded: autoplay that annoys, mitigated by the long still hold and instant manual takeover. A is safe, legible, and worth adopting regardless of the pair decision, because Figure 2 is currently static on the page and the resolved-state treatment adds the state words the figure needed anyway. My recommendation: B for the demo slot, A's settled-state design (badges, strike, doubled border) applied to Figure 2 with its sweep kept. If only one survives, B.

## Notes for whoever builds the winner

- Every variant is Arial only, zero em or en dashes (grep verified), and all accuracy labels are carried verbatim: Paper 2 unpublished revised manuscript, CORVUS bounded null, Run 1 gate failed, Jev pinned with no results, the demo labeled a toy illustration.
- Both Pair 3 pages expose a `?still` URL hook that freezes the settled or hold frame. It exists for screenshots and is harmless to ship, but it should probably come out in production.
- The variants are mockups of single sections, not whole pages: Pair 1 shows the hero and trio only, Pair 2 the eras part only, Pair 3 the figure or demo only. Assembly into index.html is a separate, later job, after Mert picks.
