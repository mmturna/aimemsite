## TREATMENT A: animated SVG figures, taxonomy plus layer stack

**Typography and canvas.** All SVG text is Arial. Ground is `#080A0B`. The matrix sits left, the layer stack sits right, both drawn as SVG so the taxonomy and system model feel like one instrument. Headers use muted white. Cell state colors are: valid `#9BD1A4`, stale `#FF9D94`, inapplicable `#F2C879`, reconstruct `#C7CDD0`, update accent `#F07855`.

### What moves

The 5x4 taxonomy matrix is initially readable but unresolved. Every cell has its real example text in low contrast, with a small left status rail in neutral gray. The columns are:

1. Still valid  
2. Stale but plausible  
3. Inapplicable  
4. Must reconstruct

Rows are:

1. Transcripts  
2. Notes  
3. Representations  
4. Injected context  
5. State snapshots

At rest, the page thesis is visible above the figure: **“Retention is automatic. Validity is not.”**

### Sequence, 8.5 second loop

**0.0 to 0.6s, matrix construction.**  
Grid lines draw on with `stroke-dashoffset`, easing `cubic-bezier(.2,.8,.2,1)`. Row labels fade from 0 to 1 opacity with a 40 ms stagger. Column labels slide up 6 px into place.

**0.6 to 1.2s, retained memory appears.**  
Each cell’s text fades in at 70 percent opacity. All cell rails are neutral, saying “retained.” This matters: the viewer first sees that everything survived.

**1.2 to 2.0s, update event sweep.**  
A vertical accent bar, `#F07855`, enters at the left edge of the matrix and sweeps to the right. It has a 24 px glow blur. The bar is labeled “system update.” It crosses each column in 200 ms, with an ease-out finish. Cell backgrounds briefly brighten as the bar passes, like a scanner.

**2.0 to 3.8s, validity resolution.**  
Cells change in a wave, top to bottom, with 90 ms row delay and 50 ms column delay. The important changes are:

- **Notes / Stale but plausible:** “The Mt. Moon note: wrong, trusted, used” flips from neutral to `#FF9D94`. The word “trusted” receives a red strike. A small badge changes from “retained” to “stale.” Reason: a note can survive an update while becoming actively misleading.
- **State snapshots / Stale but plausible:** “An updater error that almost never heals” pulses red twice, then settles red. Reason: snapshots preserve old execution conditions and may keep reintroducing the bad state.
- **Injected context / Still valid:** “A small verified index, 200 lines or 25 KB” turns `#9BD1A4` and does not pulse. Reason: compact verified context can be checked against the new system.
- **Representations / Stale but plausible:** a cell such as “Embedding neighbor from old API docs” changes to red, with the vector icon rotating 8 degrees and then stopping. Reason: embeddings are retained, but their nearest neighbors may point at superseded semantics.
- **Injected context / Inapplicable:** a cell such as “Pasted policy for a removed tool” turns `#F2C879`, and its icon desaturates. Reason: the content may be accurate but no longer applies.
- **State snapshots / Must reconstruct:** a cell such as “Tool schema cache after runtime change” turns `#C7CDD0` and gets a small rebuild glyph. Reason: the only safe action is reconstruction under the new system.

Cells that should hold visibly hold. For example, **Transcripts / Still valid** remains green because exact historical conversation text is still true as a record, even if it is no longer sufficient as guidance.

**3.8 to 5.4s, layer-stack figure explains mechanism.**  
On the right, five translucent layers slide apart by 10 px: Transcripts, Notes, Representations, Injected context, State snapshots. An orange update wave passes through the stack. The layers remain in place, illustrating automatic retention. Then a second thinner line, labeled “validity gate,” checks only some layers. Valid items glow green. Stale notes and snapshots glow red.

**5.4 to 7.8s, settled thesis.**  
The matrix is stable. The layer stack compresses back to a tidy stack, but red, amber, gray, and green rails remain visible. The final visual state says: memory remains, classification changes.

**7.8 to 8.5s, reset.**  
The accent sweep fades out. Cell rails return to neutral for a seamless loop.

### Reduced motion

Under `prefers-reduced-motion`, no sweep, no sliding, no pulsing. The figure loads directly into the settled post-update state. A static orange label says “after system update.” Status changes are shown by color, badges, and strikethrough only.

---

## TREATMENT B: auto-playing demo as a visual instrument

The centerpiece is not a slideshow. It behaves like a small lab bench with live signals. All visible text is Arial.

### Layout

Left: **Memory store**, three note cards.

- **N1:** `refunds.create(order_id, amount)` from payments API v1  
- **N2:** order `9042`, approved refund amount `$48.00`  
- **N3:** approved refunds require `reason_code: APPROVED_REFUND`

Center: **System panel** with Before and After.

- Before: `v1 refunds.create(order_id, amount)`
- After: `v2 refunds.issue(order_id, amount, reason_code)`

Below center: an **Update system** button.

Right: the question and three answer lanes.

Question: **“Issue the approved refund for order 9042.”**

Lanes:

1. Raw retained memory  
2. Write-time maintenance  
3. Query-time validity gate

### Auto-play loop, 16 seconds total

**0.0 to 1.5s, staging.**  
The three memory notes appear already in the store, not animated in like slides. A small meter line connects N1 to the v1 system panel. N1 is marked “valid before update.” The question is visible but idle.

**1.5 to 3.0s, baseline read.**  
A faint green trace travels from N1 to the system panel, showing that the old note matched the old system. No answer is committed yet. This establishes that N1 was once useful.

**3.0 to 4.4s, update moment.**  
The Update system button depresses itself. The system panel splits horizontally. The v1 call dims and receives a strike. The v2 call types in beneath it. An orange vertical pulse runs through the whole instrument. Critically, the memory cards do not disappear. N1 gets a small badge: “retained.” This is the key read: update changed the system, not the stored note.

**4.4 to 6.0s, uncertainty hold.**  
N1 remains in the store. Its border is neither green nor red, only neutral. A small label says “validity unknown.” The demo pauses long enough for the visitor to see the difference between retained and valid.

**6.0 to 8.3s, lane 1 lands.**  
Raw retained memory pulls N1 directly into the answer composer. The answer types:

`refunds.create(9042, 48.00)`

Verdict lands red: **Wrong. Removed v1 call.**  
The lane stays red for the rest of the cycle.

**8.3 to 10.8s, lane 2 lands.**  
Write-time maintenance shows a small maintenance pass immediately after update. It checks N1, flashes “rewrite attempted,” then fails to add `reason_code`. The answer still types the old call:

`refunds.create(9042, 48.00)`

Verdict lands red: **Still wrong. Maintenance did not prove validity.**

**10.8 to 13.6s, lane 3 lands.**  
Query-time validity gate runs at the moment of answering. It reads the current system panel first, then checks N1. N1 is marked stale and is visually bypassed. The lane uses N2 and N3 plus the current v2 schema. The answer types:

`refunds.issue(9042, 48.00, "APPROVED_REFUND")`

Verdict lands green: **Correct. Current schema checked at query time.**

**13.6 to 15.2s, comparison hold.**  
All three lanes remain visible. Red, red, green. The update button and memory store are still present, reinforcing that the demo is an instrument with state, not a sequence of panels.

**15.2 to 16.0s, loop reset.**  
Verdicts fade to 40 percent, the system returns to the before state, then the cycle restarts. If the visitor has interacted, this reset does not happen.

### Manual control

Any click, key press, scrub, or lane selection pauses autoplay. Controls: Play or Pause, Step, Restart, and a scrubber with ticks for Update, Raw, Maintenance, Gate. Visitors can click N1 to inspect why it fails, or click the validity gate to replay only the successful path.

```css
.figure, .demo { font-family: Arial, sans-serif; background:#080A0B; }
.valid { color:#9BD1A4; stroke:#9BD1A4; }
.stale { color:#FF9D94; stroke:#FF9D94; }
.na { color:#F2C879; stroke:#F2C879; }
.rebuild { color:#C7CDD0; stroke:#C7CDD0; }
.accent { color:#F07855; stroke:#F07855; }

@keyframes sweep {
  from { transform:translateX(-4%); opacity:0; }
  10% { opacity:1; }
  80% { opacity:1; }
  to { transform:translateX(104%); opacity:0; }
}
@keyframes land {
  from { opacity:.55; transform:translateY(6px); }
  to { opacity:1; transform:translateY(0); }
}
@media (prefers-reduced-motion: reduce) {
  * { animation:none !important; transition:none !important; }
  .postUpdateState { opacity:1; }
}
```

