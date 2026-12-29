# AGENTS.md - AI Memory Site (working title: What Memory Retains After the System Changes)

This repo is the source of truth for Mert Turna's AI memory research website.
Thesis: after an update, retention is automatic and validity is not.

## Files
- index.html - the site, single self-contained file, works offline. Canonical.
- RESEARCH.md - verified source base. Every factual claim on the site traces to it.
- NOTES.md - build log, defaults, open decisions.

## Hard rules
- Keep Arial or plain sans serif in the article. The cover uses the serif and technical labels specified below.
- No em dashes and no en dashes anywhere in site copy.
- No hype, no marketing language. Plain, dry, research tone.
- Draft only. Do not publish, share, or deploy without Mert's explicit word.
- Accuracy labels are load bearing, do not soften them:
  - Paper 2 is an unpublished revised manuscript. No arXiv ID exists. TMLR is a target only.
  - Paper 2 numbers are exploratory (0.81 vs 0.44 on 24 exposed templates, confounds labeled). No confirmatory result exists. Query time was not validly measured.
  - CORVUS is a bounded null, not equivalence.
  - Post-training Run 1 failed its predeclared gate (legs 1 and 3 fail, leg 2 passes exactly).
  - Anthropic numbers are Anthropic's own, from "The components of agent memory" (Nov 6, 2026).
  - The Riley tweet (Nov 17, 2026) is about Spaceship by Chuanqi Sun, not about memory. Verified via search index; direct X read was blocked.
  - All demos are toy illustrations. Never present toy output as measured results.
- Quote at most 50 words from any one copyrighted source, total. Paraphrase otherwise.
- Every new factual claim needs a primary source added to RESEARCH.md first.

## Working with Codex / external agents
- Design work: branch `design/<name>`, change index.html only, keep RESEARCH.md claims untouched.
- Research work: branch `research/<name>`, change RESEARCH.md only, add primary source URLs per claim, mark verified vs unverified plainly.
- Lieutenant reviews and merges. Do not merge your own branch.

## Visual direction for design work

Apply to the cover of the single-file reader. Keep plain sans serif for article text. Preserve all research labels, sources, offline access and review gates.

Before designing, open the [reference plates](https://www.mertturna.com/atlas/studies/) and compare [desktop](https://www.mertturna.com/atlas/studies/corps.jpg) with [phone](https://www.mertturna.com/atlas/studies/memoire-phone.jpg). The private Visual Language collection has the full source register and examples. These rules also work offline.

- Set one credited, found subject in black ink on generous white. No generated or redrawn art. Start with anatomical engravings, Haeckel specimens or mechanical plates. Retain the source, artist, rights and any required credit.
- Use short, esoteric philosophical titles such as *Corps sans organes*, *Dark precursor* or *Mémoire pure* on expressive covers. Do not use a personal name as the graphic. Set upright, very wide Bodoni Moda 700 capitals across the image, tiny IBM Plex Mono labels at the edges, no cursive. Keep copy sparse. Put details and credits one action away.
- Use Giger, the first selected BLAME! view (a tiny figure among conduits, volume 6) and Doré for **backgrounds only**. Piranesi, John Martin, Boullée, Haeckel and Redon are approved. Use licensed or public-domain images. Keep publisher previews private. Show numbered examples for approval before adding influences.
- Preserve plain language and readable type in tasks, body copy and data. Check phone and desktop layouts, keyboard use, contrast and reduced motion. Follow this project's review and release process.
