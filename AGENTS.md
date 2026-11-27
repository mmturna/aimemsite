# AGENTS.md - AI Memory Site (working title: What Memory Retains After the System Changes)

This repo is the source of truth for Mert Turna's AI memory research website.
Thesis: after an update, retention is automatic and validity is not.

## Files
- index.html - the site, single self-contained file, works offline. Canonical.
- RESEARCH.md - verified source base. Every factual claim on the site traces to it.
- NOTES.md - build log, defaults, open decisions.

## Hard rules
- Arial or plain sans-serif only.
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
