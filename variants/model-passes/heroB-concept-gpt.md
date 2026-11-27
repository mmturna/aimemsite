## Hero B: light editorial specification

Use a warm paper ground with black ink and one muted oxide accent. The hero should read as the first page of a research paper, not a launch section. Treat the first screen as front matter: title, author, date, status, abstract, epigraph, contents, and section entries.

**Ground and frame**

- Page background: `#F7F4EC`
- Hero paper surface: `#FFFEFA`
- Ink: `#111111`
- Secondary ink: `#5D5A54`
- Hairline rule: `#D9D3C7`
- Accent: `#8A3B2E`
- Font: Arial only
- Max hero width: `1180px`
- Outer padding: `40px 32px 56px`
- Paper padding: `34px 38px 42px`
- Border: `1px solid #D9D3C7`
- No shadow, no gradients, no decorative illustration

**Top running matter**

At the top of the paper block, set a thin running rule and a two-sided folio line:

Left: `MERT TURNA / AGENT MEMORY NOTES`  
Right: `NOVEMBER 2026 / P. 01`

Use `11px`, uppercase, `letter-spacing: .08em`, secondary ink. The rule below should be `1px`.

**Document header block**

Below the running matter, create a two-column header. Left column carries the research identity. Right column carries document metadata.

Title:

`What Memory Keeps After the System Changes`

Set it like a paper title: `48px`, `line-height: .98`, `font-weight: 700`, max width `760px`, letter spacing `-0.035em`. It should feel typeset, not shouted.

Metadata block on the right:

- Author: `Mert Turna`
- Date: `November 2026`
- Status: `Working draft`
- Written against: `Agent memory schema 4.2, runtime 2026.10.31`
- Rechecked: `2026.11.18, text retained, validity reopened`

This last pair is the subject-native detail. It demonstrates the page’s thesis inside the front matter: retention persists, validity is separately re-established.

**Epigraph**

Place the lede as a restrained anchoring quote under the title grid, not as a campaign line:

“An agent does not lose its memory when the system changes. It keeps the text, and the text stops being true.”

Use `22px`, `line-height: 1.35`, `font-weight: 400`, width `760px`. Add a `2px` accent rule above it, `64px` wide. The quote should sit in the main text column, with generous whitespace above.

**Abstract block**

Set the thesis sentence as a formal abstract block with a left rule:

Small caps label: `ABSTRACT`  
Text: `After an update, retention is automatic and validity is not.`

Use a `3px` left border in the accent color, `padding-left: 18px`, and `margin-top: 28px`. The label should be `11px`, uppercase, `letter-spacing: .12em`, `font-weight: 700`. The abstract text should be `19px`, `line-height: 1.45`.

**How this page is organised**

Below the abstract, add a table-of-contents strip. It should feel like a contents band from a white paper: compact, dotted leaders, page-like numbering.

Header: `HOW THIS PAGE IS ORGANISED`

Rows:

1. `The question` dotted leader `03`  
2. `The finding` dotted leader `05`  
3. `Start here` dotted leader `07`

The strip uses a top and bottom rule, `padding: 16px 0`, and two columns on desktop: label on the left, contents list on the right. Dotted leaders are created with a flexible dotted border or repeating dots.

**Three front-matter sections**

Below the TOC strip, place three equal columns. Each column has a small folio number, a section title, and two dense sentences.

01. **The question**  
`What does an agent keep when the surrounding system changes? This page separates stored text from the conditions that once made the text usable.`

02. **The finding**  
`Memory survives as a record before it survives as knowledge. Updates preserve strings, but they do not preserve the world those strings described.`

03. **Start here**  
`Read the cases as validity checks, not as recollections. Each example asks whether an old memory can still be used without being rewritten.`

Bottom right folio: `MT / MEMORY / 01`

```css
:root{
  --paper:#FFFEFA; --ground:#F7F4EC; --ink:#111111;
  --muted:#5D5A54; --rule:#D9D3C7; --accent:#8A3B2E;
}
*{box-sizing:border-box}
body{
  margin:0; background:var(--ground); color:var(--ink);
  font-family:Arial, Helvetica, sans-serif;
}
.hero{
  max-width:1180px; margin:0 auto; padding:40px 32px 56px;
}
.sheet{
  background:var(--paper); border:1px solid var(--rule);
  padding:34px 38px 42px;
}
.run{
  display:flex; justify-content:space-between; gap:24px;
  padding-bottom:12px; border-bottom:1px solid var(--rule);
  font-size:11px; line-height:1.2; letter-spacing:.08em;
  text-transform:uppercase; color:var(--muted);
}
.head{
  display:grid; grid-template-columns:minmax(0,1fr) 300px;
  gap:44px; padding-top:34px;
}
h1{
  margin:0; max-width:760px; font-size:48px; line-height:.98;
  letter-spacing:-.035em; font-weight:700;
}
.meta{
  border-left:1px solid var(--rule); padding-left:18px;
  font-size:12px; line-height:1.55; color:var(--muted);
}
.meta b{display:block; color:var(--ink); font-size:11px; letter-spacing:.09em; text-transform:uppercase}
.epigraph{
  max-width:760px; margin:42px 0 0; padding-top:18px;
  border-top:2px solid var(--accent);
  font-size:22px; line-height:1.35; color:var(--ink);
}
.abstract{
  max-width:820px; margin-top:28px; padding-left:18px;
  border-left:3px solid var(--accent);
}
.label{
  display:block; margin-bottom:8px; font-size:11px; line-height:1;
  letter-spacing:.12em; text-transform:uppercase; font-weight:700;
}
.abstract p{margin:0; font-size:19px; line-height:1.45}
.toc{
  display:grid; grid-template-columns:260px 1fr; gap:28px;
  margin-top:38px; padding:16px 0;
  border-top:1px solid var(--rule); border-bottom:1px solid var(--rule);
}
.toc-title{font-size:11px; letter-spacing:.12em; text-transform:uppercase; font-weight:700}
.toc-row{display:flex; align-items:baseline; gap:10px; font-size:14px; line-height:1.7}
.dots{flex:1; border-bottom:1px dotted #9D968A; transform:translateY(-4px)}
.sections{
  display:grid; grid-template-columns:repeat(3,1fr); gap:28px;
  margin-top:30px;
}
.card{border-top:1px solid var(--rule); padding-top:14px}
.num{color:var(--accent); font-size:12px; font-weight:700; letter-spacing:.1em}
.card h2{margin:10px 0 8px; font-size:20px; line-height:1.15}
.card p{margin:0; font-size:14px; line-height:1.55; color:var(--muted)}
.foot{
  margin-top:34px; padding-top:12px; border-top:1px solid var(--rule);
  text-align:right; font-size:11px; letter-spacing:.08em; color:var(--muted);
}
@media(max-width:760px){
  .sheet{padding:26px 22px 32px}
  .run,.head,.toc,.sections{display:block}
  h1{font-size:38px}
  .meta{margin-top:24px}
  .toc-row{margin-top:6px}
  .card{margin-top:22px}
}
```
