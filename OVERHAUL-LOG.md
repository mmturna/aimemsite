# Overhaul log: design/overhaul

Mandate (Mert, Nov 25, 2026): the v4 site "blows". Long-running visual and testing overhaul modeled on runbeforeyouwalk, plus a structural change: reorganize the historical spine as ERAS, each with defining papers, projects, and products. Draft only. Nothing published or shared.

## Reference findings: runbeforeyouwalk.com (fetched live Nov 26, 2026)

Files studied: landing HTML, /research/ HTML, revision/styles.css, site/site.css, site/article.css, hero/hero.css.

Design tokens (dark steel theme, site.css override layer):
- Paper #080A0B, ink #C7CDD0, bright #E0E5E7, muted #8D969C, accent #F07855 (orange), line rgba(199,205,208,.2), link #A7B9F0, surface #101416.
- Font: "General Sans" (Fontshare) with Arial fallback. Our repo rule is Arial or plain sans-serif only, so the overhaul keeps Arial and takes the reference's scale, spacing, color, and structure instead of its typeface.
- Page: max-width 1680px, padding-inline 64px (32px at 1100, 20px at 720).
- Landing h1: 72px, weight 400, line-height 76px, letter-spacing -3.3px, lines as block spans.
- h2: 30px/38px, weight 400, letter-spacing -.9px. Headlines are regular weight; hierarchy comes from scale and space, not boldness.

Article system (article.css), the closer analog to this page:
- Sticky reading header, max-width 1312px, min-height 88px, 13px links.
- Reading layout: grid 192px sticky TOC + minmax(0, 700px) essay, gap 100px, max-width 992px, margin 64px auto.
- TOC links: 12px, muted, 9px vertical padding, left 1px bar in accent for the current section (scrollspy via aria-current).
- Essay h1: clamp(44px, 4.3vw, 62px), weight 400, line-height 1.08, letter-spacing -.035em, text-wrap balance, bright.
- Deck: 24px, line-height 1.4, max-width 580px. Authors line: 13px muted.
- Body: 18px, line-height 1.78, letter-spacing -.12px. Paragraphs margin-bottom 27px, text-wrap pretty.
- h2 in body: 31px, margin-top 84px, weight 400, bright. h3: 23px, margin-top 44px.
- Links: #A7B9F0, underline with line-colored decoration, offset 4px.
- Strong: weight 550, bright color.
- Blockquote: 22px, line-height 1.6, border-left 1px solid accent, bright, no background; cite 13px muted.
- Figure: margin 40px 0; figcaption 13px muted, line-height 1.65.
- Note/aside: 14px muted, border-left 1px solid line, padding-left 20px.
- Reading progress: 1px accent bar fixed at top, scaleX by scroll.
- Contents tiles on landing: numbered with CSS counters (decimal-leading-zero, 11px muted, accent on hover), hairline rules, hover lift 2px.
- Chapter bars: flex rows with 1px border-block hairlines, title bright clamp(18px, 2vw, 24px).
- Footer: hairline top border, 13px muted, margin-top 72px.
- Mobile (800px): layout becomes one column max-width 660px, TOC becomes a 2-column grid block above the essay; body 17px; h1 52px then clamp(39px, 11.5vw, 46px) at 520px.
- Print stylesheet included. Reduced motion respected.

What makes it strong, in one line: a dark, quiet, hairline-ruled editorial system where type scale and whitespace do the work, one accent color used sparingly, and every structural element (numbering, TOC, progress, chapter bars) is typographic rather than boxed or filled.

## Quality bar documents

- The_K_List.pdf: primary source per claim, historical arc, threads throughout, key unlocks, SOTA workflow, open questions. (Backbone of the reference site.)
- Robotics_and_Embodied_Intelligence.pdf (Kamali and Poole, Oct 2026): anchoring quote up top (Wiener), clear thesis, numbered sections, "How it was before / How it is today" per subsystem, source URLs inline after claims.

## Baseline verdict (v4 on main, screenshots shots/base-1440.png, shots/base-390.png, shots/base-sec/)

- Light, flat, boxed: 2px black borders, pastel verdict chips, grey panels. Reads as a competent internal doc, not a research publication.
- No navigation, no TOC, no reading progress, no footer structure.
- Type scale is timid: h1 34px bold, body 15px. The reference runs h1 at 62-72px regular weight and body at 18px.
- Mobile defect: document scrollWidth 1087px at a 390px viewport (horizontal overflow, tables and wide elements escape their containers).
- JS errors at baseline: none. Demo and steering logic are sound; only presentation and structure change.

## Era spine: verification table (all fetched Nov 26, 2026)

Papers, verified against the arXiv record (API and abs pages): title, authors, submission date, abstract text.
- Memory Networks, Weston, Chopra, Bordes. arXiv:1410.3916, Oct 15, 2014.
- Neural Turing Machines, Graves, Wayne, Danihelka. arXiv:1410.5401, Oct 20, 2014.
- Language Models are Few-Shot Learners (GPT-3), Brown et al. arXiv:2005.14165, May 28, 2020.
- Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks, Lewis et al. arXiv:2005.11401, May 22, 2020.
- Reflexion, Shinn et al. arXiv:2303.11366, Mar 20, 2023.
- Generative Agents, Park et al. arXiv:2304.03442, Apr 7, 2023.
- Voyager, Wang et al. arXiv:2305.16291, May 25, 2023.
- MemGPT, Packer, Wooders, Lin, Fang et al. arXiv:2310.08560, Oct 12, 2023.
- LoCoMo (Evaluating Very Long-Term Conversational Memory of LLM Agents), Maharana et al. arXiv:2402.17753, Feb 27, 2024.
- Zep: A Temporal Knowledge Graph Architecture for Agent Memory, Rasmussen et al. arXiv:2501.13956, Jan 20, 2025. (Already in RESEARCH.md 6.2.)
- Mem0, Chhikara et al. arXiv:2504.19413, Apr 28, 2025. (Already in RESEARCH.md 6.4.)
- LongMemEval, Wu et al. arXiv:2410.10813, ICLR 2025. (Already verified in RESEARCH.md 6.1.)
- Jev-Mem, Jiang, Li, Li. arXiv:2609.23986, Sep 21, 2026. (Already pinned in RESEARCH.md 6.6.)
- Scaling Discovery Requires Forgetting, Tan et al. arXiv:2610.20563, Oct 14, 2026. (Already in RESEARCH.md 6.5.)

Projects, verified against the GitHub API record (repository created_at and description):
- langchain-ai/langchain, created Oct 17, 2022.
- joonspk-research/generative_agents, created Jul 23, 2023.
- letta-ai/letta, created Oct 11, 2023 (the MemGPT codebase, now Letta).
- mem0ai/mem0, created Jun 20, 2023.
- getzep/graphiti, created Aug 8, 2024.
- Riley-Coyote/mnemos-mcp and chuanqisun/spaceship: already verified in RESEARCH.md sections 2.3 and 2.4.

Products, verified against the vendor's own announcement pages:
- ChatGPT, OpenAI, "Introducing ChatGPT", Nov 30, 2022. openai.com/index/chatgpt/
- Custom instructions for ChatGPT, OpenAI, Jul 20, 2023. openai.com/index/custom-instructions-for-chatgpt/
- Memory and new controls for ChatGPT, OpenAI, Feb 13, 2024. openai.com/index/memory-and-new-controls-for-chatgpt/
- Claude Code MEMORY.md practice (200 lines or 25 KB index): as documented in Anthropic, "The components of agent memory", Nov 6, 2026. Already in RESEARCH.md section 3.

Flagged, not used: Cyc (expert systems era anchor). Cycorp's own site (cyc.com) yielded no verifiable start date (about pages 404, homepage carries no date), and the ACM record for Lenat's Cyc paper could not be fetched. Per the brief, the gap is flagged here rather than filled from memory. Era 1 therefore names no dated product or project and says why in its own framing: its defining items are the two 2014 learned-memory papers, and its project and product slots are presented as categories (hand-built knowledge bases; memory as invisible infrastructure), consistent with the "before" descriptions already verified on this page.

Process note: AGENTS.md puts new claims' sources in RESEARCH.md first, and design branches change index.html only. The era sources above are recorded in this log in full so a research branch can absorb them into RESEARCH.md verbatim; the site copy claims nothing beyond what these primary records state.

## Era cut (as built)

1. Knowledge written by people. To 2019. Retention outside the model, maintained by people; the learned-memory papers of 2014 as pre-history.
2. Memory is the context window. 2020-2022. GPT-3, RAG, LangChain, ChatGPT.
3. Agents start keeping their own notes. 2023. Generative Agents, Reflexion, Voyager; custom instructions as the consumer's only persistent text.
4. Memory becomes a framework, then a feature. Late 2023-2025. MemGPT and Letta, Mem0, Zep, LoCoMo, LongMemEval, ChatGPT memory.
5. Maintenance and validity. 2025-now. Anthropic's components report, Jev-Mem, forgetting, Mnemos, Spaceship as interaction layer, and this page's own work (Paper 2, CORVUS, post-training, Jev pin) with labels intact.

Placement: the eras part sits after the demo and before Section 1, unnumbered like the demo, so no existing section number or cross-reference changes. Deep sections keep their numbers; era kickers mark 8.1 and 8.3 as Era 4 and 8.2, 8.4, 8.6 as Era 5.

## Codex on aws2

aws2 (35.89.0.132, per technical-bear sync LOG) is unreachable from this VM: SSH connections are reset by the egress proxy (198.19.0.1:3128) before key exchange. Noted once, per instructions. The overhaul proceeds locally; the screenshot loop here is the testing route Mert asked for in substance.

## Iteration 0: baseline

- Desktop 1440: no overflow, no JS errors. Visually flat (see verdict above).
- Mobile 390: horizontal overflow, scrollWidth 1087px. Defect to fix.
- Functional baseline: all demo controls respond; ask unlocks after update; steering sliders and presets respond. To be re-run formally after the redesign.

## Iteration 1: dark editorial rebuild + era spine

Built in one pass (transform script with assertions, all content and JS preserved):
- Reference design system adopted with Arial: dark steel palette (#080A0B paper, #C7CDD0 ink, #E9EDEF bright, #8D969C muted, #F07855 accent, #A7B9F0 links), hairline rules instead of boxes, regular-weight headlines at reference scale (h1 clamp 42-68px, body 17px/1.78).
- Sticky reading header (wordmark + 5 links), 2px accent reading progress bar, sticky sidebar TOC with scrollspy (aria-current + accent bar), footer with hairlines.
- Hero rebuilt: kicker, two-line h1, byline (no affiliation), lede, three-column question/finding/start-here grid on a hairline.
- Tables restyled to hairline rows with small-caps muted headers; wide tables wrapped in .twrap scrollers. Both SVG figures recolored to the dark system (geometry and text unchanged). Verdict chips, tags, status pills: outlined, uppercase, semantic colors on dark.
- Demo and steering panels on surface #101416 with hairline borders; primary action in accent; notes with 2px left rules (red when stale, green when fresh).
- Era spine inserted after the demo, before Section 1 (unnumbered like the demo, so no section renumbering): timeline strip with 5 nodes (accent dot on the present era), five era articles, each with Era number, mono dates, "what changed" prose, and defining papers/projects/products in a 3-column hairline grid. Era 5 carries a "This page's work" panel with the four status labels intact. Era kickers added above 8.1/8.3 (Era 4) and 8.2/8.4/8.6 (Era 5).
- Print stylesheet and reduced-motion rules added.

Screenshot verdicts (shots/i1*, shots/i1-sec*):
- Desktop hero: at the reference's register. TOC, progress, hairlines all read correctly.
- Demo and steering: clean, controls legible, accent used sparingly.
- Figures 1 and 2: recolor works; Figure 2 matrix is a highlight.
- Eras: timeline strip reads well; era articles are dense but ordered; Era 5 work panel labels intact.
- Mobile: document overflow FIXED (scrollWidth 390 = viewport). 

Defects found and fixed in iteration 1 fixes:
- Mobile header nav wrapped and clipped "Sources" off-canvas. Fix: at 760px and below, nav drops to 12px nowrap, hides Demo/Taxonomy/Paper 2 links, keeps Eras and Sources; wordmark shrinks.
- Disabled primary button rendered as muddy translucent accent. Fix: disabled primary is surface with muted text.
- Figure 1 rotated axis label clipped at the top (pre-existing geometry: start-anchored rotated text ran past the viewBox). Fix: text-anchor middle on the same center point; text unchanged.
- Timeline era names bumped 14.5px to 15px.

## Iteration 2: scrollspy rewrite, status label overflow, link check

- Scrollspy: the IntersectionObserver band approach left the TOC unmarked most of the time (headings are sparse). Replaced with a scroll-position spy (last section whose top passes 40% of viewport, rAF throttled), sharing the scroll handler with the progress bar. Verified live: TOC marks "5. Paper 2" at its heading, "9. Open questions" in the questions, "The question" at top.
- Real defect found by the overflow checker: the long status labels (Section 5's paragraph-length label, also Sections 7 and 8.6) were white-space:nowrap and ran off the right edge of the article, clipped by the page. Fix: .status wraps (white-space normal, max-width 100%). Long labels now render as two-line rounded label bands; short chips unchanged. Desktop overflow offenders after fix: zero.
- Functional tests (overhaul-tools/functest.js, headless Chromium): 65 of 65 pass. All three scenarios: tab switch, notes render, update application, stale flagging (scenarios 1 and 2), ask unlock, three strategy cards with verdicts (including scenario 3's "Right answer, wrong reason / Wrong / Correct, and checked"), real-case panel, reset. Steering: all three presets set the documented slider values, low-grounding warning appears, slider input updates labels and bars. Code box opens. Scrollspy and progress verified. JS console errors: none.
- Link check: 30 unique external URLs. 29 return 200, including every new era link (14 arXiv records, 7 GitHub repos, 3 OpenAI announcements, Anthropic). One exception, pre-existing in v4 copy and not introduced here: mertturna.com/corvus answers HTTP 402 from this network (both curl and browser fetch). The URL is the canonical one stated in the CORVUS note itself, so it is left as is and flagged for Mert: his CORVUS page may need a hosting check.
- Mobile re-check: header now shows wordmark + Eras + Sources on one line; TOC two-column grid with the current section marked; eras stack to one column with the timeline as a vertical ruled list; wide tables and figures scroll inside their containers; document width equals viewport at 390px.
- Remaining known artifact, not a defect: sticky header and the skip link appear mid-frame in Playwright element screenshots (fixed positioning during capture). Viewport and full-page shots render correctly.

## Final audit (repo file, design/overhaul)

- Content preservation vs main, checked programmatically: every paragraph, list item, heading, and table cell text from main is present in the overhaul (348 text chunks vs 257, the growth is the eras part and navigation). The demo script block is byte-identical to main. Two parser artifacts in the diff are merged or rebounded chunks, both confirmed present in screenshots.
- Rules: zero em dashes, zero en dashes (grep). Font declarations: Arial stacks only, plus the monospace stack for code blocks as before. Affiliation: none anywhere (byline is name and date only).
- Accuracy labels verified present and unsoftened: "no arXiv identifier exists", "TMLR, which is a target, not an acceptance", "bounded null", "failed its predeclared gate", "NOT VERIFIED by LongMemEval", toy illustration labels on both demos, Jev pin labelled "Pinned, no results".
- Thesis unchanged: "after an update, retention is automatic and validity is not."
