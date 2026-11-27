# Review: Refund Demo Animation Spec

## 1. What will fail or look cheap when built naively

**Data violation in Treatment B.** The middle lane is labeled "maintenance." The scenario calls it the Write-time answer. Each lane must also show the exact call text:

- Raw: `refunds.create(9042, duplicate amount)`
- Write-time: `refunds.issue(9042, duplicate amount)`
- Gate: `refunds.issue(9042, duplicate amount, reason_code: duplicate_charge)`

No amounts and no other codes may appear. Placeholder dollar figures in the mock are the likely way this breaks in build.

**Screenshot lands mid-sequence.** With sequential lanes in a 16s loop, a frame at 11 to 13s probably catches the Gate lane still easing in, or the comparison hold already fading. The deliverable still frame becomes a blur.

**Two reds that read as one.** "Wrong" and "Still wrong" both render red, so the viewer cannot tell why the Write-time lane failed. The missing `reason_code` must be visible as an empty, outlined slot. Red and green alone also fail for colorblind viewers, so each verdict needs a text label and a glyph.

**The fake self-press looks staged.** A button pressing itself reads as a ghost cursor. Typing v2 in character by character reflows the line and jitters neighboring elements unless widths are reserved in monospace.

**The timeline must be a pure function of t.** If it is built with chained setTimeouts, the scrubber and step controls desync, and "pause on any interaction" freezes at half-opacity frames. Hovering to take a screenshot then captures a transition.

**Treatment A spends most of its cycle unresolved.** Neutral "retained" cells look like a loading skeleton. The twice-pulsing State snapshots cell can be caught at 40% opacity. The sweep bar, the wave, and the layer stack figure compete for attention. Stroke-dasharray grid draw-in also shimmers on non-integer pixel widths.

**No reduced-motion path.** Under `prefers-reduced-motion`, both treatments should jump straight to their settled frame.

## 2. Treatment B revised timing (16.0s cycle)

| Phase | Start | End | Content |
|---|---|---|---|
| Staging | 0.0 | 1.0 | N1, N2, N3, the question, and the v1 schema `refunds.create(order_id, amount)` |
| Baseline trace | 1.0 | 2.5 | N1 highlights, then links to v1 |
| Update event | 2.5 | 3.0 | "System update: v2" banner drops in. No fake cursor. |
| Schema swap | 3.0 | 4.2 | v1 struck with "removed." `refunds.issue(order_id, amount, reason_code)` fades in whole, "reason_code required" tagged. |
| Validity flag | 4.2 | 5.0 | N1 tagged "validity unknown." N2 and N3 unchanged. |
| Raw lane | 5.0 | 6.2 | create call, verdict Wrong (red, ✕, "method removed") |
| Write-time lane | 6.2 | 7.4 | issue call with an empty dashed reason_code slot, verdict Still wrong (red, ✕, "reason_code missing") |
| Gate lane | 7.4 | 8.6 | full issue call with reason_code: duplicate_charge, verdict Correct (green, ✓) |
| Settle | 8.6 | 9.4 | Final easing completes. All opacity reaches 1.0. |
| **Static hold** | **9.4** | **14.6** | **Nothing moves** |
| Clear | 14.6 | 15.4 | Lanes fade out |
| Reset | 15.4 | 16.0 | Return to staging |

**What holds at 11 to 13s:**
- The three notes are visible, with N1 marked "validity unknown."
- v1 is struck, and v2 shows "reason_code required."
- All three lanes are stacked at full opacity with exact call text, verdict word, and glyph.
- The Write-time lane's empty dashed slot sits directly above the Gate lane's filled `reason_code: duplicate_charge`, so the difference reads at a glance.

Paused, stepped, and reduced-motion states all snap to the nearest phase boundary, never to a mid-tween frame.

## 3. Treatment A: the single change

**Make the resolved matrix the resting state.** Play the build once, settle by 3.5s, and hold. If it must loop, hold the settled state from 3.5s to 8.0s and reset only in the last 0.5s. Drop the layer stack animation; show it static and compressed. Remove the sweep bar after it passes.

**Settled end-state for every cell:**
- **Opacity and stroke.** All 20 cells at 100% opacity with a 1px solid border on whole-pixel coordinates.
- **Fill.** Each cell uses its column's validity color fill.
- **Label.** Each cell shows its validity word as text (for example "Valid" or "Stale"), so color is never the only signal.
- **No neutral cells.** No cell remains in neutral "retained" gray.
- **Notes / Stale.** Stale fill, with "trusted" carrying a persistent static strikethrough.
- **State snapshots / Stale.** Stale fill, static, no pulse residue and no glow.
- **Injected context / Valid.** Valid green, labeled "Valid."
- **Contrast.** Text contrast of at least 4.5:1 on every fill.

A screenshot taken at any moment after 3.5s should show this exact frame.
