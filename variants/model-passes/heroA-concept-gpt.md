## Hero A: refined dark steel

Keep the page in the same dark steel register, but make it feel authored rather than assembled. The hero should read like a research folio: restrained, precise, with one small typographic system that demonstrates the page’s subject.

### Structure

Use a centered editorial grid with a maximum width of `1180px`. The hero has generous vertical space but not a landing page scale: `padding-top: clamp(72px, 10vw, 132px)` and `padding-bottom: clamp(44px, 7vw, 88px)`. The content sits on a 12 column grid with `24px` gutters. The main title spans columns `1 / 10`; the metadata and live memory element sit beneath it, aligned to the same left edge.

Background remains dark steel, but not flat. Use `#080A0B` as the base, with a very soft radial lift at the upper right in `rgba(64, 78, 84, .18)` and a low horizontal paper grain using a repeating linear gradient at `rgba(255,255,255,.018)`. The effect should be visible only on good screens.

### Typography

Use Arial throughout. The distinction comes from spacing, weight, and alignment rather than font novelty.

Kicker: `13px`, uppercase, `letter-spacing: .13em`, color `#8D989D`. Place it `28px` above the title. It should feel like a catalogue label.

Title: force the title into two lines:

1. `What Memory Keeps`
2. `After the System Changes`

Set the h1 at `clamp(46px, 7.1vw, 86px)`, `font-weight: 400`, `line-height: .92`, `letter-spacing: -.055em`. The first line is bright ink `#EEF2F3`. The second line is slightly quieter `#BFC8CC`, shifted left by `-0.015em` to correct the visual rag. Add a thin witness rule above the second line: `1px`, `#334047`, starting at the left edge and ending at `12ch`. It makes the line break intentional, like an annotation boundary.

Give the word “Keeps” a retained-text treatment: no underline, no color pop, but a faint duplicate layer behind it, offset `2px` down and `1px` right in `rgba(238,242,243,.16)`. This is not animated. It implies persistence without making the title decorative.

Lede: place below the byline, max width `680px`, `21px`, `line-height: 1.48`, color `#CDD4D7`. The lede should not be centered. It should sit like a note in the grid.

Byline: `14px`, `line-height: 1.5`, color `#9BA6AA`. Use commas as provided: “Mert Turna, November 2026, Working draft, not published”. Put it `22px` below the title and `26px` above the lede.

### Subject-native motion

Add a small live element between the byline and lede, aligned left, called the memory state line. It shows retained text becoming stale after a system update.

Visual content:

`retained text: "approval required before action"   system: v12 -> v13   status: valid -> stale`

The retained text never moves. The system version changes every `7200ms`. The status shifts from `valid` to `stale` with a soft color change from `#A8C7B1` to `#F07855`, and the stale word drifts `2px` below the baseline over `900ms`. This is the only motion in the hero. It should be quiet enough that it reads as an instrument, not a banner.

Timing: total loop `7200ms`. Delay before change `3200ms`. Version crossfade `420ms`. Status drift `900ms`. Easing `cubic-bezier(.2, .7, .2, 1)`. Keep `aria-live="off"` so screen readers are not interrupted. For `prefers-reduced-motion`, freeze the element in the final state: `system: v13`, `status: stale`.

### Color system

Base: `#080A0B`  
Raised steel: `#0C1012`  
Ink: `#C7CDD0`  
Bright ink: `#EEF2F3`  
Muted ink: `#8D989D`  
Rules: `#273035`  
Strong rules: `#3A464C`  
Accent, stale: `#F07855`  
Valid green: `#A8C7B1`  
Selection wash: `rgba(240,120,85,.18)`

### Three-column block

Below the hero, restyle “The question / The finding / Start here” as printed columns, not cards.

Use the same `1180px` grid. Add a full-width top rule `1px #3A464C`, then place the three columns beneath it with `padding-top: 22px`. Columns are separated by vertical rules, not boxes. Each column has a small index number at top left: `01`, `02`, `03`, `12px`, `letter-spacing: .12em`, color `#687378`. The label sits beside it in uppercase `13px`, `letter-spacing: .11em`, color `#EEF2F3`.

Body copy is `17px`, `line-height: 1.55`, color `#B8C0C4`, max width `28ch`. Use `padding-right: 34px`; the second and third columns get `padding-left: 34px`. On mobile, stack the columns with horizontal rules between them.

```css
:root{
  --bg:#080A0B; --panel:#0C1012; --ink:#C7CDD0; --bright:#EEF2F3;
  --muted:#8D989D; --rule:#273035; --rule2:#3A464C;
  --accent:#F07855; --valid:#A8C7B1;
  --ease:cubic-bezier(.2,.7,.2,1);
}
.hero{
  font-family:Arial,sans-serif; color:var(--ink); background:
  radial-gradient(circle at 82% 8%,rgba(64,78,84,.18),transparent 34rem),
  repeating-linear-gradient(0deg,rgba(255,255,255,.018) 0 1px,transparent 1px 5px),
  var(--bg);
  padding:clamp(72px,10vw,132px) 24px clamp(44px,7vw,88px);
}
.hero__inner{max-width:1180px;margin:auto;display:grid;grid-template-columns:repeat(12,1fr);gap:24px}
.kicker{grid-column:1/10;font-size:13px;letter-spacing:.13em;text-transform:uppercase;color:var(--muted);margin:0 0 28px}
h1{grid-column:1/11;margin:0;font-size:clamp(46px,7.1vw,86px);line-height:.92;font-weight:400;letter-spacing:-.055em}
h1 span{display:block}
.title1{color:var(--bright)}
.title2{color:#BFC8CC;position:relative;transform:translateX(-.015em);padding-top:18px}
.title2:before{content:"";position:absolute;left:0;top:6px;width:12ch;height:1px;background:var(--rule2)}
.keep{position:relative;display:inline-block}
.keep:after{content:"Keeps";position:absolute;left:1px;top:2px;color:rgba(238,242,243,.16);z-index:-1}
.byline{grid-column:1/8;margin:22px 0 14px;font-size:14px;line-height:1.5;color:#9BA6AA}
.state{grid-column:1/9;font-size:13px;line-height:1.4;color:#94A0A5;margin-bottom:26px;font-variant-numeric:tabular-nums}
.state b{font-weight:400;color:#D8DEE1}
.version,.status{display:inline-block}
.version:after{content:"v12";animation:ver 7200ms var(--ease) infinite}
.status:after{content:"valid";color:var(--valid);animation:stale 7200ms var(--ease) infinite}
.lede{grid-column:1/8;max-width:680px;margin:0;font-size:21px;line-height:1.48;color:#CDD4D7}
.trio{font-family:Arial,sans-serif;background:var(--bg);color:var(--ink);padding:0 24px 80px}
.trio__inner{max-width:1180px;margin:auto;display:grid;grid-template-columns:repeat(3,1fr);border-top:1px solid var(--rule2)}
.col{padding:22px 34px 0 0;border-right:1px solid var(--rule)}
.col+.col{padding-left:34px}
.col:last-child{border-right:0}
.col__head{display:flex;gap:14px;margin-bottom:18px;text-transform:uppercase;font-size:13px;letter-spacing:.11em;color:var(--bright)}
.col__num{font-size:12px;letter-spacing:.12em;color:#687378}
.col p{max-width:28ch;margin:0;font-size:17px;line-height:1.55;color:#B8C0C4}
@keyframes ver{0%,44%{content:"v12"}52%,100%{content:"v13"}}
@keyframes stale{0%,44%{content:"valid";color:var(--valid);transform:translateY(0)}
56%,100%{content:"stale";color:var(--accent);transform:translateY(2px)}}
@media (prefers-reduced-motion:reduce){
  .version:after{content:"v13";animation:none}.status:after{content:"stale";color:var(--accent);animation:none}
}
@media (max-width:760px){
  .hero__inner{display:block}.lede{font-size:19px}
  .trio__inner{display:block}.col,.col+.col{border-right:0;border-bottom:1px solid var(--rule);padding:22px 0}
}
```
