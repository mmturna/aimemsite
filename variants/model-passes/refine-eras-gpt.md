## Treatment A, vertical time-scaled

### Top 3 build or screenshot risks

1. **The 140px per year scale makes the story too tall.**  
   From 2014 to 2026, the axis alone is about 1,680px before headers, cards, and the 2026 work panel. A 1440px-wide screenshot will likely show only one or two eras, so the system may read as a cropped document rather than a complete timeline.

2. **The large 120px era numerals may look like accidental background noise.**  
   At 8% opacity, overlapping a 1px rule, the numerals could either disappear in compression or look like misaligned ghost text. In a still screenshot, viewers may not understand they are era markers unless the cards clearly anchor to them.

3. **The 2023 to 2024 split rule plus 2025 dashed rule may look like a rendering bug.**  
   A single timeline that splits, rejoins, then changes to dashed accent can be conceptually strong, but in a static frame it risks reading as broken CSS, especially if the overlap note is not close enough to the split.

### 3 specific fixes

1. **Compress vertical scale to 112px per year, with capped era padding.**  
   Use 112px per year from 2014 to 2026, producing a 1,344px time span. Keep each era card top padding at 24px and bottom padding at 32px. This makes a near-complete arc possible in one tall screenshot while preserving time scale.

2. **Strengthen the axis and era anchoring.**  
   Move the rule to x=144px, increase it from 1px to 2px, and place year ticks at 8px length every year. Set era numerals to 104px Arial Bold at 6% opacity, with their left edge at x=72px so they overlap the rule but do not dominate the content.

3. **Make the overlap and “now” states unmistakably intentional.**  
   Through 2023 to 2024, split the rule into two 2px lines separated by 14px. Put the note within 24px of the split, set in 12px uppercase, 0.04em tracking. For 2025 onward, use accent dashes of 8px stroke, 8px gap. Make the “now, 2026” rule 3px full width, with the work panel starting 32px below it.

---

## Treatment B, horizontal scroll-snap strip

### Top 3 build or screenshot risks

1. **It depends heavily on interaction, but the judge sees a still.**  
   The draggable overview, scroll-snap behavior, expandable panels, and peek mechanics are all live affordances. In a screenshot, the design may look like one isolated panel with cut-off neighbors rather than a complete timeline.

2. **The main strip may look sparse or empty.**  
   A 420px-tall strip with an axis at y=240 leaves a lot of vertical air. If there are only a few papers or products visible in the current panel, the screenshot could read as underpopulated, especially in Era 3 at 48vw.

3. **Hand-placed labels are fragile.**  
   Paper stems above the axis with manual labels can look great in a curated frame, but they are risky across five variable-width panels. At 1440px, labels can collide with ticks, titles, the overview band, or the neighboring panel peek.

### 3 specific fixes

1. **Default to a curated “presentation state,” not a neutral scroll state.**  
   Load the screenshot state with Era 4 active, counter reading “4 / 5,” and Era 5 peeking at 12vw. Set the main strip to 520px tall instead of 420px so stems and labels have enough room.

2. **Add static reading aids to the overview band.**  
   Keep the overview band at 96px, but add small labels at 2014, 2017, 2020, 2023, and now. Make the accent window rectangle 2px stroke with a 12% accent fill. This makes the total arc legible even if the main strip shows only one era.

3. **Constrain label placement with lanes.**  
   Put papers into three fixed lanes above the axis: y=72, y=116, and y=160. Stems run down to y=240. Projects sit at y=272, products at y=312. Set minimum label spacing to 96px and abbreviate labels after 24 characters. This reduces the chance that a screenshot looks messy or broken.

---

## Verdict

**Treatment A survives better as a static screenshot.** It has a more document-like structure, clearer hierarchy, and less dependence on interaction. Even if the viewer only sees part of the timeline, the vertical rule, year slots, era cards, overlap note, dashed future segment, and “now, 2026” rule can all read as intentional in a still.

**Treatment B is more experiential, but weaker as a screenshot-first artifact.** Its best qualities are panning, snapping, dragging, expanding, and revealing. Those do not translate cleanly into one still frame unless the screenshot is heavily staged.

The strongest single screenshot composition for Treatment B would be: overview band visible at top, accent window spanning late Era 4 into Era 5, main strip scrolled so the full-height “now” line sits around 65% of the viewport width, Era 5 expanded to 640px tall, the dashed fading axis visible to the right, the work panel immediately right of the now line, and a 10vw peek of Era 4 on the left. This frame would show the system’s best argument: historical continuity, present-tense uncertainty, and the author’s current work in one composed view.
