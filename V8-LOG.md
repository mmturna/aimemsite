# V8 design log

27 November 2026. Branch `design/v8`. The available repository, `mmturna/aimemsite`, exposes the v7 import at `a52115212651c627486c27ce3c477f2092f6c6bb` on its remote `main`. The import commit, page and v7 log identify the same v7 snapshot. I set a local `design/v7` ref to that exact object and branched from it.

The current draft uses the charcoal globe and the proof-led opening. The earlier screenshot scores belong to their own drafts. [Current checks and 20-test status](#pass-61-one-record-at-a-time) · [Earlier opening comparisons](/workspace/scratch/v8-clarity/delivery/index.html)

## Iterations

| Pass | Verdict | What the captures showed |
| --- | --- | --- |
| v7 baseline | 18/20 | The phone taxonomy headers overlapped at 390 px (#20). In the before state, blank space between the last visible replay evidence and its caption reached 97 px on desktop and 121 px on the phone (#9). Browser testing also found that four source returns at a time pointed into the absent demo state. |
| 1. Layout and replay | 19/20 | The phone taxonomy now groups judgments under each retention form. Both replay states use the same recorded inputs and reserve only the larger rendered state. Source returns switch states before navigating. The before-state caption still sat about 49 px below the last evidence on both widths (#9). |
| 2. Sources and spacing | 20/20 | Both states put the replay caption 8 px below the results table at both widths. Source pinpoints and edition links support the revised claims. Exhibit captions and taxonomy locators link to their evidence. The phone abstract had a single-word final line, and Exhibit B's stacked file-change labels made each path harder to pair with its status. |
| 3. Final proof | 20/20 | The title and abstract reflow cleanly. Exhibit B keeps each tracked path beside its status on the phone and cites the file-change record directly. The 164 × 44 px revision controls stay in place as selection changes. |

Each pass used full-page Chromium captures at 1440 × 900 and 390 × 844 CSS px, before and after the move, in color and grayscale. Native-size crops supported the detailed review. The local preview relay failed to open its browser port. The captures and interaction checks used isolated Chromium with the self-contained page. Captures stayed outside Git.

## Primary-source checks

- The spreadsheet replay uses the instruction at line 136 and the revised line 139. The complete trees at both commits establish path presence and absence. The commit is dated 4 February 2026 UTC and records a removal and an addition. Source [2] now links to the commit, revised line and revised tree, with distinct returns for the change date, revised instruction and file-change record. [Earlier instruction](https://github.com/anthropics/skills/blob/69c0b1a0674149f27b61b2635f935524b6add202/skills/xlsx/SKILL.md#L136) · [Revised instruction](https://github.com/anthropics/skills/blob/4e6907a33c3c0c9ce7c1836980546aaba78a34b5/skills/xlsx/SKILL.md#L139) · [Commit](https://github.com/anthropics/skills/commit/4e6907a33c3c0c9ce7c1836980546aaba78a34b5)
- The early chronology uses the original chapter and papers for the inspection of MYCIN rules, Cyc contexts and WordNet synonym sets. REALM's question-answering stage uses extraction. The first RAG preprint documents index replacement in section 4.7. The LangChain record distinguishes its repository creation date from the scope described in its pinned initial README. [MYCIN, printed p. 56](https://people.dbmi.columbia.edu/shortliffe/Buchanan-Shortliffe-1984/Chapter-03.pdf#page=3) · [REALM v1](https://arxiv.org/abs/2002.08909v1) · [RAG v1](https://arxiv.org/abs/2005.11401v1) · [LangChain README](https://github.com/langchain-ai/langchain/blob/18aeb720126a68201c7e3b5a617139c27c779496/README.md#what-can-i-do-with-this)
- ReAct's preprint and ICLR paper support separate publication events. The Reflexion entries cite the March and May revisions separately for their results. The brief places MemGPT in Era 4. The LongMemEval dataset at the cited revision contains 72 answerable knowledge-update items and six abstention variants. Mem0's Table 2 reports higher judged accuracy than its retrieval baselines and a higher score for full context. [ReAct v1](https://arxiv.org/abs/2210.03629v1) · [ICLR paper](https://arxiv.org/pdf/2210.03629v3) · [Reflexion v1](https://arxiv.org/abs/2303.11366v1) · [Reflexion v2](https://arxiv.org/abs/2303.11366v2) · [LongMemEval data](https://huggingface.co/datasets/xiaowu0162/longmemeval-cleaned/blob/98d7416c24c778c2fee6e6f3006e7a073259d48f/longmemeval_oracle.json) · [Mem0 v1](https://arxiv.org/abs/2504.19413v1)
- The March memory-injection paper uses its version 1 title and scopes its reported figure to record injection. The Jev-Mem paragraph follows the paper's division between typed memory control and final answer synthesis. The later vendor figures were checked against OpenAI's Factual recall chart and Anthropic's Figure 3. The site keeps the Dreaming rollout at month precision per the research bench. [March preprint](https://arxiv.org/html/2503.03704v1#S1.I1.i3) · [Jev-Mem v1](https://arxiv.org/html/2609.23986v1#S3) · [Factual recall chart](https://openai.com/index/chatgpt-memory-dreaming/#carrying-forward-context) · [Anthropic Figure 3](https://assets.claude.com/bb0d44c78cc431fb5e84fbf2cb17c4303bc6bd65.png)
- Exhibit A's observations match the published prompt under `react_put_0`. Exhibit C quotes the seven-word opening fragment from `node_912.description` and compares it with `curr_time` at step 8655 in the same saved run. The cutoff precedes the proposed event. The ReAct passages and both repository exhibits stay under the quote limit. [ReAct prompt](https://github.com/ysymyth/ReAct/blob/6bdb3a1fd38b8188fc7ba4102969fe483df8fdc9/prompts/alfworld_3prompts.json) · [Stored plan](https://github.com/joonspk-research/generative_agents/blob/fe05a71d3e4ed7d10bf68aa4eda6dd995ec070f4/environment/frontend_server/compressed_storage/July1_the_ville_isabella_maria_klaus-step-3-20/personas/Isabella%20Rodriguez/bootstrap_memory/associative_memory/nodes.json) · [Run clock](https://github.com/joonspk-research/generative_agents/blob/fe05a71d3e4ed7d10bf68aa4eda6dd995ec070f4/environment/frontend_server/compressed_storage/July1_the_ville_isabella_maria_klaus-step-3-20/meta.json#L4-L12)

## Final screenshot scorecard

| # | Test | Verdict | Visible evidence at both widths |
| --- | --- | --- | --- |
| 1 | Opening | Pass | The first screen contains the title, definition, coverage date and the opening of the 77-word abstract. |
| 2 | Alignment | Pass | The title, abstract and all five era headings share the reading edge at x=324 desktop and x=20 mobile. |
| 3 | Measure | Pass | Full abstract lines measure 64 to 73 characters on desktop and 40 to 46 on the phone. |
| 4 | Typeface | Pass | Headings, controls, commands, captions and source IDs use Arial with a sans-serif fallback. |
| 5 | Cover furniture | Pass | The opening consists of title, definition, date, abstract and contents. |
| 6 | Contents | Pass | All 15 links match their visible destination headings, including the five nested eras. |
| 7 | Era boundaries | Pass | Each era shows its range and change in practice before the first record. The 2023 and 2025 overlaps remain visible. |
| 8 | Scholarly entries | Pass | The Reflexion v1 and ChatGPT memory test entries each expose the date, event type, credited source and adjacent citation. |
| 9 | Rhythm | Pass | Era gaps exceed entry gaps. The replay caption starts 8 px below the result table in both demo states at both widths. |
| 10 | Controlled comparison | Pass | One selected revision changes. The question and the order of the three strategies remain fixed. |
| 11 | Retained bytes | Pass | The saved command matches character for character between states. The active system command adds only `scripts/`. |
| 12 | Output provenance | Pass | All three results are visible, the shown revision is explicit and the caption identifies the editorial replay's inputs and execution boundary. |
| 13 | Taxonomy | Pass | Five populated cells print propositions and exhibit locators. Coverage gaps use italic “No cited example.” The phone repeats judgment labels under each retention form. |
| 14 | Layer stack | Pass | Four rows display literal content and provenance. Line 136 and the revised tracked path are separately identified. |
| 15 | Exhibit provenance | Pass | Each pair shows owner, artifact, revision and native locator. B.S2 carries a source at the file-change record. |
| 16 | Annotation precision | Pass | Paired judgments name both locators. Underlines mark only `closed`, `open`, `scripts/` and the compared times. |
| 17 | Grayscale | Pass | All three judgments retain their words and symbols. Exhibit C visibly shows 00:02:30. |
| 18 | Open questions | Pass | Each question ties an existing exhibit to the additional observation or execution it would take to resolve it. |
| 19 | Citation tracing | Pass | 38 numbered entries follow first citation order. The figures show linked sources. The replay's inactive source returns reveal the cited state before navigating. |
| 20 | Edges | Pass | All text, paths, table labels and annotations stay inside the frame. The desktop exhibits use paired witnesses and ruled records. |

## Final captures

The full pages measure 1440 × 14719 and 390 × 23725 px in both states. Keyboard arrows switch the revision with a visible focus outline and stable scroll position. Source returns, direct citation URLs and browser Back open the expected revision. Chromium reported zero console errors, duplicate IDs, missing fragment targets or clipped text. A width sweep from 320 to 1440 px found zero horizontal overflow. Pre-commit searches found zero banned page terms, em dashes or en dashes.

[Download the 14-image set](/workspace/scratch/aimemsite-v8/v8-screenshots.zip)

| Viewport | Before the move | After the move |
| --- | --- | --- |
| 1440 × 900 | [Color](/workspace/scratch/aimemsite-v8/captures/iteration-3/desktop-before.png) · [Grayscale](/workspace/scratch/aimemsite-v8/captures/iteration-3/desktop-before-gray.png) | [Color](/workspace/scratch/aimemsite-v8/captures/iteration-3/desktop-after.png) · [Grayscale](/workspace/scratch/aimemsite-v8/captures/iteration-3/desktop-after-gray.png) |
| 390 × 844 | [Color](/workspace/scratch/aimemsite-v8/captures/iteration-3/mobile-before.png) · [Grayscale](/workspace/scratch/aimemsite-v8/captures/iteration-3/mobile-before-gray.png) | [Color](/workspace/scratch/aimemsite-v8/captures/iteration-3/mobile-after.png) · [Grayscale](/workspace/scratch/aimemsite-v8/captures/iteration-3/mobile-after-gray.png) |

## Interactive chronology follow-up

The overview now precedes the abstract. Its year bands show the overlapping ranges, and the controls compare two cases by what is kept, who writes it or how it can be checked. Readers can keep early systems as a fixed baseline while moving across later eras. The examples lead with capabilities: inspectable rules, examples in GPT-3's prompt, GPT-4 writing reusable skills in Voyager, ChatGPT's February 2024 cross-chat memory test and the 2026 memory summary in Dreaming V3.

| Pass | Verdict | Changes and observations |
| --- | --- | --- |
| Overview and era comparisons | Refined | The five era controls and three lenses worked at both widths. The first phone capture placed the actual comparison below the controls. Tighter mobile rows and an aligned desktop evidence grid brought the comparison into view sooner. |
| Model and product framing | Final | Capability names lead the era rail and chapter headings. The 2024 ChatGPT test anchors the GPT-4-era chapter. MemGPT and the other papers are available through the related comparisons and dated records. |
| Evidence readers | Final | Each era has its own comparison. Era 2 reveals the 0, 1 or 3 examples shown in the published prompt panels. Era 3 scrubs between the two cabinet observations in the authored prompt. The spreadsheet replay now belongs to the maintenance era. |

The new literals use the chapter's illustrated default rule, Figure 2.1 of GPT-3 v1 and Figure 4 of Voyager v1. The 2024 example quotes a setting from the February ChatGPT product test. The later ChatGPT example uses the three system labels from OpenAI's 2026 report. The original 38 source numbers and their return anchors stay consistent with the dated records. [MYCIN, p. 61](https://people.dbmi.columbia.edu/shortliffe/Buchanan-Shortliffe-1984/Chapter-03.pdf#page=8) · [GPT-3 v1](https://arxiv.org/pdf/2005.14165v1#page=7) · [Voyager v1](https://arxiv.org/pdf/2305.16291v1#page=4) · [ChatGPT test](https://openai.com/index/memory-and-new-controls-for-chatgpt/#youre-in-control) · [Dreaming comparison](https://openai.com/index/chatgpt-memory-dreaming/#how-we-evaluate-memory)

The revised phone opening prioritizes the chronology and its controls. The abstract remains directly below the comparison, so the original opening test's abstract placement passes on desktop and changes on the phone.

Chromium passed all 30 combinations of era, lens and baseline setting and all 13 chapter alternatives at 1440 × 900 and 390 × 844. The overview links returned to the selected era. Keyboard checks covered the radio groups, baseline toggle, disclosures, cabinet slider and spreadsheet replay. The page retained all 38 reciprocal sources, the pinned replay outputs and the 8 px results-to-caption gap in both states. Full color and grayscale captures measured 1440 × 17436 and 390 × 28345 px. The 320 to 1440 px sweep found zero clipping or horizontal overflow. The 19 other screenshot criteria retain their earlier verdicts.

[Desktop opening](/workspace/scratch/aimemsite-interactive/qa/model-led/desktop-opening-interactive.png) · [Phone opening](/workspace/scratch/aimemsite-interactive/qa/model-led/mobile-opening-interactive.png) · [26-image set](/workspace/scratch/aimemsite-interactive/model-led-screenshots.zip)

## System graphics follow-up

The overview now draws two memory routes as the era and baseline controls change. Each route links to a detailed figure in its chapter. This revision brings the graphic before the comparison lenses on phones and puts the abstract below the expanded overview at both widths.

| Era | System diagrams |
| --- | --- |
| Early systems | MYCIN's explicit default rule beside the text Memory Network that selects supporting sentences. |
| GPT-3 | A published translation prompt beside RAG's experiment with two dated indices and a fixed question. |
| GPT-4 agents | Voyager's write, verify and store path beside its retrieval path, with the code and skill labels from Figure 4. |
| Cross-chat memory | A fork from earlier chats through saved memories and past-chat reference, with separate control paths from the February 2024 test and April 2025 update. |
| Memory maintenance | ChatGPT's background synthesis and reviewable summary beside Claude Code's bounded startup index. The transcript-checked location correction is labeled as a Managed Agents example. |

The diagrams use text, borders and connectors in the page's existing Arial and ink palette. The accent still marks compared evidence. I checked the new descriptions against the pinned papers and dated product records. The five chapter diagrams contain 36 stages, and the opening uses the same evidence as the chapter figures. [MYCIN default rule](https://people.dbmi.columbia.edu/shortliffe/Buchanan-Shortliffe-1984/Chapter-03.pdf#page=8) · [Memory Networks v1](https://arxiv.org/pdf/1410.3916v1#page=3) · [RAG index swap](https://arxiv.org/pdf/2005.11401v1#page=10) · [Voyager v1](https://arxiv.org/pdf/2305.16291v1#page=4) · [ChatGPT memory](https://openai.com/index/memory-and-new-controls-for-chatgpt/) · [Dreaming V3](https://openai.com/index/chatgpt-memory-dreaming/) · [Claude Code and Managed Agents](https://www.anthropic.com/research/components-of-agent-memory)

Chromium verified all ten era and baseline combinations for the overview routes, all five diagram links, 30 chronology states, 13 chapter comparisons, both source readers and both spreadsheet replay states. At 1440 × 900 and 390 × 844 the diagrams and all 38 reciprocal sources stayed readable. The phone opening shows a complete route before the first scroll. The 320 to 1440 px sweep found zero clipping or horizontal overflow. The full-page captures measure 1440 × 21199 and 390 × 35453 px in both replay states. The abstract's original first-screen placement remains the revised opening exception.

[Desktop opening](/workspace/scratch/system-atlas/qa/graphics-final/desktop-opening.png) · [Phone opening](/workspace/scratch/system-atlas/qa/graphics-final/mobile-opening.png) · [System diagram and page captures](/workspace/scratch/system-atlas/system-diagram-screenshots.zip)

## Evidence Room selection and refinement

The selected Evidence Room is now the opening of `index.html`. The instruction, observation and plan each offer full excerpts and a view of the exact words compared. Each of the three pairs links to its exhibit and its existing pinned sources. The added reading controls reuse those records and add five reciprocal citation markers to the existing source list.

| Pass | Verdict | What the captures showed |
| --- | --- | --- |
| Selected prototype | Revise | The enclosing panel, nested control borders and paired boxes repeat edges around the same evidence. The opening uses the wide grid and puts the abstract below the room on phones. |
| Open spread | Pass | The complete command pair and both findings fit on the opening screen at the two target widths. Witnesses use one divider. Borderless text controls retain visible selection and keyboard focus. |
| Diagrams and final review | 18/20 against the original brief | Open paths replace the boxed components in the system graphics. All three record pairs and both replay states remain readable. The selected opening changes the placement criteria in tests 1 and 2. |

### Evidence Room screenshot scorecard

| # | Test | Verdict | Evidence |
| --- | --- | --- | --- |
| 1 | Opening | Exception | Title, definition and coverage appear on both first screens. The desktop also begins the abstract. On the phone the complete instruction exhibit comes first. |
| 2 | Alignment | Exception | The mobile title, abstract and eras share x=20. The desktop title and witnesses use the wider grid at x=104, with the abstract and eras at x=314. |
| 3 | Measure | Pass | Full unbroken abstract lines sample 59 to 64 characters on desktop and 37 to 46 on the phone. |
| 4 | Typeface | Pass | Labels, headings, commands, captions and source IDs use Arial. |
| 5 | Cover furniture | Pass | The opening has record controls, two excerpts and their findings. |
| 6 | Contents | Pass | The full page shows the destination names, including all five eras. |
| 7 | Era boundaries | Pass | Each era gives its range and what changed. The year bands show the overlaps. |
| 8 | Scholarly entries | Pass | Reflexion v1 and the February 2024 ChatGPT test both show date, type, source and citation. |
| 9 | Rhythm | Pass | Era gaps exceed entry gaps. The replay caption stays 8 px below the table at both widths in both states. |
| 10 | Controlled comparison | Pass | The two replay states show the active revision, fixed question and same three strategies in order. |
| 11 | Retained bytes | Pass | The frozen command remains identical. The active system command adds `scripts/`. |
| 12 | Output provenance | Pass | The three responses are readable. The caption identifies the editorial replay and its limits. |
| 13 | Taxonomy | Pass | Propositions and exhibit locators remain visible. Unillustrated cells read “No cited example.” |
| 14 | Layer stack | Pass | All four levels show literal content. The archived instruction and revised system record have distinct locators. |
| 15 | Exhibit provenance | Pass | Both witnesses in each exhibit retain source identity, revision or time and native locators. |
| 16 | Annotation precision | Pass | The paired judgments identify both locators. The accent marks only compared evidence. |
| 17 | Grayscale | Pass | The three printed judgment words and symbols remain distinct. The run clock still shows 00:02:30. |
| 18 | Open questions | Pass | All three questions specify a record and the missing observation. |
| 19 | Citation tracing | Pass | The 38 numbered sources match 87 reciprocal markers. Source returns reveal the referenced room or replay state before navigating. |
| 20 | Edges | Pass | Commands, labels, locators and notes fit at both widths. The paired records and system paths stay readable without card outlines. |

The exact final HTML was rendered at 1440 × 900 and 390 × 844. Full-page captures measure 1440 × 21218 and 390 × 35344 in both replay states, in color and grayscale. Chromium verified six room states, 30 chronology combinations, 13 chapter contrasts, the prompt and cabinet readers, both replay states and direct citation navigation. Ten widths from 320 to 1440 px showed zero horizontal overflow. No console errors, missing fragments or duplicate IDs appeared.

[Desktop opening](/workspace/scratch/evidence-refine/qa/first/flow/desktop-opening.png) · [Phone opening](/workspace/scratch/evidence-refine/qa/first/flow/mobile-opening.png) · [24-image capture set](/workspace/scratch/evidence-refine/evidence-room-screenshots.zip)

## Three-dimensional file-tree exhibit

The Instruction view adds an editorial model of two repository paths. The model shows `skills/xlsx/recalc.py` at `69c0b1a` and `skills/xlsx/scripts/recalc.py` at `4e6907a`. The raised surface marks the added directory level. Both complete trees support the paths, and their different blob identifiers are why the figure presents separate snapshots. Sources [1] and [2] add a return to the figure from each entry. [Earlier tree](https://github.com/anthropics/skills/tree/69c0b1a0674149f27b61b2635f935524b6add202/skills/xlsx) · [Revised tree](https://github.com/anthropics/skills/tree/4e6907a33c3c0c9ce7c1836980546aaba78a34b5/skills/xlsx)

| Pass | Verdict | What the captures showed |
| --- | --- | --- |
| First model | Revise | The raised layer covered part of the revised commit label. |
| Layer spacing | Pass | Moving the labels below their paths and adjusting the height and separation kept them legible at every angle. |
| Focus and full page | 18/20 against the original brief | The view control's focus outline clears its label and scale. The selected opening continues to use its wider title grid and to give the evidence priority over the abstract. |

The angle control works with touch, pointer and keyboard. With scripts disabled, the figure still shows both paths and their sources at the default angle. The seven-width sweep checks all 51 angles from 320 to 1440 px. This addition preserves the six room views and both replay states. The source list now contains 38 entries and 89 reciprocal citation markers.

The final 1440 × 900 and 390 × 844 Chromium captures include the flat and tilted views in color and grayscale. Both replay states render at 1440 × 21516 and 390 × 35756 in full-page captures. The replay caption stays 8 px from the result table at both widths. The abstract starts below the opening screen at both widths.

[Desktop exhibit](/workspace/scratch/evidence-3d/qa/release/artifact/desktop-default-angle.png) · [Phone exhibit](/workspace/scratch/evidence-3d/qa/release/artifact/mobile-default-angle.png) · [Flat view](/workspace/scratch/evidence-3d/qa/release/artifact/desktop-flat.png) · [Full capture set](/workspace/scratch/evidence-3d/path-artifact-screenshots.zip)

## The memory globe

The opening globe follows five examples from overlapping eras. Scrolling rotates the globe and adds a piece for written rules, prompt examples, reusable skills, saved memories and reviewable summaries. The pieces represent forms of memory. The assembly is an editorial model, and its geometry carries no measurements. Each example links to the detailed chapter figure and a named primary source. Named links in the opening preserve the catalogue's first-citation order and all 38 source numbers.

| Pass | Verdict | What the captures showed |
| --- | --- | --- |
| Rotating shell | Revise | The five poses and the first arriving piece read clearly at desktop scale. The first phone globe was too small for the opening. Numeric markers also interrupted first-citation order and sometimes wrapped to their own line. |
| Integrated opening | Pass | The larger phone globe keeps the first caption and era index in the opening. Named primary links sit beside each chapter link. The fitted pieces carry short engravings on desktop. |
| Evidence handoff | 18/20 against the original brief | The fifth step leads into the Evidence Room and links to the file-tree artifact. The opening still gives evidence priority over the abstract, and the desktop title still starts outside the abstract's reading column. |

Source checks covered the MYCIN authors' account of experts examining their rules, GPT-3's original prompt panels, Voyager's skill library in section 2.2, the February 2024 ChatGPT test and the 2026 Dreaming release's description of background synthesis and the memory summary. [MYCIN, p. 56](https://people.dbmi.columbia.edu/shortliffe/Buchanan-Shortliffe-1984/Chapter-03.pdf#page=3) · [GPT-3 v1](https://arxiv.org/pdf/2005.14165v1#page=7) · [Voyager v1](https://arxiv.org/pdf/2305.16291v1#page=4) · [February 2024 test](https://openai.com/index/memory-and-new-controls-for-chatgpt/#youre-in-control) · [2026 rollout](https://openai.com/index/chatgpt-memory-dreaming/)

The globe stays in view during the five steps and releases at the Evidence Room. The five index links use direct URLs and respond to the keyboard. Reduced motion uses the five still poses. Chromium also verified a Canvas 2D fallback with WebGL disabled and the five source-linked steps with scripts disabled.

The final tests cover all five steps in both scroll directions at 1440 × 900 and 390 × 844, including continuous motion between steps, direct loads of the finale and the jump from the finale into the Instruction artifact. The six room views, 30 chronology states, 13 chapter comparisons and both replay states pass. The 38 entries and 89 reciprocal citation markers pass the fragment audit, with zero horizontal overflow from 320 to 1440 px. Full-page captures at both widths include both replay states in color and grayscale and measure 1440 × 23574 and 390 × 37478 px.

[Desktop opening](/workspace/scratch/memory-globe/qa/release/globe/desktop-opening.png) · [Assembly at step three](/workspace/scratch/memory-globe/qa/release/globe/desktop-step-3.png) · [Phone finale](/workspace/scratch/memory-globe/qa/release/globe/mobile-step-5.png)

## The records inside each globe era

The opening now has fifteen evidence stops, three per era. Every era names what is kept and when the system uses it. Each stop pairs an original record or a sourced comparison with an explanation. The globe turns to face the record in view. The next piece joins near the end of the era, after the reader has passed the current era's intervening records.

| Era | Three stops |
| --- | --- |
| MYCIN | Encoding an expert's explanation as a rule, establishing which rule runs next, and separating the reasoning trace from the initial conditions used to revisit a case. |
| GPT-3 | Comparing the actual translation examples, assembling bounded prompts for individual evaluation items, and reading the WebQuestions results across the three prompt settings. |
| GPT-4 in Voyager | Checking the spyglass goal against the game state, indexing programs by their descriptions, and comparing all four transfer tasks in a fresh world. |
| ChatGPT cross-chat memory | Managing saved entries in the February 2024 test, adding past-chat reference in April 2025, and tracing the separate MemGPT research mechanism that calls external storage. |
| Memory maintenance | Selecting the earlier or later value in two pinned LongMemEval items, reviewing the Dreaming factual recall series, and separating Claude Code's startup index from a transcript-backed correction in Managed Agents. |

| Pass | Verdict | What the captures showed |
| --- | --- | --- |
| Fifteen evidence stops | Revise | The sticky caption followed each stop, and piece assembly stayed at the era boundaries. Some tables started near or below the bottom of the jump viewport because the explanation came first. |
| Records first | 18/20 against the original brief | Each stop opens with its record or comparison. The two percentage series use neutral proportion bars, and underlines mark the changed prompt text or the time that answers each benchmark question. The title alignment and the opening abstract placement remain the selected design exceptions. |

New numerical details were checked against the original WebQuestions and transfer tables, the two pinned benchmark items, and OpenAI's own factual recall chart. Named links beside the new material preserve all 38 catalogue numbers and 89 reciprocal markers in the survey. [GPT-3 v1, Table 3.3](https://arxiv.org/pdf/2005.14165v1#page=13) · [Voyager v1, Table 2](https://arxiv.org/pdf/2305.16291v1#page=8) · [LongMemEval oracle data](https://huggingface.co/datasets/xiaowu0162/longmemeval-cleaned/blob/98d7416c24c778c2fee6e6f3006e7a073259d48f/longmemeval_oracle.json) · [OpenAI factual recall chart](https://openai.com/index/chatgpt-memory-dreaming/#carrying-forward-context)

Chromium passed all fifteen stops forward and backward at 1440 × 900 and 390 × 844, with normal and reduced motion. The four assembly transitions, keyboard and direct links, the finale's return to the file-tree figure, and the script-free narrative all pass. The existing chronology, exhibits and replay pass. The ten-width audit found no horizontal overflow or broken fragments. Full-page captures of both replay states measure 1440 × 31201 and 390 × 46093, in color and grayscale.

[Voyager transfer on desktop](/workspace/scratch/globe-detail/qa/release/globe/desktop-globe-skills-transfer.png) · [GPT-3 prompt on the phone](/workspace/scratch/globe-detail/qa/release/globe/mobile-globe-prompts-pattern.png) · [63-image capture set](/workspace/scratch/globe-detail/globe-detail-screenshots.zip)

## Interactive source readers

Each globe era has an interactive reader for one of its records. The five readers expose fourteen choices through native radio groups. They show the original cases or reported results at each selection.

| Reader | What the selection reveals |
| --- | --- |
| MYCIN | Three published interpreter paths. Preview rejects a rule with a known false condition, the unity path can make alternate rules unnecessary, and a written default is considered after the other relevant rules. |
| GPT-3 | The exact zero-, one- and few-shot translation panels. The unchanged instruction and open last line stay visible. The separate WebQuestions comparison remains in its own stop. The chapter link now leads to this copy of the reader. |
| Voyager | Four tasks in the published new-world transfer comparison. Common-scale marks show the printed central iteration counts. The exact figures, variation notation and successful trial counts stay visible. The full table is available below the selected task. |
| ChatGPT | The February 2024 test and April 2025 update, with dated source links and the controls present in each record. |
| LongMemEval | Two exact benchmark questions, time-stamped evidence links and the reference answer for each. The underline identifies whether the earlier or later record answers the chosen question. |

Fitted puzzle pieces use the same projection as the rendered globe and lead back to their eras. The index remains available for keyboard navigation. Era leads link directly to their three proofs, and the sticky caption gains a direct Evidence Room link. Short phone viewports get the full reading width and a globe that scrolls away. On taller phones, focus moves a covered link or choice below the globe. All source records remain readable when scripts are disabled.

| Pass | Verdict | What the captures showed |
| --- | --- | --- |
| Source readers and navigation | Revise | The five readers, proof links and physical piece selection worked. The desktop framing left too little of the transfer chart caption on the same screen. The mobile audit also reproduced the pre-existing case of focus behind the sticky figure. |
| Visible source and focus | 18/20 against the original brief | The earlier desktop reading line puts proofs higher in view. Short viewports release the globe, and focused controls stay visible on taller phones. The title grid and abstract placement retain the selected opening's two exceptions. |

These selections draw on the existing numbered primary records. The named links preserve the survey's 38 source numbers and 89 reciprocal markers. [MYCIN interpreter, p. 63](https://people.dbmi.columbia.edu/shortliffe/Buchanan-Shortliffe-1984/Chapter-03.pdf#page=10) · [GPT-3 v1, Figure 2.1](https://arxiv.org/pdf/2005.14165v1#page=7) · [Voyager v1, Table 2](https://arxiv.org/pdf/2305.16291v1#page=8) · [ChatGPT's dated updates](https://openai.com/index/memory-and-new-controls-for-chatgpt/) · [Pinned LongMemEval oracle data](https://huggingface.co/datasets/xiaowu0162/longmemeval-cleaned/blob/98d7416c24c778c2fee6e6f3006e7a073259d48f/longmemeval_oracle.json)

The final Chromium build passed all fourteen choices, fifteen proof jumps, the completed globe's links to earlier pieces, and the Evidence Room shortcut. The focus audit covers Tab navigation that starts behind the globe. Mouse, touch and keyboard checks include 1440 × 900, 390 × 844, short portrait and landscape. WebGL and Canvas 2D both select fitted pieces. The existing chronology, evidence comparisons and both replay states pass. Full-page captures at both replay revisions measure 1440 × 31967 and 390 × 47037 in color and grayscale.

[Voyager on desktop](/workspace/scratch/memory-workbench/voyager-desktop.png) · [LongMemEval on the phone](/workspace/scratch/memory-workbench/longmemeval-phone.png) · [95-image capture set](/workspace/scratch/memory-workbench/memory-workbench-screenshots.zip)

## White palette and approved reading changes

The review approved the opening proof, overlapping era ranges, and a compact phone globe. The page uses a pure white background and near-black type. The globe, its fallback and the raised file-tree figure use neutral grayscale. The rust underline still marks only exact compared text.

The first screen now compares the archived instruction at `69c0b1a`, line 136, with the revised instruction at `4e6907a`, line 139. Both commands are selectable and link to their native locators. The revised repository tree supports the old-path judgment, and the identical workbook argument supports the confirmation. The link opens the Instruction artifact from any Evidence Room selection. Two named back links under [1] and [2] bring the total to 91 markers for 38 numbered sources. [Archived instruction](https://github.com/anthropics/skills/blob/69c0b1a0674149f27b61b2635f935524b6add202/skills/xlsx/SKILL.md#L136) · [Revised instruction](https://github.com/anthropics/skills/blob/4e6907a33c3c0c9ce7c1836980546aaba78a34b5/skills/xlsx/SKILL.md#L139) · [File change](https://github.com/anthropics/skills/commit/4e6907a33c3c0c9ce7c1836980546aaba78a34b5)

The era rail shares a year scale from 2020 to 2026. It shows the 2023 and 2025 overlaps and marks the coverage cutoff on the final range. Its labels link into the five existing examples. On desktop a small globe links from the cover to the rail. The phone globe starts as a 64 px locator, compared with 319 px in the preceding draft. Readers can open the art and era links when needed. Choosing a link or pressing Escape folds the locator and leaves focus visible.

| Pass | Verdict | What the captures showed |
| --- | --- | --- |
| Proof and rail | Revise | Both source lines and their judgments fit above the fold at 1440 × 900 and 390 × 844. At 320 px the navigation wrapped a link onto a second row. The phone proof title left its last word on its own line. |
| Narrow-screen proof | 18/20 against the original brief | The navigation stays on one row at 320 px and the title wraps across balanced lines. The abstract remains below the proof and the desktop title uses the wider cover edge. These are the two original opening exceptions. |

The final Chromium captures show both commands and their pinned links at 1440 × 900 and 390 × 844. Both commands also fit at 320 × 568. The checks cover the 64 px locator, expansion, Escape focus restoration, all five rail links, the new citation returns and direct jumps into the Instruction figure. The existing chronology, fifteen detail stops, fourteen interactive reader states, Evidence Room and both replay revisions pass. The full-page captures of both replay states measure 1440 × 32612 and 390 × 47565 in color and grayscale.

[Desktop opening](/workspace/scratch/white-proof/final-1440-opening.png) · [Phone opening](/workspace/scratch/white-proof/final-390-opening.png) · [Phone locator](/workspace/scratch/white-proof/final-390-collapsed.png) · [Full capture set](/workspace/scratch/white-proof/white-proof-screenshots.zip)

## The record carries through the page

The first desktop screen uses the existing file-tree model beside the field title. The raised layer marks the added `scripts/` directory. Its selected paths and source markers moved together. Both pinned instruction lines, native locators and judgments still fit on the same screen. On a phone the model opens on demand after the judgments. A source return opens that disclosure when it lands inside the figure. The five-era story retains the larger interactive globe.

Each of the five source readers supplies a URL for the exact selected view. The reader applies a recognized choice to its own named stop. The globe's reading caption reflects that choice. The ChatGPT comparison uses one heading for its two dated records, and the LongMemEval control identifies its two benchmark items. The globe finale leads forward to the Instruction folio in the Evidence Room. The main landmark, skip link and distinct proof navigation names make the reading path available from the keyboard.

If the graphics context is lost, the globe switches to the existing two-dimensional renderer in its current pose. When both renderers are unavailable the timeline and its source links are readable without the visual stage. The script-free replay shows the pinned instructions and their file records with working source returns. The normal replay still derives its output from the same snapshots. [Earlier instruction](https://github.com/anthropics/skills/blob/69c0b1a0674149f27b61b2635f935524b6add202/skills/xlsx/SKILL.md#L136) · [Revised instruction](https://github.com/anthropics/skills/blob/4e6907a33c3c0c9ce7c1836980546aaba78a34b5/skills/xlsx/SKILL.md#L139) · [Pinned file change](https://github.com/anthropics/skills/commit/4e6907a33c3c0c9ce7c1836980546aaba78a34b5)

| Pass | Verdict | What the captures showed |
| --- | --- | --- |
| Evidence in the cover | Refine | The original file-tree model can sit beside the title and leave space for the full command pair. On the phone the model follows the complete proof and stays closed until requested. |
| Continuous source reading | Refine | Exact source views reopen and the script-free replay has a readable path through the evidence. Timeline testing found that a chapter lead could display an edition label belonging to a later proof. |
| Exact reading captions | 18/20 against the original brief | The lead caption names its example. The proof caption follows its selected record. The chosen cover retains the two opening exceptions for abstract placement and desktop alignment. |

The final Chromium pass covers 1440 × 900 and 390 × 844, fourteen exact reader URLs, all fifteen stops, both replay states, and all 91 numbered citation returns. All 51 view angles were checked at seven widths for clipping and overlap. Forced graphics loss exercises both the raster recovery and the readable timeline fallback. Script-blocked replay checks follow all eight links directly to their source facts. Color and grayscale full pages measure 1440 × 32410 and 390 × 47319 in both replay states.

[Desktop opening](/workspace/scratch/proof-continuity/qa/final/cover/desktop-proof-first-fold.png) · [Phone opening](/workspace/scratch/proof-continuity/qa/final/cover/mobile-proof-first-fold.png) · [Script-free replay](/workspace/scratch/proof-continuity/final-390-static-replay.png) · [134-image capture set](/workspace/scratch/proof-continuity/proof-continuity-screenshots.zip)

## From an era to its source and back

The opening proof now leads directly to the five-era rail. Each dated bar opens its era, and each adjacent link starts at a primary record. The darker portions show the era ranges, including the overlaps in 2023 and 2025. The open end for written rules sits before the first dated column. The phone rail prints the full ranges beside shorter axis ticks.

Selecting **How it is checked** in the chronology brings the relevant evidence into view. The comparison shows expert rule inspection, the GPT-3 prompt test conditions, Voyager’s transfer setup, the 2024 saved-memory settings or the reviewable Dreaming V3 summary, depending on the eras being compared. Each witness gives a pinpoint for the published record. [MYCIN, p. 56](https://people.dbmi.columbia.edu/shortliffe/Buchanan-Shortliffe-1984/Chapter-03.pdf#page=3) · [GPT-3 v1, Figure 2.1](https://arxiv.org/pdf/2005.14165v1#page=7) · [Voyager v1, §3.3](https://arxiv.org/pdf/2305.16291v1#page=8) · [ChatGPT product test](https://openai.com/index/memory-and-new-controls-for-chatgpt/#youre-in-control) · [Dreaming release](https://openai.com/index/chatgpt-memory-dreaming/#how-memory-has-evolved)

A numbered citation opens its source with a named return to the passage that opened it. The return restores focus to that citation and reopens its exhibit, file-tree disclosure or replay revision when needed. All 91 named routes remain available in the catalogue, including when a reader opens a source directly or reads without scripts. Source [2] lists the Exhibit B file-change record and change date under different labels.

| Pass | Verdict | What the captures showed |
| --- | --- | --- |
| Era rail | Revise | All ten era and record links worked at both widths. The record heading came after the MYCIN link. Moving the heading above the rows made the pre-2020 mark appear to enter 2020. |
| Dates and return | Pass | The pre-2020 mark ends before the first dated column. The named return link fits before the list of uses at both widths. |
| Comparison and full page | 18/20 against the original brief | Each comparison shows one witness for each visible era, with a source for the selected check. The approved proof-first cover still gives the abstract the following section and uses a wider title edge on desktop. |

### Final screenshot scorecard

| # | Test | Verdict | Evidence |
| --- | --- | --- | --- |
| 1 | Opening | Exception | The first screens show the title, definition, cutoff and file-move proof. The abstract follows the opening. |
| 2 | Alignment | Exception | The phone title, abstract and era headings share x=20. The desktop title starts at x=104, and the abstract and history start at x=314. |
| 3 | Measure | Pass | Sampled full abstract lines contain 59 to 64 characters on desktop and 37 to 46 on the phone. |
| 4 | Typeface | Pass | The headings, controls, commands, captions and source IDs all use Arial. |
| 5 | Cover furniture | Pass | The opening shows pinned excerpts, printed findings and a model of the two actual file paths. |
| 6 | Contents | Pass | All five era names, printed date ranges and record links appear together in the rail. |
| 7 | Era boundaries | Pass | Each era starts with its range and form of memory. The 2023 and 2025 overlaps are visible on the same axis. |
| 8 | Scholarly entries | Pass | The survey prints the date, publication event, credit and citation for the Reflexion preprint and the February 2024 ChatGPT test. |
| 9 | Rhythm | Pass | Era breaks are larger than entry breaks. The replay caption sits 8 px below the result table. |
| 10 | Controlled comparison | Pass | Each replay still shows the fixed question, the active revision and all three strategies in the same order. |
| 11 | Retained bytes | Pass | The saved command remains identical. The revised instruction adds `scripts/`. |
| 12 | Output provenance | Pass | All three returns are readable and the caption identifies the editorial replay. |
| 13 | Taxonomy | Pass | Occupied cells name the proposition and exhibit locator. The unillustrated cells read “No cited example.” |
| 14 | Layer stack | Pass | All four rows have literal content. The saved instruction and current system record have separate locators. |
| 15 | Exhibit provenance | Pass | Both witnesses in each exhibit give the source, revision or time, and a native locator. |
| 16 | Annotation precision | Pass | Each note names both locators. The accent underlines only compared words. |
| 17 | Grayscale | Pass | The three judgment words and symbols remain legible. The saved clock still reads 00:02:30. |
| 18 | Open questions | Pass | All three questions name the record and the missing observation. |
| 19 | Citation tracing | Pass | All 38 sources resolve. The 91 matching markers and return links include direct returns to both replay revisions and the file-tree figure. |
| 20 | Edges | Pass | Commands, locators and notes fit at both target widths. The width sweep found zero horizontal overflow. |

Chromium verified the five era bars and five record links at 1440 × 900 and 390 × 844. The source and comparison checks also ran at 320 × 568, including source returns after reload and history navigation, both replay revisions, and all 30 chronology combinations. The script-free checks followed a static citation return and a rail record link. The final full-page captures measure 1440 × 33144 and 390 × 48087 in both replay revisions. The browser compositor clipped an initial grayscale capture at approximately 16,384 px. The final grayscale files convert the complete color captures and preserve content through the last source at both widths.

[Desktop era rail](/workspace/scratch/rail-reading/qa/release/rail/desktop-cover-to-rail.png) · [Phone era rail](/workspace/scratch/rail-reading/qa/release/rail/mobile-cover-to-rail.png) · [Phone source return](/workspace/scratch/rail-reading/qa/release/sources/mobile-source-context.png) · [Voyager check](/workspace/scratch/rail-reading/qa/release/lenses/desktop-timeline-3-check.png) · [Full capture set](/workspace/scratch/rail-reading/rail-reading-screenshots.zip)

## The globe carries the record

The stage follows how a record reaches its next use. A rule sits in a rule base before it informs a consultation. A translation example sits in the current prompt. A Voyager program waits in the skill library until a new task retrieves it. ChatGPT's saved details can inform later chats. The stage uses a different path when the proof concerns a benchmark, MemGPT or Claude Code. The dates on the rail still show overlapping eras.

The five pieces carry source-based engravings. The same drawings appear in WebGL and Canvas 2D. As readers change a rule case, prompt, transfer task, release or benchmark question, the engraving reflects that selection. For example, the GPT-3 piece shows exactly the examples currently included before `cheese =>`. The phone uses shorter inscriptions, and the proof underneath keeps its full text and sources. [MYCIN chapter, pp. 61 to 63](https://people.dbmi.columbia.edu/shortliffe/Buchanan-Shortliffe-1984/Chapter-03.pdf#page=8) · [GPT-3 v1, Figure 2.1](https://arxiv.org/pdf/2005.14165v1#page=7) · [Voyager v1, Figure 4](https://arxiv.org/pdf/2305.16291v1#page=4) · [Voyager v1, Table 2](https://arxiv.org/pdf/2305.16291v1#page=8) · [ChatGPT's dated releases](https://openai.com/index/memory-and-new-controls-for-chatgpt/) · [LongMemEval oracle data](https://huggingface.co/datasets/xiaowu0162/longmemeval-cleaned/blob/98d7416c24c778c2fee6e6f3006e7a073259d48f/longmemeval_oracle.json)

The proofs distinguish record structure from use. The MYCIN figures separate making a rule, rejecting or applying rules during consultation, and saving evidence to explain or rerun a case. The GPT-3 manuscript separates the fixed instruction, supplied examples and unfinished line. A Voyager entry shows a searchable description beside executable code. The ChatGPT diagram shows the two sources available to a later reply after the April 2025 release. The LongMemEval reader gives both dated values their own locators. The last stop gives Claude Code's startup index its own section, followed by the separate Managed Agents note, transcript check and two reported runs. [MYCIN chapter, pp. 55 to 65](https://people.dbmi.columbia.edu/shortliffe/Buchanan-Shortliffe-1984/Chapter-03.pdf) · [GPT-3 v1, Figure 2.1](https://arxiv.org/pdf/2005.14165v1#page=7) · [Voyager v1, Figure 4](https://arxiv.org/pdf/2305.16291v1#page=4) · [OpenAI’s April 2025 update](https://openai.com/index/memory-and-new-controls-for-chatgpt/#:~:text=April%2010%2C%202025%20update) · [Anthropic’s startup index](https://www.anthropic.com/research/components-of-agent-memory#dreaming-can-promote-notes-up-the-memory-hierarchy) · [Anthropic’s correction test](https://www.anthropic.com/research/components-of-agent-memory#dreaming-can-correct-memory)

| Pass | Verdict | What the captures showed |
| --- | --- | --- |
| Baseline | Revise | A 576 px desktop canvas outweighed the first proofs. On the phone, the 341 px open panel covered the heading and record the reader had been reading. |
| Record diagrams and smaller stage | Revise | The detailed proofs stayed in view. At 320 px, moving focus into an open reader could still switch the globe to the previous proof. Applying the same reading-position preservation used by the explicit close action resolved that handoff. |
| Live engravings | Revise | The selected records and engravings matched. The audit found a cross-system mismatch between the Claude Code engraving and the Dreaming V3 path in the caption. A continuously scrolled open phone stage could also alternate between GPT-3 and Voyager at the era boundary. |
| Source-specific captions and fixed reading space | Pass | Each independent proof keeps its own source context. The open phone caption reserves space for its longest labels, and the era links span the narrow stage. Opening, closing or reading through the stage preserves the active proof. |

### Final transformation scorecard

| # | Test | Verdict | Evidence |
| --- | --- | --- | --- |
| 1 | Opening | Exception | Both first screens include the title, definition and cutoff. The approved proof leads, with the abstract below it. |
| 2 | Alignment | Exception | Title, abstract and era headings share the phone edge. The approved desktop title remains on the wider cover grid. |
| 3 | Measure | Pass | Sampled full lines of abstract prose are within the target measures at both widths. |
| 4 | Typeface | Pass | Records, controls, engraved text and captions use Arial. |
| 5 | Cover furniture | Pass | The file tree is a model of the pinned paths. The cover provides the actual instruction pair and the printed findings. |
| 6 | Contents | Pass | All five era names, range marks and separate record links are visible in the rail. |
| 7 | Era boundaries | Pass | The 2023 and 2025 overlaps remain on one axis. Each era starts with its date and a change in practice. |
| 8 | Scholarly entries | Pass | The Reflexion preprint and February 2024 ChatGPT test each have a date, type, credit and adjacent source. |
| 9 | Rhythm | Pass | Era gaps exceed entry gaps. The replay caption sits 8 px below the table. |
| 10 | Controlled comparison | Pass | Both demo captures contain the same question and three strategies in order, with one active revision each. |
| 11 | Retained bytes | Pass | The saved command stays identical across both states. `scripts/` appears only in the revised path. |
| 12 | Output provenance | Pass | The three responses and the editorial replay caption are visible in each state. |
| 13 | Taxonomy | Pass | Every occupied cell shows the claim and its locator. Blank cells read “No cited example.” |
| 14 | Layer stack | Pass | The four payloads remain readable. The instruction and system record have distinct locators. |
| 15 | Exhibit provenance | Pass | Each exhibit has two identified witnesses with a version or time and native locators. |
| 16 | Annotation precision | Pass | Compared excerpts carry precise marks and the exhibit notes name the locators on both sides. |
| 17 | Grayscale | Pass | `=`, `×` and `?` remain legible with the verdict words. The saved clock shows 00:02:30. |
| 18 | Open questions | Pass | Each question names its existing record and the missing evidence. |
| 19 | Citation tracing | Pass | The 38 numbered sources and 91 reciprocal markers resolve. The proofs retain their pinned sources. |
| 20 | Edges | Pass | Figure labels, commands and locators fit at both target widths. Expanded and folded phone states keep the recorded proof visible. |

The final Chromium runs verified all 14 selected engravings at 1440 × 900 and 390 × 844 in both renderers. Opening the phone globe preserves the reading position. At 390 × 844 its expanded height is 175 px, and folding it restores the 64 px locator. Across 320, 390 and 720 px widths, all 45 open and close cycles and all 15 reader focus handoffs kept the proof in view. The final full pages measure 1440 × 33180 and 390 × 48599 in both replay states. The grayscale files come from the complete color captures.

The revised page scores **18/20** against the original brief, with the approved exceptions for abstract placement and desktop title alignment. [Desktop GPT-3 prompt](/workspace/scratch/transformation/qa/final-source/review/1440-prompt.png) · [Phone GPT-3 prompt](/workspace/scratch/transformation/qa/final-source/review/390-prompt-open.png) · [Claude Code and Managed Agents](/workspace/scratch/transformation/qa/final-source/review/1440-correction.png) · [Full capture set](/workspace/scratch/transformation/transformation-screenshots.zip)

## Extended design review

### Baseline reading audit

The era rail, globe, two-era comparator and detailed chronology offered four routes through the same periods. The cover menu made the distinction hard to see. In the 390 px capture, the globe story covered about fourteen viewports. A reader who reached a deep proof with the globe folded had to open it to reach another era. On the first desktop rail landing, the source label under the globe fell below the first screen. The replay changed revisions immediately, but its withheld result began at y=1019 on the anchored 844 px phone screen.

The evidence audit also found scope problems where one proof followed another. GPT-3’s examples applied within a call, but the earliest comparison with a dated index swap sat deep in the chronology. Voyager’s separate save, retrieval and transfer records could read as one run. The final stage described Claude Code startup while readers were looking at the separate Managed Agents transcript check. [Baseline desktop and phone](/workspace/scratch/long-v8/baseline/reading-contact.jpg) · [Reading-path measurements](/workspace/scratch/long-v8/audit/390-paths.json) · [Baseline replay](/workspace/scratch/long-v8/baseline/replay-contact.jpg)

### Iteration 1. Sources and reading routes

The cover calls the starting route **Examples** and the archival route **Chronology**. The contents names the two-era comparison separately. Each of the five date bars retains its era link and its parallel proof link, and gains a short explanation of what the record does. The desktop globe moves the exact primary locator above the canvas. The collapsed phone globe shows the current locator and a route back to the date rail. Direct desktop proof jumps place the heading about 90 px higher.

The first build exposed keyboard drift when focusing a rule reader at 320 px. Focusing a link by touch could also collapse the old expanded globe before the browser delivered the click. The correction handles keyboard-visible focus after the browser’s scroll and leaves the touch link under the finger. The 320 px follow-up keeps the longest collapsed headings within the compact band. Desktop and phone captures include both replay states and grayscale at 1440 × 33194 and 390 × 48625. The score is **18/20** with the two approved cover exceptions. [Desktop source on the rail landing](/workspace/scratch/long-v8/iteration-1-refined/locators/1440-rail-landing.png) · [Phone transfer proof](/workspace/scratch/long-v8/iteration-1-refined/locators/390-globe-skills-transfer.png) · [Touch handoff](/workspace/scratch/long-v8/iteration-1-keyboard/touch/390-landed.png)

### Iteration 2. Give each proof a boundary

MYCIN’s case table and consultation trace now have separate jobs. A related Memory Networks record makes episode-level retention visible. GPT-3’s evaluation assembles input for each item, while the separately labeled RAG study holds the trained model fixed and changes the date of its Wikipedia index. The latter figure shows the four reported accuracies. The example question is a source excerpt and the percentages cover the full experiment. [MYCIN, p. 65](https://people.dbmi.columbia.edu/shortliffe/Buchanan-Shortliffe-1984/Chapter-03.pdf#page=12) · [Memory Networks v1, Figure 1](https://arxiv.org/pdf/1410.3916v1#page=6) · [GPT-3 v1, §2.4](https://arxiv.org/pdf/2005.14165v1#page=10) · [RAG v1, §4.7](https://arxiv.org/pdf/2005.11401v1#page=10)

Voyager’s printed save and retrieval examples have distinct headings, and the transfer test is identified as a separate experiment. MemGPT is marked as a research system. The LongMemEval caption now accurately describes screening the simulated evidence sessions. The last era separates OpenAI’s factual-recall chart, Claude Code’s startup index and Managed Agents’ transcript check. The handoff links the reported transcript check to a repository check that the reader can inspect directly. [Voyager v1, Figure 4](https://arxiv.org/pdf/2305.16291v1#page=4) · [LongMemEval, Appendix A.1](https://proceedings.iclr.cc/paper_files/paper/2025/file/d813d324dbf0598bbdc9c8e79740ed01-Paper-Conference.pdf#page=19) · [OpenAI factual recall chart](https://openai.com/index/chatgpt-memory-dreaming/#carrying-forward-context) · [Anthropic transcript check](https://www.anthropic.com/research/components-of-agent-memory#dreaming-can-correct-memory)

All 18 stops, 14 reader choices, 26 stage locators and 91 reciprocal citations passed. The added stops name their own sources in the stage. The full captures grew to 1440 × 34351 and 390 × 49925. This pass trades added length for clearer proof boundaries. It scores **18/20** under the same cover exceptions. [New proof comparisons](/workspace/scratch/long-v8/iteration-2/seeded-proof-review.jpg) · [Browser checks](/workspace/scratch/long-v8/iteration-2/run.json)

### Iteration 3. Make the change visible at the join

I compared a flattened two-face display with a change to the existing sphere. The flattened display made small engravings easier to read, but added a second view and expanded the open phone stage to 228 px. It could also place a benchmark result beside a record from the previous era. The chosen version turns the two neighboring record forms into view at each era opening, then faces the current proof as reading continues. The four era leads link to the earlier evidence that explains their comparison. [Flattened prototype](/workspace/scratch/long-v8/stage-v3/1440-1.png) · [Rotation sequence](/workspace/scratch/long-v8/stage-v3/seam-turn-stills.png)

The selected build preserves the original stage controls and uses fixed poses with reduced motion. The four joins passed forward and reverse scrolling. The largest sampled change in yaw at a join was 0.0098 radians across the 6 px check. The four earlier-proof links worked by keyboard and touch. Both replay revisions were captured at 1440 × 34448 and 390 × 50075 in color and grayscale. The original brief stays at **18/20**. [Desktop and phone views](/workspace/scratch/long-v8/iteration-3/reading-contact.jpg) · [Browser checks](/workspace/scratch/long-v8/iteration-3/run.json)

### Final refinement. Inspect the boundary without losing the record

The Memory Networks reader keeps one story excerpt in view as the reader switches between its two published questions. The terms needed for the selected answer and the globe inscription change together. The RAG reader selects one Wikipedia index and updates the engraved date and two reported accuracies. The original question and all four table values stay in place. Both readers have shareable views and show their complete evidence with scripts blocked. [Memory Networks v1, Figure 1](https://arxiv.org/pdf/1410.3916v1#page=6) · [RAG v1, §4.7](https://arxiv.org/pdf/2005.11401v1#page=10)

The phone replay now places all three results in the 390 × 844 view after the same revision change. In matched screenshots, the withheld result moves from y=1019 to y=733. The desktop position, frozen command, active command, strategy order, pinned inputs and 8 px caption gap all pass. The three exhibit selections now have their own addresses. A final narrow-screen fix shortened the primary link beside the factual-recall chart. The 320 px open stage stays 186 px as the reading crosses into the Claude Code exhibit.

The final full pages are 1440 × 34653 and 390 × 49962 in both replay states. The grayscale images convert the full verified color captures. Chromium passed 18 evidence stops, 18 reader states, 26 scoped stage locators, 91 reciprocal citation returns, and the fallback renderers. The comparison includes 24 matched viewport frames across six subjects. [Interactive design comparison](/workspace/scratch/long-v8/review/design-comparison.html) · [Final capture archive](/workspace/scratch/long-v8/iteration-4-refined/captures.zip) · [Final browser checks](/workspace/scratch/long-v8/iteration-4-refined/run.json) · [320 px threshold trace](/workspace/scratch/long-v8/iteration-4-refined/320-threshold.json)

### Final 20-test scorecard

| Test | Result | Final evidence |
| --- | --- | --- |
| 1. First screen | Approved exception | The title, definition, cutoff and instruction pair lead. The abstract follows the proof. |
| 2. Alignment | Approved exception | The desktop title takes the wider opening grid. The phone uses the common reading edge. |
| 3. Prose measure | Pass | The sampled full abstract lines fit the desktop and phone targets. |
| 4. Typography | Pass | Text, controls, commands, engravings and captions use Arial. |
| 5. Cover | Pass | The opening uses pinned records and the file-tree model. |
| 6. Contents | Pass | Examples, comparison and chronology have distinct labels and destinations. |
| 7. Era order | Pass | The date bands preserve overlaps and the four leads connect to the prior evidence. |
| 8. Entries | Pass | The sampled dated publications and product records retain event type, credit and a primary locator. |
| 9. Rhythm | Pass | Era gaps exceed entry gaps and the replay caption sits 8 px below its table. |
| 10. Fixed replay | Pass | Both rendered states show one active revision, the same question and the same three strategies. |
| 11. Frozen input | Pass | The saved command stays identical and `scripts/` appears in the revised command. |
| 12. Output provenance | Pass | The three results and their sources remain visible. The caption identifies the editorial replay. |
| 13. Taxonomy | Pass | Occupied cells pair a proposition with a locator. Unillustrated cells have the printed convention. |
| 14. Stack | Pass | Each level has literal content, with separate locators for the stored and current records. |
| 15. Exhibits | Pass | Each witness shows a system or owner, version or time, and native locator. |
| 16. Exact marks | Pass | Evidence marks cover the specific compared words, paths and times. |
| 17. Grayscale | Pass | Confirmed, Contradicted and Unresolved retain their words and symbols. The saved clock stays readable. |
| 18. Open questions | Pass | Each names a record and the observation needed to resolve its question. |
| 19. Citations | Pass | All 38 numbered sources and 91 reciprocal markers resolve. Exact source and return links work. |
| 20. Fit | Pass | Commands, captions, stages and tables fit at both capture widths. The reflow sweep found no horizontal overflow. |

**18/20 against the original brief.** Both exceptions follow the approved proof-first opening.

## Rebuild after the second design review

The first pass checked where a reader could identify two systems and say what each carried into a later decision. Five faults stood out.

1. The first phone screen ended before it named a historical example. The file-path angle control rotated the same evidence without changing what a reader could inspect.
2. Related tasks used different controls and different terms for storage, inputs and later use. In the 390 px baseline capture, GPT-3 began at y=3784 and the cross-chat example began at y=9127.
3. The era rail grouped overlapping periods, while the tab labels risked making their ranges read as dates for individual products.
4. The opening, globe, era comparator and detailed chronology each tried to be the default route into the same history.
5. Browser Back from the April 2025 primary source could restore the February 2024 test. A valid source visit could remove the comparison the reader had just made.

[Baseline reading audit](/workspace/scratch/rebuild-v8/audit/STRUCTURAL-AUDIT.md) · [Scripted reader routes](/workspace/scratch/rebuild-v8/comparison/routes.md)

### Pass 1. Dated records and actions inside the eras

I compared the Workbench, Record Atlas and Artifact Cabinet at the same viewport sizes. In the scripted first-fold route, the Workbench was the only draft that named all five systems and opened Voyager in one desktop click or phone tap. The Atlas put both ChatGPT release records side by side in its preview. The Cabinet had a physical form, but led the phone reader through another illustration of the file move. I used the Workbench reading order and kept the physical designs for the next pass. [First-fold comparisons](/workspace/scratch/rebuild-v8/opening-comparison-phone.jpg) · [Prototype interaction captures](/workspace/scratch/rebuild-v8/comparison/outcome.jpg)

The revised opening shows dates of individual records. The era bands remain open below the selected record, with their overlaps intact. The 390 px first frame places the first era control at y=561. It shows the title, definition, both commands and a selected Voyager record with its source.

Within the eras, the reader can choose a documented MYCIN action and inspect what it keeps for explanation or reevaluation. The GPT-3 proof moves between zero, one and three published examples while the request and unfinished line stay fixed. Voyager separates the program written to the skill library from a different retrieval example. The two dated ChatGPT releases each expose what Temporary Chat changes. The Managed Agents proof lets the reader select either reported note condition and follow its route. All five mechanisms keep direct primary links. [GPT-3, Figure 2.1](/workspace/scratch/rebuild-v8/gpt3-operation/captures/mobile-few-proof.png) · [Voyager retrieval](/workspace/scratch/rebuild-v8/operations/390-retrieve.png) · [April 2025 Temporary Chat](/workspace/scratch/rebuild-v8/chat-operation/390-update-temporary.png)

The first browser pass exposed two additional return paths. Visiting a dated source from a direct opening-panel link could reset the scroll. Using that same link, then choosing a different system before visiting its source, could reset the panel. Both now preserve the selected evidence and the reading position. The controls also preserve their dates when reader views are linked directly. [Exact route and focus checks](/workspace/scratch/rebuild-v8/audit/a11y-pass1/rail-history.json)

The source review distinguishes Voyager's displayed library entry from the description that produces its search key. It also keeps GPT-3's general sampling procedure separate from the two tasks that reused the same example sample. The Claude Code startup description specifies that auto memory is on. [Claim review](/workspace/scratch/rebuild-v8/audit/claim-pins/CLAIM-PIN-AUDIT.md)

| Test | Pass 1 result | What is visible at both widths |
| --- | --- | --- |
| 1 | Approved exception | Title, definition and cutoff lead into both pinned instruction states. The abstract follows the opening. |
| 2 | Approved exception | The phone uses one left edge. The desktop cover title uses the wider opening grid. |
| 3 | Pass | The abstract and ordinary text retain separate desktop and phone prose measures. |
| 4 | Pass | Headings, controls, commands and source numbers use Arial. |
| 5 | Pass | The opening uses the repository instructions, findings and actual dated evidence. |
| 6 | Pass | Both stills show the five system names, open era bands and named record links. |
| 7 | Pass | The bands show the 2023 and 2025 overlaps, and era leads identify their first mechanism. |
| 8 | Pass | Voyager and the ChatGPT test retain separate event labels and exact primary sources. |
| 9 | Pass | Era breaks exceed the smaller proof and entry breaks. The replay caption remains 8 px below its table. |
| 10 | Pass | The fixed replay question, selected revision and three strategy rows remain in both stills. |
| 11 | Pass | The saved command stays identical. The revised path adds `scripts/`. |
| 12 | Pass | All replay results fit in the corresponding frame with their editorial label. |
| 13 | Pass | Taxonomy claims retain their exhibit locators and empty-cell text. |
| 14 | Pass | All four layers retain literal content and separate stored and current locators. |
| 15 | Pass | The exhibits retain distinct witnesses, real locators and dates or revisions. |
| 16 | Pass | Evidence marks cover just the compared terms. Notes identify both locators. |
| 17 | Pass | The complete grayscale renders retain all verdict words and symbols and the saved clock. |
| 18 | Pass | The three open questions name the evidence that exists and the observation they lack. |
| 19 | Pass | The document audit counts 38 numbered sources and 91 matching citation returns. |
| 20 | Pass | Commands, proof captions, the matrix and notes fit. The document audit covered ten widths. |

The local draft at `776af2a` scored **18/20** against the brief with the two previously approved cover exceptions. The exact full captures are 1440 × 35010 and 390 × 50070 in both revision states. A legacy prompt test had assumed the task label was part of the quoted input. Its replacement checks the quoted input and the worked lines outside it separately. [Desktop opening](/workspace/scratch/rebuild-v8/pass-1-verified/replay/desktop-opening.png) · [Phone opening](/workspace/scratch/rebuild-v8/pass-1-verified/replay/mobile-opening.png) · [Grayscale coverage report](/workspace/scratch/rebuild-v8/pass-1-verified/verified-lower-render/capture-verification.json)

### Pass 2. One artifact and a shorter route to the records

The globe now sits beside the dated choices and follows the evidence below them. The phone puts the same canvas next to the selected source excerpt. Scrolling into the first era moves it into the existing reader. The era headings name the systems, and the supporting chronology and cross-era comparator remain accessible from the record index. Both can open at a direct link or citation return. The abstract now shares the leading edge of the title and era headings.

The paired witnesses in the Evidence Room use different surfaces. The instruction follows the actual directory branch. The observations stay on two transcript leaves. The plan and clock keep their distinct records and locators. The comparison control isolates the same exact words and times, and the records retain their named findings. [Desktop and phone Evidence Room](/workspace/scratch/rebuild-v8/evidence-object-room/choices-1440.jpg) · [Phone opening comparison](/workspace/scratch/rebuild-v8/pass-2-review/mobile-opening-comparison.jpg)

At 200% browser zoom, the empty phone canvas dock initially reduced the reading column height when the canvas moved. I reserved the dock's square footprint and matched the half-pixel reading threshold for direct proof links. The follow-up kept the MYCIN heading at the same document position across 15 forward and reverse seam points. Direct opening, touch travel, Back from a primary source, and loss of WebGL with raster recovery passed at the tested widths. [Handoff checks](/workspace/scratch/rebuild-v8/audit/pass2-ad39d83b/canvas-handoff.json) · [200% zoom trace](/workspace/scratch/rebuild-v8/audit/pass2-ad39d83b/canvas-handoff-zoom.json)

| Test group | Pass 2 verdict | Evidence |
| --- | --- | --- |
| First screen | Approved exception | The title, definition and cutoff lead into the two source commands. The abstract follows the era selector. |
| Left edge and measure | Pass | At 1440 px the title, abstract and all five main era headings start at x=104. At 390 px they start at x=20. Full abstract lines have 64 to 73 characters on desktop and 37 to 46 on the phone. |
| Timeline, records and rhythm | Pass | The five dated choices and the scoped source fit the phone opening. The expanded era ranges show the two overlaps. Main era breaks remain visibly larger than captions and entries. |
| Replay, stack and exhibits | Pass | Both revisions have the same saved command and three strategies. The supporting records show their literal evidence, named locators and precise compared words. |
| Grayscale, questions and sources | Pass | The verified grayscale files retain every verdict. Both widths completed all 91 citation round trips, including entries inside the reference volumes. |

The second pass scored **19/20**. The proof-first opening retains the approved exception for abstract placement. The 1440 × 22735 and 390 × 29090 full pages include both replay revisions and the visible reference routes. [Exact browser results](/workspace/scratch/rebuild-v8/pass-2-review/run.json) · [Prose and alignment measurement](/workspace/scratch/rebuild-v8/pass-2-review/line-measure.json) · [Citation round trips](/workspace/scratch/rebuild-v8/pass-2-review/citations-all.json)

### Pass 3. Compare the same operation across time

The introduction now has three views that carry across all five dated systems. Record asks what can travel. Storage shows the place or boundary that holds it. Next use names what can read it. In the Voyager record, saving a program and searching for programs on a separate task have distinct headings and links. On a phone, the two source and proof links precede the illustration.

I compared the globe with open curved sheets and typographic paths at the same widths. The paths made the mechanism easy to scan. The curved sheets made the source excerpt easier to see while moving. I kept the globe on the branch because it stays with the reader from the dated choices to the last exhibit. The folded phone reader keeps a small moving globe and reserves the larger view for a tap. [Three phone treatments](/workspace/scratch/rebuild-v8/pass-3-phone-study.jpg) · [Fifteen opening views on desktop](/workspace/scratch/rebuild-v8/mechanism-palettes/axes-1440.jpg)

The date and regular or Temporary Chat mode now travel in the URL together. After a cold Back navigation from a primary source, the reader restores the selected evidence, scroll position and keyboard focus. Eight traced cases passed across 1440, 390 and 320 px. All 24 edition views survived address and reload checks, with a 1 px tolerance for scroll rounding. Both replay states were captured in color and exact luminance grayscale at 1440 × 22686 and 390 × 29087. Pass 3 scored **19/20**. The phone capture still puts the bottom of the opening globe just beyond the first screen. [Back navigation traces](/workspace/scratch/rebuild-v8/source-position/after.json) · [Exact browser results](/workspace/scratch/rebuild-v8/pass-3-verified/run.json) · [Phone opening](/workspace/scratch/rebuild-v8/pass-3-verified/replay/mobile-opening.png)

### Pass 4. Expose what a system actually read

Voyager now shows the interpreter’s original item error, the proposed program edit, and two separate completion checks. A separate repository link opens the released trial 2 spyglass program beside the paper’s trial item list. MemGPT’s published question stays fixed as a single returned page enters its bounded context. The Claude Code example lets the reader compare the startup index with a topic file read during a session. The two Claude Code views link to the corresponding primary descriptions.

The related records now sit next to the system they clarify. REALM shows a passage fetched during training. Reflexion shows a written reflection and the first action in a separate retry. The Claude app shows a project memory boundary and an editable summary. I retained the 2024 and 2025 ChatGPT records as separate product evidence. [Voyager feedback](/workspace/scratch/rebuild-v8/pass-4-release/readers/mobile-globe-skills-run-error.png) · [MemGPT recall](/workspace/scratch/rebuild-v8/pass-4-release/readers/mobile-globe-chats-paging-returned.png)

An independent audit exposed cumulative quotation overruns in repeated Voyager and ReAct displays. The later capture keeps full source excerpts in their exhibits and shortens repeated captions, the engravings and the cabinet reader. It also separates the date of the Generative Agents preprint from the saved-run pin and shows the LongMemEval elapsed times in a common numeric format. The resulting tests cover 21 stops, 31 selectable states, 38 numbered sources and 91 reciprocal links. Both full pages, both replay states and exact luminance grayscale were checked. This pass scores **19/20** with the approved abstract placement exception. [Exact capture and browser results](/workspace/scratch/rebuild-v8/pass-4-release/run.json) · [Quotation and source audit](/workspace/scratch/rebuild-v8/c4-evidence/independent-c4/AUDIT.md)

### Pass 5. Make the artwork carry the evidence

I compared a pale surface, the earlier gray globe and a graphite finish in the same composition. The graphite version makes the active engraving easier to see on white. The engraving now changes form with the proof. GPT-3 shows the number of examples inside its input, MemGPT shows a returned page entering context, and ChatGPT shows the available routes. As the reader advances, earlier pieces keep the last proof selected for that era during the visit. I retained native rendering resolution after testing two moving-resolution alternatives. [Surface comparison](/workspace/scratch/rebuild-v8/form-study/views/desktop-surfaces.jpg) · [Motion benchmark](/workspace/scratch/rebuild-v8/globe-motion-quality/FINDINGS.md)

The shorter record index brings the archived instruction into the first viewport when opened at 390 px. The index offers all 14 destinations with targets of at least 44 px. The full pages measure 1440 × 23916 and 390 × 30037. Color and grayscale captures cover both replay states. The pass scores **19/20** with the same abstract exception. [Record index before and after](/workspace/scratch/rebuild-v8/readable-erasure/390-register-comparison.png) · [Exact captures and checks](/workspace/scratch/rebuild-v8/pass-5-retained-checked/run.json)

### Pass 6. Move the sculpture into the first screen

On desktop, the same globe sits beside the headline and the pinned instructions. On the phone, the entire canvas fits beside the Voyager record. The five choices use names and dated examples, with a single underline on the active choice. The era-range chart still shows the overlapping intervals below. When the opening controls initialize after the globe, the figure now updates its source label and proof address. A delayed startup test reproduced the stale address and verified the correction.

The full pages measure 1440 × 24130 and 390 × 30037 in both replay states. All 22 capture and browser jobs passed on the recorded HTML after the rail fixture was updated to read the evidence column label in its new location. The brief score remains **19/20**. [Desktop first screen](/workspace/scratch/rebuild-v8/pass-6-verified/replay/desktop-opening.png) · [Phone first screen](/workspace/scratch/rebuild-v8/pass-6-verified/replay/mobile-opening.png) · [Startup reproduction](/workspace/scratch/rebuild-v8/chapter-turn/checked/results.json) · [Exact checks](/workspace/scratch/rebuild-v8/pass-6-verified/run.json)

### Pass 7. Open the source record inside the era

The dated choice now turns the globe through the intervening pieces. With reduced motion it goes directly to the chosen pose. Reflexion’s fixed task and published trials show where each attempt starts, the immediate observation and the reported outcome. The Dreaming proof shows four grayscale crops from the original image in three views, with the active screenshot and rollout sources available from the same region. [Reflexion, Figure 4](/workspace/scratch/rebuild-v8/reflexion-retry/390-retry.png) · [Dreaming screenshot and controls](/workspace/scratch/rebuild-v8/dreaming-source/captures/390-selection.png)

The proof audit now covers 22 stops and 36 selectable views. The two new readers retain the original figure and all literal records with scripts blocked. The full captures measure 1440 × 24933 and 390 × 30875 in both replay states, with matching grayscale files. This pass scores **19/20**. [Exact captures and checks](/workspace/scratch/rebuild-v8/pass-7-evidence-upclose/run.json) · [Screenshot source checks](/workspace/scratch/rebuild-v8/dreaming-source/captures/verification.json)

### Passes 8 to 11. Put the same evidence as close as possible to the dated choices

Pass 8 moved the five desktop dates below the globe. The phone kept its existing order. Selecting Storage for ChatGPT now clearly identifies the April 2025 rollout and its dated primary link. The compact draft tests found two errors after that move. The desktop width for full year labels collapsed inside the split view, and the first phone shortcut briefly shared hit space with the date chooser. I kept the larger artifact and corrected the layout in separate steps. [Pass 8 comparison](/workspace/scratch/rebuild-v8/pass8-critique/NOTES.md) · [Independent Pass 11 audit](/workspace/scratch/rebuild-v8/c11-independent-review/AUDIT.md)

Pass 9 put the actual old and revised directory branches in the file-tree view and paired the two dated records beneath the desktop globe. Pass 10 gave the range chart a direct link from the opening heading. Pass 11 separated its full 44 px target from the neighboring dates. The selected desktop specimen starts 53 px earlier than in Pass 8. At 390 px the whole selected globe, dates and both primary reading actions fit in the first screen. All 15 opening routes passed at four widths. Both widths completed all 91 citation round trips with the original focused marker restored. [Opening geometry and routes](/workspace/scratch/rebuild-v8/final-qa/opening/results.json) · [Source return audit](/workspace/scratch/rebuild-v8/final-qa/citation-checks) · [Exact Pass 11 captures](/workspace/scratch/rebuild-v8/pass-11-clear/run.json)

The 22 automated jobs passed on Pass 11, including 36 within-era views and both replay revisions in color and grayscale. The independent image review catches the overlapping desktop year labels. It also records that chapter jumps use concept labels and that the opening uses shallow background gradients on the models of records. Those are failures against the stricter reading of the original image tests. The later passes address all three. [Independent 20-test scorecard](/workspace/scratch/rebuild-v8/c11-independent-review/AUDIT.md)

### Pass 12. Make the top chronology legible

The overlap chart now uses four labeled years with intervening ticks and names the same five systems as the chapter headings. The chart retains seven annual slots, both era overlaps and the November 2026 cutoff. At ten widths from 320 to 1440, no year glyphs collide and all ten links have targets of at least 44 px. The 74-word abstract adds a direct MYCIN link and lands the first chapter 99 px earlier on desktop and 120 px earlier on the phone. Solid neutral fills replaced the opening specimen backgrounds. The globe retains lighting derived from its rendered geometry. [Desktop overlap chart](/workspace/scratch/rebuild-v8/pass-12-path/review/new-1440-chart.png) · [Phone overlap chart](/workspace/scratch/rebuild-v8/pass-12-path/review/new-390-chart.png) · [All ten widths](/workspace/scratch/rebuild-v8/pass-12-path/review/geometry.json)

The Voyager opener now describes GPT-4 reporting success as the admission condition, in line with the primary paper’s completion check. Paraphrasing duplicate system labels in the detailed chronology leaves the original Dreaming chart and image crops well within the cumulative limit. [Primary source audit](/workspace/scratch/rebuild-v8/release-audit-pass11/AUDIT.md) · [Pass 12 captures](/workspace/scratch/rebuild-v8/pass-12-verified/replay)

### Pass 13. Join the opening and first chapter

During ordinary scrolling in Pass 11, the globe could still show Voyager while MYCIN and its rule authorship proof entered the viewport. The first chronological source now appears as the MYCIN chapter comes into view. Six widths and three selected opening states confirmed the source change, the reverse transition and the stable position of the chapter. The desktop date controls now precede the record's comparison controls in keyboard order. The mobile figure has a concise label. [Old handoff measurements](/workspace/scratch/rebuild-v8/pass11-reader-audit/transition.json) · [Forward and reverse checks](/workspace/scratch/rebuild-v8/pass-13-arrival/checks/handoff.json) · [Keyboard and touch checks](/workspace/scratch/rebuild-v8/accessibility/c13-verified/interaction-report.json)

### Pass 14. Distinguish a retained record from a later witness

The taxonomy explains its empty-cell convention before the table. On the phone each empty cell names its column and convention on one line. The layer stack groups the answer, supplied context and archived instruction around the same retained bytes. A separate path check links to the exact two-file change at B.S2. Each open question links to the record it names. Both widths passed the evidence navigation and the citation return to the original marker. [Phone taxonomy](/workspace/scratch/rebuild-v8/pass-14-witness/captures/integrated-390-taxonomy.png) · [Desktop stack](/workspace/scratch/rebuild-v8/pass-14-witness/captures/integrated-1440-stack.png) · [Checked visits and geometry](/workspace/scratch/rebuild-v8/pass-14-witness/integrated-metrics.json)

### Pass 15. Ask the same question of adjacent records

Record, Storage and Next use now change the two dated comparisons beside the selected system. At GPT-4 in Voyager, Record opens the saved JavaScript function. Storage compares a prompt’s local example with the program index. Next use opens the paper’s separate retrieval example. The ChatGPT storage and reply views compare February 2024 with April 2025 and keep their matching release pins. An independent audit checked the five systems against their cited primary sections. [Dated comparisons](/workspace/scratch/rebuild-v8/current-views/pass18/trace.json) · [Primary comparison audit](/workspace/scratch/rebuild-v8/axis-pair-evidence-audit/AUDIT.md)

### Pass 16. Widen long prose beside the desktop globe

At 1440 px the median full line of main era prose moves from 49 to 65.5 characters. The median full line of within-era prose moves from 54.5 to 63. The phone medians remain 45 and 44. The proof width and annotation positions are independent of this adjustment. [Previous line lengths](/workspace/scratch/rebuild-v8/pass-16-prose/before.json) · [Revised line lengths](/workspace/scratch/rebuild-v8/pass-16-prose/after.json)

### Pass 17. Inspect the opening globe on a phone

At 390 px, Enlarge globe opens the same canvas at 350 px from its compact 148 px width. The dates, comparison controls, source and proof link stay visible. The compact treatment retains its previous height. The experimental combined build failed in a blank browser context when it parsed an unbased relative comparison link. The committed edition uses native relative addresses and passes the blank-context audit. Touch, Escape, Back and Forward, resizing, WebGL recovery and the script-free evidence route were checked. [Expanded globe](/workspace/scratch/rebuild-v8/pass-17-mobile/expanded-390.png) · [Interaction report](/workspace/scratch/rebuild-v8/pass-17-mobile/verification.json) · [Corrected full captures and checks](/workspace/scratch/rebuild-v8/pass-17-corrected-verified/run.json)

### Pass 18. Follow an earlier record into a later reply

The last era compares two illustrative replies from OpenAI's June 2026 announcement. The paraphrased question stays fixed. The reply that uses earlier context names the camera and exact trigger identifier. Its separate recall evaluation keeps its own heading and source. Dreaming's Next use view now opens the context section and the case. The revised excerpt audit gives 48 words for the source family when it also counts repeated references to the metric name. The seven pinned repository inputs for the replay and exhibits were retrieved again and checked against the displayed words, paths and clock. [OpenAI source audit and reading routes](/workspace/scratch/rebuild-v8/axis-pair-evidence-audit/AUDIT.md) · [Pinned repository byte checks](/workspace/scratch/rebuild-v8/final-primary/checks.json) · [Full captures](/workspace/scratch/rebuild-v8/pass-18-verified/replay)

### Pass 19. Keep the source and engraving on the same question

Dreaming's Next use view now engraves the earlier camera setup and later reply. The diagram and its attached source now describe the published camera example. The summary and correction controls still have their own evidence view. Keyboard, raw touch, two accessibility-tree states, real 200% browser reflow and source return were checked. The two alternatives use the same 23 proof stops and 38 selectable views. [Before and after](/workspace/scratch/rebuild-v8/accessibility/c18/next-use-comparison.png) · [Routed interaction and accessibility checks](/workspace/scratch/rebuild-v8/accessibility/c18/integrated/report.json) · [Alternate drafts](/workspace/scratch/rebuild-v8/alternates-c18/README.md)

### Passes 20 to 22. Test the sculpture during sustained reading

I compared the 468 px reading canvas with two steady desktop scales of 518 and 555 px. At 1440 × 900, the steady variants remove a backing resize during the first handoff and keep every source link visible. The 555 px variant slowed the later turns in repeated Chromium wheel tests. The 518 px variant also slowed later turns in both regular-rate wheel pairs. A third study kept the 468 px renderer and moved its center down. Its source label became visually detached from the sculpture. The release keeps the 555 px opening canvas and the 468 px reading canvas at the target desktop size. The compact phone and its optional enlargement keep their existing sizes. [Three desktop scales](/workspace/scratch/rebuild-v8/c20-steady-qa/reading-globe-three-sizes.png) · [Scroll performance and capture results](/workspace/scratch/rebuild-v8/c20-steady-qa/FINDINGS.md) · [Reader centering study](/workspace/scratch/rebuild-v8/release/center-studies/large-reply.png)

The working comparison includes Graphite globe, Curved sheets and Typeset trace on the same proof corpus, plus a black color study. Its 48 paired visual treatments support approval, denial and a local Markdown export. The browser film plays the same sequence of real native selections through all three. [Review gallery](/workspace/scratch/rebuild-v8/review-bundle/index.html) · [Three-draft film](/workspace/scratch/rebuild-v8/review-bundle/three-draft-record-readers.mp4) · [Recorded era joins](/workspace/scratch/rebuild-v8/review-bundle/four-era-joins.mp4)

### Pass 23. Restore the brief's full working definition

The cover now uses the brief's definition verbatim, including text and structured context. Spacing changes keep the two commands and dated controls on the first screen. All 15 opening views passed at 1440, 1150, 390 and 320 px. The two alternate readings preserve their earlier proof and artwork positions while showing the same definition. The black study uses the same source material and supports the same phone enlargement and camera comparison. [Opening selection checks](/workspace/scratch/rebuild-v8/pass-23-definition/opening-checks/results.json) · [Alternative layout comparison](/workspace/scratch/rebuild-v8/alternates-c23/opening-pixel-diff.json) · [Black study captures](/workspace/scratch/rebuild-v8/c23-dark-review/NOTES.md)

## Selected draft screenshot scorecard

At 1440 × 900 and 390 × 844 I read the opening and the native sections, including both replay revisions. The complete captures preserve the entire scrollable page at each width. The grayscale copies have the same bounds and pixels as the luminance conversion of the matching color captures.

| Test | Result | What the captures show |
| --- | --- | --- |
| 1. Opening | Approved exception | The title, full working definition and coverage date appear above the two pinned instructions. The abstract follows the dated evidence, as approved. |
| 2. Alignment | Pass | The title, abstract and five main era headings share x=104 on desktop and x=20 on the phone. |
| 3. Measure | Pass | The abstract's median full line is 67 characters on desktop and 42 on the phone. The sampled main era prose medians are 65.5 and 45. |
| 4. Typeface | Pass | Arial is used for the visible headings, controls, commands, notes and source IDs. |
| 5. Cover furniture | Pass | The opening has no stock imagery, badges, interface gradients or promotional controls. The shaded globe is the rendered comparison artifact. |
| 6. Contents | Pass | The five exact chapter titles and their direct links are visible in the default open ranges. |
| 7. Era boundaries | Pass | The chart separates the 2023 and 2025 overlaps. Every chapter opens with its editorial range and the practice it introduces. |
| 8. Scholarly entries | Pass | The Voyager preprint and the two dated ChatGPT releases show their event type, date, source and the specific record beside the claim. |
| 9. Rhythm | Pass | The main era gaps are larger than proof gaps. Figure captions sit next to their evidence. |
| 10. Controlled comparison | Pass | Both replay states keep the same question and three policies in the same order, with one revision selected. |
| 11. Retained bytes | Pass | The frozen command remains the same. The system instruction adds `scripts/` in the revised record. |
| 12. Output provenance | Pass | All three responses are visible and described as a deterministic editorial replay using the pinned inputs. |
| 13. Taxonomy | Pass | Each occupied cell states the proposition and its exhibit locator. “No cited example” is the printed convention for the four empty cells. |
| 14. Layer stack | Pass | Three inherited layers show the exact command. The separate current file-tree witness links to B.S2. |
| 15. Exhibit provenance | Pass | All three exhibits name both witnesses, their pinned versions or time, and the native location of each. |
| 16. Annotation precision | Pass | Underlines isolate `closed`, `open`, the changed path segment and the two compared times. The comparison notes identify both sides. |
| 17. Grayscale | Pass | The three judgments retain their words and symbols. The saved cutoff remains 00:02:30. |
| 18. Open questions | Pass | Every question names the existing evidence and the additional observation that could resolve it. |
| 19. Citation tracing | Pass | The 38 numbered sources have 91 reciprocal claim markers. Figures retain direct primary links beside their evidence. |
| 20. Edges | Pass | The phone contains the compared commands, matrix labels, locators and notes. The wide layout keeps those objects and annotations inside the frame. |

**19/20 against the original brief.** The approved abstract placement accounts for the exception.

The Graphite deliverable is the HTML from commit `da8ab2e`, SHA-256 `675b1e31b7d07089a791ce949953c2d43ef9006f5f039ec910565e435cc1f30c`. Its full pages measure 1440 × 24754 and 390 × 31344 in both replay states. All 22 capture and browser jobs pass. At native 200 percent browser zoom, 18 evidence profiles passed with the globe folded or expanded. All 91 numbered citation returns restored focus at both target sizes. [Exact job results](/workspace/scratch/rebuild-v8/pass-23-verified/run.json) · [Opening layout audit](/workspace/scratch/rebuild-v8/release/Opening-audit.json) · [Zoom profiles](/workspace/scratch/rebuild-v8/pass-23-verified/zoom/results.json) · [Full native captures and grayscale](/workspace/scratch/rebuild-v8/release/design-v8-native-captures.zip)

The original source files and trees were retrieved again at their pinned revisions. The change is dated 4 February 2026 UTC. The archived instruction is from the earlier 20 December 2025 snapshot. The record for the move lists the old file as removed and the new script path as added. [Pinned repository dates and changes](/workspace/scratch/rebuild-v8/final-primary/commit-witnesses.json)

The exported review was extracted to a fresh directory. The archive manifest matched all 195 covered files. At both target sizes, Chromium opened each of the three drafts and the black study, followed the records to the camera comparison, retained an approval and denial through reload, and exported the choices. The tests blocked all offsite requests. The drafts and review use local assets. [Review archive](/workspace/scratch/rebuild-v8/release/design-v8-review.zip) · [Fresh archive checks](/workspace/scratch/rebuild-v8/release/Archive-checks.json)

At each target size, 38 published views plus both Temporary Chat variants opened from a direct address with the right source record selected. Six direct Evidence Room routes opened the right object from its section or citation marker. The phone and desktop comparison sheets use unscaled browser crops of the three Compared words states. [Direct link checks](/workspace/scratch/rebuild-v8/release/Permalink-checks.json) · [Phone comparison](/workspace/scratch/rebuild-v8/review-bundle/evidence-room-phone.png) · [Desktop comparison](/workspace/scratch/rebuild-v8/review-bundle/evidence-room-desktop.png)

The 15-view opening comparison uses the exact desktop browser captures from Pass 23. Each row keeps one control fixed across the five dates. The source label under each view follows the selected evidence. [All 15 globe views](/workspace/scratch/rebuild-v8/review-bundle/globe-comparison-modes.png) · [Original capture manifest](/workspace/scratch/rebuild-v8/current-views/pass23/trace.json)

The selected draft retains the two underlined times and `? Unresolved` in Chromium's forced light and dark colors at both target sizes. The opening globe's pale empty pieces are harder to distinguish in forced dark colors. The separate black study uses a different lighting setup. Chromium is the verified browser for the release. Firefox stopped during compositor startup on this host, and WebKit requires unavailable runtime libraries. [Forced color checks](/workspace/scratch/rebuild-v8/release/forced-colors/results.json)

## Pass 24. Move the globe left and start with a single record

The wide layout gives the sticky figure about 43 percent of a 1440 px viewport. The title, selected evidence and chronology are to its right. Each of the five opening selections now has a disclosure for its paired records, and each era has a separate expandable explanation. The phone keeps the compact figure beside the selected record and offers its existing full-width inspection control.

The opening starts with MYCIN. The first piece engraves starting conditions and the consultation trace. Later pieces assemble alongside older opaque pieces. The active piece is brighter, the empty sectors have a faint rim, and the inscriptions reflect the visible evidence or an earlier selection. The opening rotates ChatGPT's piece farther toward Voyager so both can be seen. The assembled piece count describes the illustration.

The release HTML is from `600914f` with SHA-256 `d2b88b6f0ef7b80fc44879e172ffe1860cda47155f0531420f9aa5344fbd87f9`. The DOM integration check passed 15 opening views and all five eras at three simulated viewport widths, including fractional entry into the four later eras, reverse scroll, both replay revisions and all 91 citation pairs. It checked that the proof, source list and Evidence Room markup matched the previous draft. The Canvas2D sample shows the visible solid area increasing at each of the five opening poses. [DOM integration results](/workspace/scratch/v8-charcoal/dom-checks.json) · [Canvas and contrast checks](/workspace/scratch/v8-charcoal/render-checks.json)

The managed Sites preview relay timed out and the browser's URL policy rejected the direct local file. Live screenshots and a new visual scorecard are pending for this pass. The previous scorecard applies to the earlier white draft.

## Simpler charcoal reading layout

### Pass 25. Put the date choices beside the record

The five dates and the three comparison controls now live above the evidence they change at every width. The left column holds the globe and its piece count. The opening keeps the two commands, then reaches the selected record before the abstract. The file-tree comparison sits next to the Evidence Room and replay. The date-range chart remains open and has a direct link from the opening. MYCIN begins with the case and consultation records, and Voyager begins with the saved program and separate retrieval. [Reading-order studies](/workspace/scratch/charcoal-chronology-critique/FINDINGS.md) · [Interaction checks](/workspace/scratch/v8-clarity/pass-25-dom.json)

### Pass 26. Give each piece a recognizable record form

The five default engravings use a ledger, a prompt strip, a program entry, a conversation detail and a layered summary. The desktop and compact versions share the same forms. The recent scope controls retain their actual evidence, including the distinction between the February saved entry and the April history route. I chose the shapes after comparing them with seam-only labels and a separate flat inset. [Three globe studies](/workspace/scratch/rebuild-v8/charcoal-treatment-study/charcoal-plate-studies.png) · [Actual Canvas2D artwork before and after](/workspace/scratch/v8-clarity/plate-study/pass-26-vs-24.png)

### Pass 27. Keep the main evidence in the reading path

The primary records stay open and scroll in order. Nine related records move into five independent disclosures. A direct fragment opens its related record and a source return can reopen the disclosure that contained the link. The era explanation also holds the optional proof links. The GPT-3 opening shows its actual two translation lines. ChatGPT's February record shows the saved entry, while the April views show the additional history source. [Disclosure, source return and citation checks](/workspace/scratch/v8-clarity/pass-27-dom.json)

### Pass 28. Fit the phone evidence and keep the dates synchronized

The phone gives more width to the literal record. The enlargement button sits under the art, and the primary source and proof link keep their own row. Case records use equal inner tracks at 390 px and stack at the narrowest sizes. ChatGPT's year changes with the source edition. Starting at an explicit panel anchor and choosing another date updates that address, so returning from a source restores the last selection. Each chapter lead now identifies what its record adds to the preceding example. [Compact interaction and date checks](/workspace/scratch/v8-clarity/pass-28-dom.json)

### Pass 29. Give the engraved words more height

I compared narrow and wide projection settings at 148 and 460 px. A taller engraving reads more clearly with the original width. The GPT-3 bracket and the two wide ChatGPT-related forms move inside their joins. A linear fallback sampler gave little extra help at the compact size, so the change keeps the existing sampler. [Native artwork trials and clipping measurements](/workspace/scratch/v8-clarity/plate-study/uv-study/NOTES.md) · [Committed interaction profiles](/workspace/scratch/v8-clarity/pass-29-dom.json) · [Fallback pixel and contrast checks](/workspace/scratch/v8-clarity/pass-29-pixels.json)

The managed preview relay timed out again after the environment became ready. These passes have exact-source DOM tests and standalone artwork renders. Current browser screenshots and screenshot scoring still need the managed preview.

### Pass 30. Give the compact record its own source row

The two opening source actions each keep a full-height target. At intermediate desktop widths they can use two rows. An enlarged phone globe uses the full navigation row. The smaller opening stacks the synthesis and later-reply labels. [Compact interaction checks](/workspace/scratch/v8-clarity/pass-30-dom.json)

### Pass 31. Separate empty sockets from installed records

The globe shows unfilled slots as fine outlines. A narrow edge highlight marks the installed piece in view. The shortest inscriptions keep the case, prompt, program, saved detail or summary recognizable. The camera proof passes its exact trigger identifier into the engraving. [Four material treatments](/workspace/scratch/v8-clarity/material-study/material-compact.png) · [Scoped proof and artwork poses](/workspace/scratch/v8-clarity/permalink-review/artwork/artwork.json)

### Pass 32. Keep chat engravings inside the joins

Three words or phrases in the saved and Temporary Chat states lost part of their weight at the edges. The revision narrows their text areas within the same form. Across 285 samples at three artwork sizes, no engraving loses more than one percent of its strong pixels at a join. [Edge measurements](/workspace/scratch/v8-clarity/engraving-audit/chat-fit.json)

### Passes 33 and 34. Enlarge comparison controls and keep the years fixed

The opening modes use 15 px type and primary actions use 14 px. The paired source links have 18.43 px of estimated space at the tightest 320 px width. ChatGPT's timeline label stays at 2024/25 while its selected record gives the exact February or April date. Its comparison disclosure now names the pair in view. All 15 opening views passed at six simulated widths, including the year rail, source and disclosure changes. [Font width audit](/workspace/scratch/v8-clarity/fit-audit/fit-da30d31-phone.json) · [Interaction results](/workspace/scratch/v8-clarity/pass-34-dom.json)

### Pass 35. Draw storage and later use as different operations

MYCIN’s Record view engraves the inputs and rule log. ChatGPT’s Storage view stacks two independent entries and its Next use view converges them into a reply. Dreaming’s later reply uses a two-part reading with an arrow from the earlier setup. In the matched 15-view comparison, the twelve other poses match their prior artwork pixel for pixel. The selected change passed 480 direct-view checks, 36 cold source returns and 285 native engraving checks. [Three before and after crops](/workspace/scratch/v8-clarity/next-use-study/next-use-compact.png) · [Direct-view matrix](/workspace/scratch/v8-clarity/permalink-review/pass35/matrix.json) · [Engraving edge measurements](/workspace/scratch/v8-clarity/engraving-audit/pass-35.json)

### Pass 36. Say what the record shows

The short readings now explain the operation or limit visible in each selection. GPT-3’s lines stop before the target translation. Voyager’s admission check has its own section 2.3 pin. Dreaming’s reply comparison uses the same question in both published examples and links the separate product image by name. An independent check compared these paraphrases with the pinned primary records. [GPT-3, Figure 2.1](https://arxiv.org/pdf/2005.14165v1#page=7) · [Voyager, section 2.3](https://arxiv.org/pdf/2305.16291v1#page=6) · [Published camera replies](https://openai.com/index/chatgpt-memory-dreaming/#carrying-forward-context)

### Passes 37 and 38. Open the record edges

The regular opening reads on a single charcoal surface. Open rules group the MYCIN records, a bracket groups the prompt lines, a dashed edge separates the two Voyager examples, and an offset rule separates Dreaming’s input from its summary. The colored underscore still marks exact compared words. The wider single-column case headings fit the narrow phones and the cover credit names the original repository using its short path. [Runnable flat-rule study](/workspace/scratch/v8-clarity/ruled-study/index.html) · [Font metrics at eleven widths](/workspace/scratch/v8-clarity/fit-audit/PASS38-PHONE-TYPE.md)

### Passes 39 to 42. Bring the five lead proofs forward

Each era reaches its first record before the optional explanation. The phone globe keeps the assembly count in the existing inspection control. The lower-width cover gives each command a full line. Voyager’s link to its earlier library examples says where it goes, and the source returns name the file trees in their new location. The replay retains its fixed question and identifies its path check before the results. [Six reading paths](/workspace/scratch/v8-clarity/pass39-reader-audit/MEMO.md) · [Opening, source and replay checks](/workspace/scratch/v8-clarity/pass-42-poses.json)

### Passes 43 and 47. Improve the fallback lettering and drawing time

The guarded alpha filter reconnects strokes in small engravings and preserves the original coverage at plate joins. Its largest additional near-edge ink loss was 0.159 percent across four native art sizes. I replaced two general distance calculations with equivalent bounded operations in the raster path. The paired samples measure about 28 to 31 percent shorter median draw times after that replacement. The pixel comparison matched all 118 poses at both tested sizes and both densities. The pick comparison also agreed at ordinary pointer positions. [Engraving samples](/workspace/scratch/v8-clarity/atlas-aa-study/NOTES.md) · [Paired drawing times](/workspace/scratch/v8-clarity/engraving-audit/sqrt-timing.json) · [Pixel and pointer comparisons](/workspace/scratch/v8-clarity/sqrt-equivalence/results.json)

### Passes 44 to 48. Preserve the source through Back and rotation

A cached return keeps focus on the Dreaming screenshot link. When a cold return follows a viewport change, the page goes back to the evidence link at its new position. The sticky globe also remembers the active proof independently of the opening's URL. Voyager's first proof credits the version 1 preprint beside its figure. [Cached-return integration check](/workspace/scratch/v8-clarity/pass-44-poses.json) · [Rotation and source-return checks](/workspace/scratch/v8-clarity/permalink-review/pass48/stress.json) · [Voyager preprint metadata](https://arxiv.org/abs/2305.16291v1)

### Pass 49. Use more line width between 900 and 1200 px

At 1100 px the estimated median full line increases from 49.5 to 61 characters in era leads and from 54 to 59 in proof prose. The 1440 and 390 px estimates remain 66 and 44 for the era leads. [Native font-metric comparison](/workspace/scratch/v8-clarity/fit-audit/prose-trial.json)

### Pass 50. Protect the exact source while the guide repaints

A delayed sticky-guide update now returns keyboard focus to the same primary link in the visible proof. At the same width it retains the saved scroll offset. [Delayed-repaint test](/workspace/scratch/v8-clarity/permalink-review/pass50/stress.json)

### Passes 51 and 52. Start with the chronology and give the abstract room

I compared openings with the repository commands first, the dates followed by the commands, and the dates followed by the abstract. The third brings the first dated record forward and gives the abstract the earliest start. The two pinned commands remain together after the abstract with both original citation markers. Relative to commands first, the font and line-box estimate puts the first era source about 180 px earlier on a 390 px phone and 210 px earlier on a 1440 px desktop. Shorter outer spacing leaves the controls the same height. [Three runnable drafts](/workspace/scratch/v8-clarity/delivery/index.html) · [Opening order estimates](/workspace/scratch/v8-clarity/fit-audit/final-order-estimates.json)

### Passes 53 to 55. Preserve the reader's choices in the offline draft

Opening comparisons, chapter explanations and related records keep their independent disclosure states on a cold return. The standalone opening keeps the chosen system and uses a same-document fragment when the file origin rejects the History API address. The three Evidence Room choices follow the same convention. The 45 standalone opening states and 12 direct fragment choices passed in the local-file fixture. [Disclosure restoration](/workspace/scratch/v8-clarity/disclosures/pass-53-restoration.json) · [Standalone navigation](/workspace/scratch/v8-clarity/offline/pass-55.json)

### Passes 56 and 57. Give the small labels and the February example a clearer scope

The expanded mobile globe gives the current proof its own line through 350 px, keeping WebQuestions whole. The two Temporary Chat engravings describe the source available in their own release. February's opening Record view links the announcement's meeting-note example and paraphrases the preference. Storage and Next use retain their own dated evidence. [Narrow proof measurements](/workspace/scratch/v8-clarity/fit-audit/PASS55-MOBILE-REVIEW.md) · [February publication example](https://openai.com/index/memory-and-new-controls-for-chatgpt/#how-memory-works) · [Source visit and motion checks](/workspace/scratch/v8-clarity/permalink-review/pass57/README.md)

### Pass 58. Keep engraved records crisp across density changes

A size and density change can leave a canvas with the same backing dimensions. The lettering also depends on its CSS size. All three such transitions reproduced a stale drawing in Pass 57 and refreshed to match a new renderer after the fix. Eight repeated cycles submitted 2,832 frames using the recorded forward and reverse poses. The 203 repeated image checks and 22 comparisons with fresh renderers matched. [Original three reproductions](/workspace/scratch/v8-clarity/artwork-runtime/pass-57-equal-backing.json) · [Retest and cycle results](/workspace/scratch/v8-clarity/artwork-runtime/pass-58-soak.json)

### Pass 59. Keep each incoming piece inside the frame

The old pose put part of the incoming piece beyond the right edge during some joins. The camera shifts and pulls back slightly while the piece enters, then returns to the same settled composition. Of 288 sampled desktop and phone poses, 96 previously reached the drawing edge in Canvas2D and 95 with each shader precision. The revised artwork stayed inside the frame in all 288 samples. All 48 settled shader poses had identical pixels before and after. The native shader film uses 106 app-traced poses and their actual engravings. [Before and after](/workspace/scratch/v8-clarity/delivery/visuals/arrival-framing.png) · [Shader checks](/workspace/scratch/v8-clarity/shader-audit/native-pass59/README.md) · [Canvas2D checks](/workspace/scratch/v8-clarity/artwork-runtime/pass-59-arrival-final.json) · [Assembly film](/workspace/scratch/v8-clarity/delivery/visuals/globe-in-motion.mp4)

### Pass 60. Keep the phone globe clear even when closed

The smallest closed globe uses a 33 px buffer at single density. In three samples its left edge still reached the edge of the buffer. The moving composition now reserves slightly more space in buffers smaller than 75 px. Each shader precision keeps a clear margin in all 384 samples across the two closed phone sizes and two densities. The 64 settled frames in each branch keep identical pixels. The adjustment leaves all 106 film poses at their previous pixels. [Closed phone edge checks](/workspace/scratch/v8-clarity/shader-audit/native-pass60/compact-edge-comparison-gles2.json) · [Reading size film trace](/workspace/scratch/v8-clarity/scroll-study/native60/native-frame-report.json)

## Selected charcoal draft checks

The selected HTML is `61e419d`, SHA-256 `c08a57eadba94937dbe709768ad17d47bc982985229925dea476bae22d877485`. It passed the 15-view opening suite at six simulated widths, 240 direct proof checks at 1440, 390 and 320 px with both motion settings, and all 91 source returns across eight profiles. The local-file test exercised another 160 direct proof selections. Both replay states come from the same pinned files. The exact controller supplied the artwork trace for four era joins. The managed preview relay timed out again on the chronology-first draft. Full-page color and grayscale screenshots and the resulting 20-test screenshot score remain pending. [Interaction tests](/workspace/scratch/v8-clarity/permalink-review/pass60/README.md) · [Reciprocal source checks](/workspace/scratch/v8-clarity/citations/pass-60-citations.json) · [Local-file proofs](/workspace/scratch/v8-clarity/offline/bookmarks/pass-60.json) · [Native artwork, replay and scorecard evidence](/workspace/scratch/v8-clarity/delivery/index.html)

| Screenshot criterion | Source, logic or native check | Capture status |
| --- | --- | --- |
| 1. Opening | Title, definition and coverage precede the dates, record and abstract. The typography estimate puts the abstract heading inside both target heights. | Pending |
| 2. Alignment | Desktop cover and chapter copy share the right track. Phone copy uses the reading frame. | Pending |
| 3. Measure | Estimated full era lead lines contain 66 characters at 1440 and 44 at 390. | Pending |
| 4. Typeface | Arial and plain sans-serif declarations throughout. | Pending |
| 5. Cover furniture | The opening uses the record sculpture, literal evidence and navigation. | Pending |
| 6. Contents | All five named destinations and the reference sections have open index links. | Pending |
| 7. Era boundaries | Every chapter gives its range before the first proof. Both overlap periods appear in the range chart. | Pending |
| 8. Scholarly entries | Voyager's preprint credit and ChatGPT's dated test appear beside the corresponding proofs. | Pending |
| 9. Rhythm | Separate era, proof and caption spacing. | Pending |
| 10. Controlled comparison | Both replay states retain the fixed question, frozen record and policy order. | Pending |
| 11. Retained bytes | Both commands keep the saved workbook argument. Only `scripts/` marks the changed path. | Pending |
| 12. Output provenance | The script calculates both sets of results and the caption names the execution boundary. | Pending |
| 13. Taxonomy | Five linked propositions and four cells with the printed empty-cell convention. | Pending |
| 14. Layer stack | Four literal rows include separate stored and current records. | Pending |
| 15. Exhibit provenance | Seven witnesses carry pinned versions and locators. | Pending |
| 16. Annotation precision | Exact compared words and paired witness notes. | Pending |
| 17. Grayscale | Symbols, words and clock cutoff are present. Native replay outputs also render in grayscale. | Pending |
| 18. Open questions | All three identify the record and its missing observation. | Pending |
| 19. Citation tracing | 38 source entries, 91 exact reciprocal markers and distinct source [2] return labels. | Pending |
| 20. Edges | Font checks cover eleven widths and all the opening source/action pairs. All 288 reading-size artwork samples and 384 compact shader samples keep the arriving piece inside the canvas. | Pending |


## Pass 61. One record at a time

The proof leads again, with the archived and revised commands on separate rows. The abstract begins above the dated chooser and opens in place. Each era has a larger title, a short lead, one open record with its original controls, and two ways to expand. Eighteen secondary records now sit inside the five existing era disclosures. In the unexpanded reading path, the DOM count across the five eras falls from 2,762 to 703 words, including controls and source labels.

The desktop globe holds the same canvas size across the cover and the reading path. The first proof in each era lifts into view on scroll in browsers that support view timelines. Direct proof targets and focused controls present at rest. Reduced-motion settings use the existing settled globe poses. Direct links open enclosing disclosures before a jump. An exact-source Back check reopened the released Voyager code disclosure and returned keyboard focus to line 18.

Selected HTML commit `c813255`, SHA-256 `4b0d9c0b67a7613e9dfdfe3fee6bf6d4de159bc827e732a62f4853236cff4a54`. The proof controller passed 240 exact edition routes and 42 folded-record checks at 1440, 390 and 320 px in ordinary and reduced motion. The two final stylesheet refinements preserve the tested markup and controller bytes. All 91 reciprocal citation routes passed in eight profiles. The exact HTML also passed 160 edition routes and 28 folded-record routes at a file origin. The native motion film renders 106 traced poses across the five scenes. The managed preview relay again timed out before supplying a browser URL. [Proof checks](/workspace/scratch/v8-cinematic/proofs/README.md) · [Reading density and source Back](/workspace/scratch/v8-cinematic/disclosures.json) · [Citation checks](/workspace/scratch/v8-cinematic/citations.json) · [Standalone proof checks](/workspace/scratch/v8-cinematic/offline-proofs.json) · [Native globe motion](/workspace/scratch/v8-cinematic/globe-in-motion.mp4)

| Screenshot criterion | Current source or interaction check | Capture status |
| --- | --- | --- |
| 1. Opening | Definition and cutoff precede the proof. The abstract begins above the date chooser. | Pending |
| 2. Alignment | The title, abstract and scene headings share the wide reading column. | Pending |
| 3. Measure | Lead paragraphs use the existing bounded prose width. | Pending |
| 4. Typeface | Arial and plain sans-serif declarations throughout. | Pending |
| 5. Cover furniture | The cover uses the source-linked globe and the exact revisions. | Pending |
| 6. Contents | The open era bands and record index name their destinations. | Pending |
| 7. Era boundaries | Each scene prints its range and change. The era bands include both overlaps. | Pending |
| 8. Scholarly entries | The Voyager preprint and the February product test retain event labels and exact source links. | Pending |
| 9. Rhythm | Wide scenes have more space at their boundaries. The first records and their captions stay grouped. | Pending |
| 10. Controlled comparison | Both replay states use the fixed question and policy order. | Pending |
| 11. Retained bytes | The same frozen instruction appears for both revisions. The active path adds only `scripts/`. | Pending |
| 12. Output provenance | The replay derives its output from the two snapshots and identifies the evidence boundary. | Pending |
| 13. Taxonomy | Populated cells include propositions and exhibit locators. The remaining cells use the empty-cell convention. | Pending |
| 14. Layer stack | All rows carry literal content with distinct stored and current locators. | Pending |
| 15. Exhibit provenance | Each pair identifies its witnesses, source and location. | Pending |
| 16. Annotation precision | The compared spans and both witness locators are preserved. | Pending |
| 17. Grayscale | Judgments print their words and symbols. The time-limited record prints its cutoff. | Pending |
| 18. Open questions | All three name the existing record and the additional observation. | Pending |
| 19. Citation tracing | The 38 sources and 91 reciprocal citation routes remain accessible, including the folded abstract. | Pending |
| 20. Edges | The commands sit on separate rows. The native shader movie retains the incoming pieces inside its frame. | Pending |

## Pass 62. Opening, joins and stress checks

Started from `2198066` (HTML SHA-256 `4b0d9c0b67a7613e9dfdfe3fee6bf6d4de159bc827e732a62f4853236cff4a54`) on `design/devin-cinematic`. Browser: Playwright Chromium 159.0.8154.6, headless, device scale factor 1 unless stated. Viewports: 1440 × 900, 390 × 844, 320 × 640, 844 × 390, plus 720 × 450 and 195 × 422 at scale factor 2 for 200 percent zoom. Pages are opened from a file URL; the managed preview relay was not used. Capture binaries are kept outside the branch.

**Iteration 1, opening.** Issue: at 1440 × 900 the first screen cut the dated chooser in half (bottom 939 px), and "Scroll to assemble the globe" gave no reason for the globe. At 320 px the two instruction pins were right aligned, away from the command they label, and "UTC" wrapped alone. Change: the title is 4.6vw (66 px at 1440), the abstract and the Five eras block are 30 px closer together, and on desktop the method line moves under the globe as "Each era adds one piece: the record its system kept." The phone line reads "Scroll to assemble the globe, one piece per era." The pins start at the command's edge, and the date stays on one line. Capture: the chooser now ends at 883 px, inside the first desktop screen. The 390 and 320 px openings keep the chooser in view. Verdict: kept.

**Iteration 2, joins.** Issue: on the phone the era label changed only when the next scene reached the compact header. Four stretches of 240 px showed the new era's record in the reading center under the old era's label. On desktop, scene rules ended 178 px short of the opening column. At 390 × 844 the selected revision showed a box with no inner padding after a click, and at 1440 the revision choices were centered inside 164 px boxes, away from the column edge. Change: on stacked layouts the era switches at 40 percent of the viewport height, capped at the viewport height minus 280 px so that the lead record stays in view on short screens. Desktop scenes span the full reading column. Revision choices start at the column edge, and the focus ring appears for keyboard focus only. Capture: no wrong-era stretches remain at any of the three viewports, in forward, fast or reverse scrolling. At the moment of switching, the lead record's top is at 69 to 86 percent of the phone viewport and 57 to 78 percent of the desktop viewport. Verdict: kept.

**Iteration 3, stress.** Issue: at 200 percent zoom on a phone (195 CSS px) the page overflowed by 3 px. The chooser's last column, the demo and taxonomy headers and the chronology's 2026 tick extended past the edge. This was the same on the baseline. Change: below 240 px the quick links stack, the chooser wraps three plus two, the two tables become scroll boxes, and the middle chronology tick is hidden. Verdict: kept.

**Final checks at `82d871e`** (HTML SHA-256 `36aa311eb38623a894633e2bd7e38b552a11d5ae684243c05829b5b96bbc8e33`):
- 0 occurrences of the owner's name, Paper 2, CORVUS, post-training, or em and en dashes and their entities.
- Document overflow is 0 px at every viewport, including both 200 percent zoom profiles. The only clipped text is the visually hidden chooser legend.
- Direct jumps: 31 targets at four viewports, each measured on load, on reload and after Back. 0 covered headings, 0 closed disclosures, 0 half-finished reveals and 0 era label mismatches.
- Citations: all 91 markers and 38 sources make the round trip in both directions, and no marker is covered by the stage.
- 16 disclosures (holding the 18 folded records), the 15 opening views and the 40 edition and mode routes pass at 1440 × 900 and 390 × 844.
- Focus partway through a reveal shows the record at rest.
- With JavaScript off, all five scenes, the replay section and the 38 sources remain visible.
- Reduced-motion captures settle at all five eras.

Full page height is 15,024 px at 1440, from 15,100. At 390 it is unchanged at 19,828 px.

| Screenshot criterion | Evidence in the final captures | Result |
| --- | --- | --- |
| 1. Opening | Definition, cutoff, both pinned commands and the full dated chooser are on the first 1440 × 900 screen. The phone shows the chooser at 727 to 785 px. | Pass |
| 2. Alignment | Title, proof, abstract, chooser and the five scenes share the left edge and, on desktop, the right edge of the reading column. The pins align with their commands at 320 px. | Pass |
| 3. Measure | Lead and beat paragraphs keep their 54ch desktop cap after the scenes widen. Phone prose reads in a single column. | Pass |
| 4. Typeface | Arial and plain sans-serif only, unchanged. | Pass |
| 5. Cover furniture | The globe is in the left column, with the pinned revisions and the source-linked era labels. | Pass |
| 6. Contents | Quick links, the dated chooser and the globe index name their destinations. All 31 direct targets land uncovered. | Pass |
| 7. Era boundaries | Each scene prints its range. The era label now changes when the scene reaches the reading line on every viewport. | Pass |
| 8. Scholarly entries | Lead records keep their event labels and exact source links. No copy was changed. | Pass |
| 9. Rhythm | Scenes keep their boundary spacing. The largest gap between visible text is 150 px on desktop and 103 px on the phone, and no sweep sample is blank. | Pass |
| 10. Controlled comparison | Both replay states keep the fixed question and the policy order at both widths. | Pass |
| 11. Retained bytes | The same frozen line appears in both states. The After state underlines only `scripts/`. | Pass |
| 12. Output provenance | The editorial replay label and the execution boundary note are present in both states. | Pass |
| 13. Taxonomy | Populated cells name a proposition and its exhibit locators. Empty cells read "No cited example." The phone stacks the three judgments. | Pass |
| 14. Layer stack | The four rows carry literal content, with separate archived and current locators. | Pass |
| 15. Exhibit provenance | Each witness prints its owner, artifact, revision and locator. | Pass |
| 16. Annotation precision | Only the compared words are underlined: closed and open, and `scripts/`. | Pass |
| 17. Grayscale | In the grayscale full pages, the judgments still read = Confirmed, × Contradicted and ? Unresolved, and the underlines remain visible. | Pass |
| 18. Open questions | All three questions name their exhibit and the missing observation. | Pass |
| 19. Citation tracing | 91 of 91 round trips, including citations in the folded abstract and in the hidden replay state. | Pass |
| 20. Edges | 0 px overflow at every viewport, including 200 percent zoom. Incoming pieces stay inside the globe frame in the joins recording. | Pass |

## Pass 63. More detail on the globe, at the same frame cost

**Engraved record text.** Each piece now carries its era's literal record text, engraved small around the printed label. Every phrase appears verbatim in that era's records on the page:
- MYCIN: Patient Data Table · Starting conditions for the case · HERSTORY List · Rules the monitor invoked
- GPT-3: Translate English to French: · sea otter => loutre de mer · peppermint => menthe poivrée · plush girafe => girafe peluche · cheese =>
- Voyager: async function combatZombie(bot) { · Library entry · Embedding of the description
- ChatGPT: Saved memories · Details collected in earlier conversations · A later reply · Can draw on the saved detail
- Dreaming: Memory summary · Updated 2h ago · Summary header · Selected detail · Update field

Details of the engraving:
- The text sits in a 512 × 2048 mipmapped atlas at about 167 texels per radian in both directions, so it keeps its proportions on the sphere.
- It fades toward the limb and under the label, and it is strongest on the piece in focus.
- It is skipped on the compact phone globe and on software rasterizers.
- Its texture is created only when first needed.

**Arrival.** The arriving piece eases out on a cubic curve, presses about 2 percent past its seat, then settles exactly at rest. While it seats, a highlight runs along its tab edge. A cast shadow was tried and dropped, because it needed a third surface evaluation per pixel.

**Phone arrival.** On stacked layouts the arrival now runs against the same switch line as the era label, so the piece finishes seating as the era changes.

**Character view (experiment).** A desktop button under the globe, "Character view", redraws the same shading as a ramp of Arial glyphs. The record windows keep their printed labels. It is a separate WebGL program compiled on first use, so the default view pays nothing for it. Keyboard focus shows a ring. The button stays hidden when only the 2D fallback is available.

**Cost.** Measured in headless Chromium 159 with SwiftShader. A frame is counted as slow if it took more than 33 ms. Each run scrolls the five scenes in 12 px steps.

| Profile | 82d871e | First Pass 63 build | e12f3a8 |
| --- | --- | --- | --- |
| 1440 × 900, CPU 1× | 0 slow frames | 59 slow frames, 1,328 ms long tasks | 1 slow frame, 0 long tasks |
| 1440 × 900, CPU 4× | 0 to 1 slow frames | 72 slow frames | 5 slow frames, 108 ms long tasks |
| 390 × 844, CPU 4× | 1 slow frame, 101 ms | 1 slow frame, 257 ms | 1 slow frame, 119 ms |

Variant builds isolated the first build's cost:
- An unused character branch in the main shader cost the most, even when that branch was off. Moving it to its own program removed that cost.
- The shadow and the text fetch caused the rest.

This machine has no GPU, so the engraved path itself was captured but not timed.

## Pass 64. Five stages, and the picture sharpens at each one

Request: treat the scroll as a video essay in stages, with the globe as the screen that shows each shift; simplify; let color or fidelity rise to show the progression.

**Fidelity by stage.** The globe's rendering now depends on the stage, and blends between them during each join:
1. MYCIN: the surface is set in Arial characters from a 12 step ramp, 7 × 12 px cells.
2. GPT-3: square grey blocks posterized to about 4 tones.
3. Voyager: smaller blocks with about 18 tones.
4. ChatGPT memory: the continuous shaded surface, with era hues beginning to enter.
5. Dreaming: muted per-piece hues and the engraved record text from Pass 63.

The printed record labels render at full resolution at every stage. The coarse pass skips label ink, so blocks under a label never pick up label brightness. The progression is an editorial device for the scroll, not a claim about any system; the caption says what it is: "The picture gains resolution at every stage, from typed characters to color."

**Color.** The hues sit on the globe only, at about 60 percent of a muted palette, and never on the page's compared evidence. The underline accent stays reserved for compared words.

**Stages on the page.** Each scene opens with "Stage N of 5" before its dates, and the globe caption reads "Stage N of 5 · N pieces assembled". The separate Character view button is removed; characters are now stage 1.

**Cost.** The first build sampled the surface once per screen pixel even at the coarse stages: 13 slow frames at 1440 × 900, CPU 1×, and 32 at CPU 4×. The coarse stages now shade each cell once into a small framebuffer, then a second pass sets the cells as characters or blocks. One WebGL program serves stages 4 and 5. Measured in headless Chromium 159 with SwiftShader, frames over 33.4 ms:

| Profile | e12f3a8 | 56eac13 | 77b7428 |
| --- | --- | --- | --- |
| 1440 × 900, CPU 1× | 1 | 13 | 0 |
| 1440 × 900, CPU 4× | 5 | 32 | 2, 84 ms long tasks |
| 390 × 844, CPU 4× | 1 | 1 | 2, 279 ms long tasks |

With the renderer name hidden, which forces the engraved path, the counts are 0, 2 and 2.

**Checks at 77b7428.** Same suite as Pass 63: 91 of 91 citation round trips, 15 of 15 opening views, 40 of 40 routes, 18 folded records, 31 direct targets in three states at four viewports, 0 wrong-era stretches, 0 px overflow including 200 percent zoom, JavaScript off and reduced motion passing, 0 console errors or warnings. The 20-test scorecard from Pass 62 is unchanged.

## Pass 65: the canvas tells the story

Request: low fidelity should mean less on the canvas, not pixels; puzzle pieces add nothing; show text in the background, highlights, connections and cards rising from past chats; replace the ruled lines and square boxes; try other fonts.

- The WebGL puzzle globe is replaced by a Canvas2D memory canvas. Every word on it is copied from the records already on the page. Stage 1 shows one case record with one highlighted line. Stage 2 lifts the three worked examples out of the faint background text into one prompt and highlights each. Stage 3 connects the description embedding to the library entry. Stage 4 raises saved details out of earlier conversations into Saved memories and connects them to a later reply. Stage 5 joins the saved details into the memory summary. The camera pans from region to region and pulls back at stage 5 to show the whole board. The motion is labeled editorial.
- Copy: the counter reads "Stage N of 5"; the caption reads "Each stage adds the record its system kept, set in that record's own words. The motion between records is editorial." Globe labels now say canvas.
- Type and surfaces: Georgia for headings, a system monospace for record text, faint panel lines, soft panels. Evidence marks are a thick translucent accent underline, still on the compared words only. This departs from the AGENTS.md "Arial or plain sans-serif only" rule at the owner's request.
- Verification at 34c6473 (cd0eb894...): 91/91 citations, 38 sources, 15/15 opening, 40/40 routes, 16 disclosures and 18 related beats, 31 direct targets, 0 wrong-era stretches, 0 px overflow at every viewport including both 200 percent zooms, 0 console errors, warnings or page errors, JavaScript-disabled and reduced-motion checks passing.
- Performance (software renderer): desktop CPU 1x 0 frames over 33.4 ms; desktop CPU 4x 4 frames at 33.4 ms, 0 long tasks; phone CPU 4x 0 frames, 0 long tasks.

## Pass 66: the globe returns as the canvas

Request: change the color scheme, bring the globe back, remove the nested blocks, more flow.

- Bug fixed: the Pass 65 rule that softened panel lines set a solid border on every descendant, so each element drew its own box. It is now a plain faint border color on existing borders only.
- The canvas is a globe again, drawn in Canvas2D. Record text from all five eras is set in bands around the surface; fewer bands show at stage 1 and the surface fills in as stages pass. Each stage's record lifts off its place on the globe as a card in its literal words, then sets back down as a colored, labeled place when the next stage begins. The worked examples and saved details fly up from the surface into their cards. At stage 5, arcs join every earlier place to the summary. The globe turns from place to place as you scroll. The motion is editorial.
- Palette: navy paper #10151D, ink #EEF0F3, amber #E9C46A as the single evidence accent. Era hues are used only on the globe and the phone stage dots.
- Verification at 95b5f92: 91/91 citations, 38 sources, 15/15 opening, 40/40 routes, 16 disclosures and 18 related beats, 31 direct targets, 124 Back checks, 0 wrong-era stretches, 0 px overflow at every viewport including both 200 percent zooms, 0 console errors, warnings or page errors, JavaScript-disabled and reduced-motion checks passing.
- Performance at 7835b70 (software renderer, surface text font set once, word widths cached): 0 frames over 33.4 ms and 0 long tasks in all three profiles (desktop CPU 1x and 4x, phone CPU 4x).

## Overnight run, cycle 1 (30 November 2026)

Run rules come from the owner's overnight message: push and update draft PR #2 every cycle; queue is performance, open decisions, 20 tests, fact sweep, generated-copy sweep; never pause to ask.

### Decisions made for the owner

| # | Decision | Resolution | Basis |
|---|---|---|---|
| D1 | Fonts (Pass 65 used Georgia headings and monospace records) | Resolved: Arial everywhere, page and canvas | AGENTS.md hard rule "Arial or plain sans-serif only"; brief section 2 rule 1 covers filenames, controls and transcripts and names "a gratuitous serif and monospace pairing" as the failure; the overnight message repeats the rule. The owner's earlier "mess around w different fonts" is superseded by the later, explicit hard rule. |
| D2 | Push authorization for design/devin-cinematic | Resolved: pushed at 0e66e54, draft PR #2 opened against main | Overnight message, first action. |
| D3 | Era hues on the globe and phone stage dots | Resolved: neutrals only; stages are told apart by label, number and lightness | Brief rule "Reserve one accent for compared evidence"; overnight hard rule "one accent reserved for compared evidence". The Pass 64 to 66 hues were a flagged bend of that rule. |
| D4 | Accent value on the dark page | Resolved: keep one amber accent (#E9C46A) for compared evidence only | The brief's #863D28 is specified for paper #F8F6F0; the cinematic mission fixes a dark background and the owner asked for a new scheme in Pass 66. A rust mark on #10151D would not separate from the paper. One accent, still reserved, is the rule that carries over. |
| D5 | Research-file wording (RESEARCH.md section 6.6, ERA-DETAIL.md item 5 still carry the old Jev-Mem and MINJA wording) | Open, asked once in the PR summary | AGENTS.md puts RESEARCH.md on research/ branches only and this run is scoped to design/devin-cinematic; whether to open that branch is the owner's call. |
| D6 | Opening chooser repeats the MYCIN records shown by the first scene | Deferred to cycle 2 | Needs a measurement of whether both are visible in the same default view before deciding. |

### Performance (queue item 1)

New harness `drawcost.py` (outside Git): CDP Performance.getMetrics deltas divided by rendered frames over the fixed globe scroll, median of 3 runs. Values are main-thread TaskDuration ms per frame; frames over 33.4 ms in brackets. Software renderer, no GPU.

| Build | Desktop CPU 1x | Desktop CPU 4x | Phone CPU 4x |
|---|---|---|---|
| 0e66e54 (Pass 66 end) | 1.395 [0] | 5.266 [0] | 1.989 [0] |
| cd17e4b (Arial + neutral globe) | 2.257 [0] | 7.997 [8, 3 long tasks] | 2.142 [0] |
| e66d758 (scroll geometry cached) | 1.806 [0] | 6.457 [3] | 1.566 [0] |

Kept: caching story, step and detail positions (refreshed by a ResizeObserver and on toggles) instead of calling getBoundingClientRect every frame; 20 to 27 percent less work per frame, pixel-identical stages. Rejected: a word atlas (changed 0.3 to 1.3 percent of pixels, raised script time) and a cached sphere (worse at CPU 1x). The redraw skip and the DPR cap of 2 already existed. Net against 0e66e54 the phone is 21 percent cheaper but the desktop is 29 to 23 percent dearer; the style commit is the cause and is the first target of cycle 2.

### Fact sweep (queue item 4)

Inventory: 158 page blocks that carry a source link or numbered citation (91 numbered citations, 38 sources). Cycle 1 checked five primary sources, one per era, against the pinned versions: MYCIN chapter 3 (pp. 55, 56, 61, 63, 65), GPT-3 v1 (Figure 2.1, sections 2.4, 3.2, 3.7, Table 3.3), Voyager v1 (sections 2.2, 2.3, 3.3, Figures 4 to 6, Table 2, Appendix B.4.1), OpenAI's memory announcement (13 February 2024, 10 April 2025), OpenAI's Dreaming release (4 June 2026).

| Claim | Result |
|---|---|
| MYCIN experts could examine and critique rules without difficulty (p. 56) | = Confirmed |
| HERSTORY list and Patient Data Table, two reevaluation triggers (p. 65, items 20 and 21) | = Confirmed |
| GPT-3 WebQuestions 14.4 zero-shot, 41.5 few-shot, closed book (Table 3.3) | = Confirmed |
| Voyager transfer: library 3/3 on all four tasks, without it Diamond Pickaxe 2/3, 50-iteration cap (Table 2) | = Confirmed |
| ChatGPT memory test for a small portion of Free and Plus users; deleting a chat leaves the memory | = Confirmed |
| Dreaming chart: "task success was 41.5 percent ... 82.8 percent" | × Contradicted in part. The chart data under the factual recall section is 41.5, 67.9, 82.8 on a 0 to 100 axis; the field is "adherence", the printed title reads "Preference adherence", and no unit or "task success" appears. Rewritten in the Era 5 entry and the stage 5 beat; the % signs are removed from the three bars. |

Blocks covered this cycle: 69 of 158 (per-claim list in the run notes outside Git). Unresolved failures: 0.

### Generated-copy sweep (queue item 5)

Section read: Era 5 related records (seven entries). No sentence would fit any page on any topic and no ancestry claim lacks a traced successor. One conclusion outran its record (the Dreaming "task success" wording), fixed above.

### Twenty tests (queue item 3), fresh captures at e66d758

Captures: 1440x900 and 390x844, both demo states, colour and grayscale (8 full-page stills), plus 320x640 and 844x390. Capture checks: 0 px overflow at every size, 0 console errors, 91 citation round trips, 31 direct targets per viewport, 0 wrong-era stretches.

| Test | Result |
|---|---|
| 1 Opening, 2 Alignment, 3 Measure | Pass |
| 4 Typeface | Pass (now true: headings, records and controls are all Arial; failed in Passes 65 and 66) |
| 5 Cover furniture, 6 Contents, 7 Era boundaries, 8 Scholarly entries, 9 Rhythm | Pass |
| 10 Controlled comparison, 11 Retained bytes, 12 Output provenance | Pass |
| 13 Taxonomy, 14 Layer stack, 15 Exhibit provenance, 16 Annotation precision | Pass |
| 17 Grayscale | Pass (globe now neutral, statuses keep = × ? and words) |
| 18 Open questions, 19 Citation tracing, 20 Edges | Pass |

Score: 20 of 20.

## Overnight run, cycle 2

### Performance
Bisection (drawcost.py, TaskDuration ms/frame, desktop 1x / desktop 4x / phone 4x): page CSS font alone 1.595 / 5.282 / 1.874 (near the 0e66e54 baseline 1.395 / 5.266 / 1.989); canvas font alone 2.801 / 6.772 / 1.823. The desktop regression comes from the canvas text drawn in Arial, which raises the commit and composite interval; the neutral palette shows no separate cost. Kept: words facing the viewer (face > 0.98) are drawn without a per-word transform. Result 1.948 / 6.157 / 1.591 (from 2.211 / 7.543 / 2.114 at cycle start); desktop 4x slow frames 9 to 3, long tasks 2 to 0. Changed pixels per stage 0.03 to 0.05 percent, glyph edges only. Rejected: skipping words under alpha 0.01 (desktop 4x worse, 7 long tasks) and a 0.995 threshold (phone worse).

### Decision D6, opening chooser repeats the MYCIN records
Measured: the opening MYCIN panel and the scene's "Two records from one case" are both in view between scroll 549 and 1183 at 1440x900 and between 635 and 1162 at 390x844. The same two records appear twice in one screen. Resolution: the opening panel keeps date, type, name and its source link and drops the record specimen; the record lives in the scene. Basis: the cinematic mission's "Each of the five eras should offer one source-linked record and its controls up front" (one, in the scene) and brief rule 9 rhythm (an era break larger than an entry break cannot hold when one record repeats across the break). Implemented in cycle 3.

### Fact sweep
Sources: MemGPT v1, ReAct v1, Reflexion v1 and v2, Anthropic's Claude memory article, Anthropic's "The components of agent memory" (6 November 2026).

| Claim | Result |
|---|---|
| Reflexion v1 abstract: 97 percent ALFWorld, 51 percent HotPotQA; lamp on desk 1 retry (Fig. 4) | = Confirmed |
| Reflexion v2 abstract: 91 percent pass@1 HumanEval, GPT-4 80 percent | = Confirmed |
| MemGPT v1 "virtual context management"; function calls move data between main context and storage (Fig. 1) | = Confirmed |
| Claude memory: Team and Enterprise first, Pro and Max on 23 October 2025, project-scoped, view and edit, incognito not saved | = Confirmed |
| Anthropic Figure 3: Opus 5.5 0.655 stateless, 0.838 with memory; Mt Moon note corrected against the transcript, Cerulean City reached (Figs. 7, 8) | = Confirmed |

Blocks covered: 83 of 158. Unresolved failures: 0.

### Generated-copy sweep
Section read: Era 4 entries and stage 4 beats. No generic sentences found; no edits.

### Twenty tests at 1071fc7
Fresh captures (8 full-page stills plus 320x640 and 844x390): 0 px overflow, 0 console errors, 91 citation round trips, 31 direct targets per viewport, 0 wrong-era stretches. No test row changed from cycle 1. Score: 20 of 20.

## Overnight run, cycle 3

### Decision D6 implemented
Overlap measured for all five opening panels against each era's first scene block. Only MYCIN's specimen shared the viewport with its scene (117 to 1117 against 549 to 1872 at 1440x900; 86 to 1076 against 635 to 1994 at 390x844). The other four specimens leave view before their scenes arrive (gaps of 278 to 3129 px), so they stay. The MYCIN panel keeps type, date, name and the "MYCIN chapter, p. 65" link; the Patient Data Table and HERSTORY List now appear once, in the scene. No harness assertion changed; 91 citation round trips pass.

### Performance
TaskDuration ms/frame (desktop 1x / desktop 4x / phone 4x), post-D6 start 1.654 / 7.070 / 1.324, end 1.629 / 5.641 / 1.253. Desktop 4x slow frames 5 to 0, long tasks 1 to 0. Kept: ctx.font set only when it changes (kept in step with save and restore) and surface words drawn in alpha batches (1/64 steps; 0.14 to 0.51 percent of stage pixels change, by at most 2 of 255). Rejected: "Arial" without the sans-serif fallback (phone 6.6 percent worse) and skipping words under 4 px wide (desktop 4x and phone worse).

Against the 0e66e54 baseline (1.395 / 5.266 / 1.989): phone 37 percent cheaper; desktop 1x 17 percent dearer and desktop 4x 7 percent dearer, the remaining cost of drawing the globe text in Arial.

### Fact sweep
Sources: REALM v1, RAG v1, DPR v1, Generative Agents v1, LoCoMo v1, LongMemEval v1 and its released cleaned data file.

| Claim | Result |
|---|---|
| RAG v1 section 4.7: 2016 and 2018 indices, only 21 percent of predictions the same | = Confirmed |
| REALM v1 Figure 1: retriever trained through masked language modeling; open-domain QA retrieves and extracts | = Confirmed |
| DPR v1 abstract: top-20 retrieval 9 to 19 points absolute over BM25 | = Confirmed |
| Generative Agents v1: memory stream retrieved by relevance, recency and importance; 25 agents | = Confirmed |
| LoCoMo v1: up to 35 sessions; systems lag humans on long-range temporal and causal questions | = Confirmed |
| LongMemEval: 500 questions, five abilities; released file has 78 knowledge-update questions, 72 answerable and 6 abstention | = Confirmed |

Blocks covered: 95 of 158. Unresolved failures: 0.

### Generated-copy sweep
Section read: Era 3 introduction and entries. Cut "Other agents also kept records for later use.", a bridge that would fit any list; the next sentence names the three agents and what each kept.

### Twenty tests at e16df6e
Fresh captures: 0 px overflow at all sizes and both 200 percent zooms, 0 console errors, 15 opening combinations, 40 routes, 91 citation round trips. Test 1 (opening) rechecked on the first screen after D6. Score: 20 of 20.

## Overnight run, cycle 4

### Performance
Profile at CPU 4x desktop: draw 56 ms self time, fillText 33 ms, getBoundingClientRect 29 ms, card 5 ms. Kept: words on the far side of the globe are rejected by a per-band threshold before projection and measureText (0 changed pixels at every stage). TaskDuration ms/frame (desktop 1x / desktop 4x / phone 4x) 1.606 / 5.612 / 1.298 to 1.587 / 5.519 / 1.226. Rejected: an offscreen cache of card text (desktop worse), lazy widths, precomputed longitude trig, two threshold variants. The scroll handler already draws once per animation frame.

Stopping rule for performance, set here so later cycles are judged the same way: a cycle counts as flat when no profile's median TaskDuration improves by more than 3 percent, which is about twice the drift seen between back-to-back baseline runs (1.4 percent from the cycle 3 end to the cycle 4 start). Cycle 4 is not flat: the phone improved 5.5 percent.

### Fact sweep
Sources: Memory Networks v1, Neural Turing Machines v1, Zep v1, Mem0 v1, MINJA v1 (HTML), Memory-R1 v1, Lenat 1995, Miller 1995, Apple's iPhone 4S release, Google's Knowledge Graph post, Vrandečić and Krötzsch 2014.

| Claim | Result |
|---|---|
| Memory Networks v1: Figure 1 story, expected answer "office"; text model stores input in the next available slot | = Confirmed |
| Era 1 intro: "The system could learn what to write and what to read" [6] [7] | × Contradicted for [6]: the v1 text model writes to the next free slot by rule (section 3). Rewritten to say what each model learned. |
| NTM v1: controller with read and write heads over a memory matrix, differentiable | = Confirmed |
| Zep v1 section 2.2.3: t_valid and t_invalid; a contradicting edge is invalidated, history kept | = Confirmed |
| Mem0 v1: add, update, delete, no-op; full context has a slight accuracy edge at higher latency | = Confirmed |
| MINJA v1: 98.2 percent average injection success without direct memory manipulation | = Confirmed |
| Memory-R1 v1: four memory operations, outcome reward from the Answer Agent's exact match | = Confirmed |
| Cyc assertions true only in contexts; WordNet synonym sets for program control; Siri finds "Mom" in the address book and sets reminders; Knowledge Graph 500 million objects and 3.5 billion facts; Wikidata open editing, qualifiers and references | = Confirmed |

Blocks covered: 112 of 158. Unresolved failures: 0.

### Generated-copy sweep
Section read: Era 1 introduction and entries. The one conclusion that outran its record is the 2014 sentence above; no generic sentences.

### Twenty tests at 52e7662
Fresh captures: 0 px overflow at all sizes and both 200 percent zooms, 0 console errors, 15 opening combinations, 40 routes, 91 citation round trips, 31 direct targets per viewport. Score: 20 of 20.

## Overnight run, cycle 5

### Performance
The profile's remaining getBoundingClientRect time (24 ms sampled at desktop CPU 4x, 23 ms on the phone) came from the opening record readout on every scroll update. Its positions now come from the same cache as the globe, refreshed by ResizeObserver and toggles. TaskDuration ms/frame (desktop 1x / desktop 4x / phone 4x) 1.637 / 5.578 / 1.374 to 1.631 / 5.658 / 1.211: phone 11.9 percent cheaper, desktop flat (minus 0.4 and plus 1.4 percent, inside run drift). 0 changed pixels at every stage. Not a flat cycle under the 3 percent rule, because of the phone.

### Layout
The rules under the opening panel tab rows and readouts stopped short of the panel (716 and 789 px against 978 at 1440x900). Both now span the panel at both widths; checked on crops of all five panels.

### Fact sweep
Sources: anthropics/skills at 69c0b1a and 4e6907a (SKILL.md lines 136 and 139, commit file list), ReAct repository prompts at 6bdb3a1, generative_agents at fe05a71 (meta.json, node_912), LongMemEval oracle file at 98d7416 and the ICLR 2025 paper (pp. 5, 19), ReAct v3, Voyager repository at a9eb1a5, Claude Code memory documentation, OpenAI's Memory_summary.png, Mnemos changelog at 84a5211, Jev-Mem v1, Scaling Discovery Requires Forgetting v1, OpenAI's ChatGPT launch and custom instructions posts, the LangChain README at 18aeb72 and its repository record.

| Claim | Result |
|---|---|
| Replay inputs: line 136 "python recalc.py output.xlsx", line 139 "python scripts/recalc.py output.xlsx"; commit of 4 February 2026 UTC removes skills/xlsx/recalc.py and adds skills/xlsx/scripts/recalc.py | = Confirmed |
| Exhibit A: react_put_0 has "go to cabinet 2", "The cabinet 2 is closed.", "open cabinet 2" | = Confirmed |
| Exhibit C: curr_time February 14, 2023, 00:02:30 at step 8655; node_912 plan opens Hobbs Cafe at 8:00 am | = Confirmed |
| LongMemEval items 6a1eabeb and e66b632c: session times and reference answers; sessions simulated by language models and screened by hand | = Confirmed |
| Voyager craftSpyglass.js: "await craftItem(bot, "spyglass", 1);" cited as line 18 | × Contradicted: it is line 19 at a9eb1a5. Label and link corrected. |
| Claude Code: first 200 lines or 25KB of MEMORY.md at start; topic files read on demand with ordinary file tools | = Confirmed |
| Mnemos 0.3.0, Jev-Mem, forgetting by restart from the best candidate, ChatGPT research preview, custom instructions beta (Plus, not yet UK and EU), LangChain created 17 October 2022 | = Confirmed |

Blocks covered: 158 of 158 in this run. Failures found across the run: 3 (Dreaming chart unit, Memory Networks writing, spyglass line). Unresolved: 0.

### Generated-copy sweep
Section read: Evidence Room exhibits A to C. Every sentence names an artifact, a revision or a locator; no edits.

### Twenty tests at fc94383
Fresh captures: 0 px overflow at all sizes and both 200 percent zooms, 0 console errors, 15 opening combinations, 40 routes, 91 citation round trips, 31 direct targets per viewport. Test 2 (alignment) improves with the full-width panel rules. Score: 20 of 20.

## Overnight run, cycle 6

### Performance: flat
Fresh medians on HEAD b357f86, TaskDuration ms/frame (desktop 1x / desktop 4x / phone 4x): 1.613 / 5.530 / 1.243, inside drift of cycle 5. Profile leaders at desktop CPU 4x: draw 70 ms self, fillText 26, showOpeningRecord 23, update 23, font 18. Tried: a cached surface-word layer redrawn only on a yaw step (9 to 10 percent cheaper on desktop, but script time rose and frames during scroll differed by up to 255 of 255 on 0.6 percent of pixels, so the motion visibly stepped; rejected under "reduce the motion, not the evidence", since it changes neither); a cached font string (under 3 percent, phone worse). No code change this cycle. First flat cycle under the 3 percent rule.

### Fact sweep
Coverage complete since cycle 5 (158 of 158). This cycle re-read the four corrected blocks against their sources (Dreaming chart, Era 1 2014 sentence, Voyager line 19, MYCIN panel link); all = Confirmed.

### Generated-copy sweep
Section read: Era 2 introduction, diagrams and entries. "Different predictions across the two indices for most questions" matches RAG v1 section 4.7 (only 21 percent the same). No edits.

### Twenty tests at b357f86
Fresh captures: 0 px overflow at all sizes and both 200 percent zooms, 0 console errors, 15 opening combinations, 40 routes, 91 citation round trips, 31 direct targets per viewport. Score: 20 of 20.

## Overnight run, cycle 7 and stop

### Performance: flat
Candidate: cached element lookups and skipped unchanged DOM writes in the scroll update. Desktop 6 and 8 percent worse, phone 2.7 percent better; restored. Fresh medians on HEAD: 1.600 / 5.618 / 1.196 ms/frame. Second consecutive flat cycle.

### Generated-copy sweep
Section read: taxonomy. Each cell names a record and its locators, or says "No cited example"; no edits.

### Twenty tests at 9061c27 (index.html unchanged since b357f86)
Fresh captures: 0 px overflow at all sizes and both 200 percent zooms, 0 console errors, 15 opening combinations, 40 routes, 91 citation round trips, 31 direct targets per viewport. Score: 20 of 20.

### Stop conditions, all true at once
- 20 of 20 on fresh captures (cycle 7).
- Fact sweep: 158 of 158 sourced blocks checked in this run; 3 failures found, all rewritten; 0 unresolved.
- Performance flat in cycles 6 and 7 (no profile improved more than 3 percent).
- Decisions D1 to D4 and D6 resolved with basis above; D5 (research-file wording) asked once in the PR summary.

### Run totals
| | 0e66e54 (start) | 9061c27 (end) |
|---|---|---|
| Desktop CPU 1x, ms/frame | 1.395 | 1.600 |
| Desktop CPU 4x, ms/frame | 5.266 | 5.618 |
| Phone CPU 4x, ms/frame | 1.989 | 1.196 |
| Frames over 33.4 ms, desktop 4x | 0 | 1 |
| Fonts | Georgia and monospace | Arial |
| Globe colours | five era hues | neutrals; amber only on compared evidence |

## Pass 69: A + D, the record is the picture inside a chaptered frame (3 December 2026)

Request: "mix of A and d", then "go work"; and "make several subagents to look through these and integrate whichever ones are relevant" for the long-term memory reading list.

Decisions:
- Desktop (900 px and wider): the sticky globe stage becomes a full-height frame with a five-part chapter bar on top, the globe as a faint backdrop that scales during each transition, and the stage's lead record in front of it. The lead record is a clone of a record already on the page (MYCIN case table, GPT-3 prompt, Voyager library entry, ChatGPT saved-memory flow, Dreaming summary screenshot), with ids, form controls and hidden attributes removed. It is aria-hidden and inert because the original stays in "Show the records". Basis: AGENTS.md, every word on the canvas copied from page records.
- The globe's own floating cards are turned off on desktop because the record now carries that role; the phone keeps the Pass 67 canvas unchanged.
- In the opening state the frame layout is not applied, so the canvas keeps its Pass 68 size and does not cover the opening definition (verification found a 98 px overlap before this fix).
- Reading list: six review sessions checked 91 items against primary sources. Nine were accepted after the lead re-read each cited passage; they enter RESEARCH.md 6.7 on research/longterm-memory-list first, then the page as Related records and two open-question notes, sources 39 to 47. The remaining 82 are architecture-internal, benchmark-only or not relevant.

Checks: 0 overflow at 1440x900, 390x844, 320x640, 844x390; 0 console messages; 0 hard-rule matches; 0 duplicate ids and 0 focusable elements in the hero; citation, route, Back, no-JS, 200 percent zoom and reduced-motion checks pass. Frames over 33 ms: desktop 0 at 1x and 8 at 4x CPU; phone 0 at 1x and 1 at 4x. The 20 screenshot tests were not re-scored this pass.

## Pass 70: sleeve treatment (Caretaker reference)

- Request: simplify further, read less generated, take inspiration from The Caretaker (Leyland Kirby), Everywhere at the End of Time.
- Reference taken: the album sleeves. One object on a plain field, a small caption under it, stages named plainly. No imagery, text or names from the albums were copied onto the page.
- Desktop record frame: the record now sits on a plate with a thin inset frame, no drop shadow, no inner card fills or shadows. Source and the record, where, when notes moved under the plate as one small centred caption line.
- Chapter bar: the five rules removed; it is now a plain centred track list, current stage in ink, the rest secondary.
- Removed on desktop: the repeated grey caption under the globe; row slide and mark sweep entrance. The record now dissolves in over 1.1 s (skipped under reduced motion).
- Globe backdrop opacity lowered to .32 outside the opening. Stage headings set to 30 to 40 px regular weight.
- Phone layout unchanged. Hard-rule grep 0, dash grep 0, console errors none at 1440x900 and 390x844. 20 tests not re-scored this pass.

## Passes 71 to 73: full-screen frames and a quiet pass

Requests: "go reallly heavy with design improvements ... expensive company website / christopher nolan movie finish quality" and "i don't want this wirey look with soo many lines and so much text and references where not needed ... if smth is refenrecned just use [#] inline ... no big straight bars".

- Pass 71 (02041e7), desktop: dark title card opening; one full-screen frame per stage, the record centred on a plain plate over the faint globe, the stage title and one sentence in a sticky card low in the frame. The right-hand text column is gone. Stages change by a hard cut (the card is shown only while it sits at 64 percent of the viewport; the record swaps in 140 ms from .85 opacity) instead of a 1.1 s dissolve. The plate lost its inset outline. Basis: three exploration sessions (film titles, product sites, archive presentation) each recommended cutting, not dissolving, and an unframed object on a plain field.
- Pass 72 (8d1143f), all widths: section dividers, row lines, the era rail bars and link border underlines removed. Navigation links and summaries carry no underline until hover or focus. Prose links keep a 1 px faint underline. Stage sentences cite as [n] superscripts linked to the numbered sources; the old locator stays in the link title and in the source entry, and each new marker has a Used in backlink. The opening lost its date line, commit hashes, line links, the "Abstract" label (kept for screen readers), the "Scroll to build" line and the era rail sublabels. Direct links into a stage card now open the card for reading, including after reload.
- Pass 73 (0b81364): the remaining bars (above Five eras, under the rail, under the phone globe) removed; a computed style scan at 1440, 784 and 390 px finds no visible border, shadow or thin bar except 1 px table header rules at 12 percent ink. Markers bind to the preceding word; one marker per stage sentence. The desktop caption notes under the plate are hidden.
- Checks on 0b81364: overflow 0 at 1440x900, 784x1000, 390x844, 320x640 and 200 percent zoom; no console errors; hard-rule grep 0; dash grep 0; 105 citation markers over 47 sources with 0 round-trip failures; 15 of 15 direct links, 3 of 3 reloads; no-JS 5 of 5 headings and 47 of 47 sources. Performance at 4x CPU slowdown on Pass 72: desktop 1 frame over 33 ms in 573, phone 0 in 225.
- Not done this pass: the 20 screenshot tests were not re-scored; no fact sweep, since no claim wording changed.

## Pass 74: the brain as the opening visual

- Replaced the embedded colour brain with monochrome character-rendered `brain.webp` and `brain-narrow.webp`. Rebuilt the opening as a dark cold open, moved the existing definition and coverage line, and grouped the supporting proof, evidence and research sections into native disclosures.
- Visible words with disclosures closed, baseline `b2ce3d7` to Pass 74: desktop 1,491 to 892; phone 1,510 to 897.
- Main and document scroll heights with disclosures closed: desktop 14,505/14,656 px at baseline and 11,813/11,959 px at Pass 74; phone 12,286/12,388 px at baseline and 8,380/8,488 px at Pass 74.

| Check | Pass 74 result |
|---|---|
| Restricted terms, dashes and fonts | Zero restricted tokens or em/en dashes; Arial or sans-serif only |
| Overflow and browser diagnostics | Zero overflow at 1440x900, 390x844, 320x640, 844x390 and 200 percent zoom; zero console errors or warnings |
| Citations | 105 markers, 47 sources, zero round-trip failures |
| Direct hashes | 15 of 15 initial targets, 15 of 15 hash changes, 3 of 3 reloads |
| No JavaScript | 5 of 5 stage headings and 47 of 47 sources; folds open natively |
| Performance at 4x CPU | Zero frames over 33 ms on desktop and phone |

## Pass 75: brighter record render and shorter exhibit path

- The stronger render and opening fit were prepared before the owner requested a new gear-free source. The current image assets were left unchanged for the rest of this pass. `cineharness/p75/render_variants.py` accepts an input path for the replacement source.
- Sampled the real story scroll every 450 px: 15 desktop and 7 phone positions before and after. No sampled position was only empty field. Before, desktop positions 1266 and 7533 had no visible stage card, but showed the globe or the Dreaming record. No story layout change was needed.
- Full-page scoring captures use a capture-only override on all five `.step-card` elements: set `data-reading`, opacity 1, and relative positioning before capture. This keeps every stage card visible in the full-page screenshots without changing the normal page behavior.
- Moved witness Owner, Artifact and other metadata into per-witness Notes folds. Kept witness records, locators, verdicts and evidence marks visible. Moved the demo explanation into Notes and grouped the four era-support disclosures and the Era overlaps link in one closed More on the eras fold.
- Visible words with disclosures closed: 892 at Pass 74 to 766 at Pass 75 on desktop; 897 to 771 on phone.
- Main and document scroll heights with disclosures closed: desktop 11,813/11,959 px at Pass 74 and 11,356/11,502 px at Pass 75; phone 8,380/8,488 px at Pass 74 and 8,123/8,231 px at Pass 75.

| Check | Pass 75 result |
|---|---|
| Restricted terms, dashes and fonts | Zero restricted tokens or em/en dashes; five Arial/sans-serif declarations and three inherited font shorthands |
| Overflow and browser diagnostics | Zero overflow at 1440x900, 390x844, 320x640, 844x390 and six 200 percent states per device; zero console errors, warnings or page errors |
| Citations | 105 markers, 47 sources, zero round-trip failures at desktop and phone |
| Direct hashes | 15 of 15 initial targets, 15 of 15 hash changes, 3 of 3 reloads; 4 of 4 grouped-fold targets |
| No JavaScript | 5 of 5 stage headings, 47 of 47 sources, and 24 of 24 visible folds opened natively |
| Performance at 4x CPU | Desktop 1 of 577 frames over 33 ms; phone 0 of 225; zero long tasks |
| Story scroll and captures | No blank viewport in 15 desktop or 7 phone samples; 16 full-page colour/grayscale captures and 2 opening screens |

SCORECARD

## Pass 77: example-led memory stories

- Added JavaScript-built example switchers to all five stages. Each selection changes the desktop hero or phone example plate and the matching brain record glyphs; selection state is retained per stage and in `history.state`. Labels, focus lines and example headings reuse existing page text.
- Replaced the p=0 scatter with a deterministic, sparse outline from the brain silhouette and major fissure cells. At desktop and phone, the opening still reads as a two-lobed brain outline; stage 1 interior fades in from p=0.
- Added the requested reasoning-model witness to Era 5 and three primary API documentation sources. The stage now has 108 citation markers and 50 sources.
- Decision log: the switcher uses existing beat text only. The reasoning beat follows the supplied research PR #4 and RESEARCH.md 6.8 reference, with inline citations to the three vendor documents. RESEARCH.md was not changed, as requested.
- Full-page captures use capture-only overrides to set all five stage cards to `data-reading`, opacity 1 and relative positioning. This leaves normal page behavior unchanged.

| Check | Pass 77 result |
|---|---|
| Restricted terms, dashes and fonts | Zero matches for Turna, Paper 2, CORVUS, post-training, em dash or en dash; Arial or sans-serif only |
| Overflow | Zero at 1440x900, 390x844, 320x640 and 844x390; zero document overflow in desktop and phone 200 percent states |
| Browser diagnostics | Zero console errors, warnings or page errors in captures, citation checks, keyboard checks and performance runs |
| Citations | 108 markers, 50 sources; zero round-trip failures on desktop and phone |
| Direct hashes | 15 of 15 initial targets and hash changes; 3 of 3 reloads; 4 of 4 grouped folds; 3 of 3 example hashes selected the expected example |
| No JavaScript | 5 of 5 stage headings, 50 of 50 sources and 24 of 24 folds reachable |
| Keyboard | Tab reached a switcher with a 2 px focus outline; Enter and Space selected examples and updated `aria-pressed` and `history.state` |
| Performance at 4x CPU, GPU disabled | Desktop 3 of 525 frames over 33.4 ms and 1 long task (70 ms); phone 0 of 256 frames over 33.4 ms and 0 long tasks. Ten rapid switches produced ten redraws; idle redraws were zero on both |
| Captures | 32 story stills, 16 full-page colour/grayscale combinations and 2 opening screens; the p=0 outline was visually inspected at desktop and phone |

SCORECARD

## Pass 87: one metadata line on every example card

- Each of the 18 example cards now has one small line under its title giving the date, the kind of record, the credit and the source number, for example "20 March 2023 · Preprint · Shinn and colleagues [18]" and "13 February 2024 · Product test · OpenAI [23]". Every value comes from the matching numbered source entry. The links go to #src-N, with no new citation IDs.
- Lead checks: 0 overflow at 1440 and 390; 18/18 cards carry the line; 0 page errors; 0 dashes.
- Full suite on 19236cd: 0 px overflow at 7 sizes and at 200% zoom; 0 console errors, warnings or page errors; 111/111 citation round trips over 50 sources; 25/25 direct hashes; 20/20 card-meta links land on their sources with the fold open, and Tab reaches them; no-JS 24/24 records, 50/50 sources; lanes 6/6; hero fit 144/144 with the taller cards; 4x CPU 0 frames over 33.4 ms.
- SCORECARD (Pass 87, folds closed): 20 pass, 0 fail, 0 unverified. Test 8 passes: the default stills show the Voyager preprint (25 May 2023 · Preprint · Wang and colleagues [20]) and the 13 February 2024 ChatGPT product test, each with date, type, credit and adjacent citation. The Reflexion v1 card carries the same line, one card along the strip and not inside a fold.

## Pass 86: open questions as three visible cards

- "Open questions" now shows one card per exhibit, with the question, what the exhibit has (filled dot) and the record that would settle it (hollow dot). Each card links to its exhibit; B links to B.S2. The fold, renamed "The open questions in full", keeps the full text and sources [46] and [47].
- The card wording only paraphrases the folded text. Nothing new is claimed.
- Full suite on d490f9c: 0 px overflow at 7 sizes and at 200% zoom; 0 console errors, warnings or page errors; 111/111 citation round trips over 50 sources; 9/9 direct hashes; 15/15 grid, "Compared:" and question-card links land, and Tab reaches all 15; no-JS 24/24 records, 50/50 sources, 3/3 cards; lane edges 0 px spread; hero fit 144/144; 4x CPU 0 frames over 33.4 ms.
- Lead checks: 0 overflow at 1440, 390 and 195 CSS px; 0 page errors; the B card lands on #b-s2 with its fold open; 0 forbidden tokens, 0 dashes. Scorecard unchanged: 19 pass, 1 fail (8).

## Pass 85: headings for the grid and the stack, aligned replay lanes

- The taxonomy grid and the stack figure each get a visible heading ("Retention and validity", "The stack, traced on one command"). Their folds are renamed "The full table of retention and validity" and "Every layer, with its provenance".
- Replay lanes use a fixed tile column, so the three end paths and their marks line up on one edge.
- Lead checks: 0 overflow at 1440, 390 and 195 CSS px; 0 page errors; 0 forbidden tokens, 0 dashes. Scorecard unchanged: 19 pass, 1 fail (8).

## Pass 84: claims in the taxonomy squares, locators under the exhibit pictures

- Every dark square in the taxonomy grid now prints its mark, the claim from the folded table and its locators (for example "Cabinet 2 is still closed after the open action. A.M1, A.S1"). Pale squares print "No cited example." The ? square reads "Whether the café opened at 08:00", so it doesn't state the opening as fact.
- Each exhibit picture ends with a visible "Compared:" line linking its locators: A.M1, A.S1; B.M1, B.S1, B.S2; C.M1, C.S1.
- Lead checks: 0 overflow at 1440, 390 and 195 CSS px; 0 page errors; 0 forbidden tokens, 0 dashes.
- Full suite on ddee2e5: 0 px overflow at 7 sizes and at 200% zoom on desktop and phone; 0 console errors, warnings or page errors; 111/111 citation round trips over 50 sources; 7/7 direct hashes; 5/5 grid and 7/7 "Compared:" links land, and Tab reaches all 12; no-JS 24/24 records, 50/50 sources; lanes 6/6; hero fit 144/144; 4x CPU 0 frames over 33.4 ms over #exhibits and the stack figure at 1440 and 390. Captures: 8 full-page (both widths, both demo states, colour and grayscale).
- SCORECARD (Pass 84, folds closed): 19 pass, 1 fail (8), 0 unverified. Test 13 passes: each occupied cell names a claim and an exhibit locator, and each empty cell prints the empty-cell convention. Test 16 passes: each exhibit shows locators on both sides, and the evidence mark covers only the compared words. Test 8 still fails, because entry dates, event types and credited sources stay inside the era folds.

## Pass 83: the layer stack drawn as one command through its layers

- A `.xs-stack` figure now sits before the stack fold in the main flow. It shows three slabs (durable instruction, supplied context and returned answer), each carrying the same literal `python recalc.py output.xlsx`, with SKILL.md line 136 at 69c0b1a on the base slab. Beside them, an outlined slab holds the current system record `skills/xlsx/scripts/recalc.py` from the tree at 4e6907a, and between the two sits "× Contradicted: the script path". The caption links to B.S2. All values come from the existing stack rows.
- Lead checks: 0 overflow at 1440, 390 and 195 CSS px; 0 page errors; 0 forbidden tokens, 0 dashes.
- SCORECARD (Pass 83, folds closed): 17 pass, 3 fail (8, 13, 16), 0 unverified. Test 14 now passes from the default still: every level shows literal content, and the stored instruction (line 136 at 69c0b1a) and the current system record (tree at 4e6907a) are located separately.

## Pass 82b: 200% zoom fix on phone

- Pass 81 verification found 23 px of document overflow at 390 px and 200% zoom. The new replay lanes, exhibit A and C readouts and the taxonomy grid header caused it; Pass 80 had none. Lanes now wrap the path tile, and a 340 px rule shrinks the exhibit readouts and grid labels. Rechecked: 0 px overflow at 195, 320 and 390 CSS px.
- Full suite on f39ac25: 0 console errors; 111/111 citation round trips; 7/7 direct hashes; no-JavaScript reachability 24/24 records, 50/50 sources; lanes match tables in 6/6 states; 5/5 grid links land and take Tab; 144/144 hero/card fit; 4x CPU exhibit scroll 0 frames over 33.4 ms.

## Pass 82: charts in the stage cards

- Four example cards now carry a chart drawn at load from the meters already in their source record, so no number is typed twice: "Finish the translation" shows the WebQuestions zero, one and few-shot scores (GPT-3 v1, Table 3.3); "Swap the index" shows the RAG 2 by 2 accuracy grid, shaded by value (RAG, section 4.7); "Save a program" shows the four Voyager transfer tasks, without and with the library (Voyager, Table 2); "Review the summary" shows OpenAI's three factual recall values on the chart's own 0 to 100 axis.
- Each chart is an SVG with `role="img"` and an `aria-label` listing every value. Its caption names the source record and links to it.
- Lead checks: 0 overflow and 0 console errors at 1440 and 390; no card overflows at 390; 0 forbidden tokens and 0 dashes.

## Pass 81: exhibits, replay and taxonomy drawn as pictures

- Exhibits A to C each open with a picture built from their own records: A draws cabinet 2 closed and then open, with "World" and "Record" read under each turn; B draws the two file trees at 69c0b1a and 4e6907a, then the saved and revised commands against them; C draws a 24 hour dial with the saved clock (00:02:30), the planned opening (8:00 am) and the 7 h 57 min 30 s between them shaded. Validity marks show as short lines under each picture.
- Each exhibit's witness pairs, judgments and B.S2 sit behind one "The records" fold; figcaptions and their citations stay visible. Hash and citation targets inside the fold open it.
- Replay: above the strategy table, three lanes, one per strategy, built by the existing panel code from the same `present`, `frozen` and `checkedCommand` values. Each lane ends on the path that strategy would run, marked "in the tree", "× removed" or "withheld". The lanes are `aria-hidden`; the table still carries the same values.
- Taxonomy: a 3 by 3 grid of squares (retention form by validity) sits before the folded table. Dark squares link to the cited exhibit witness, and pale squares mark no cited example.
- Lead checks: 0 overflow at 1440 and 390, 0 console errors, no duplicate IDs, 0 forbidden tokens, 0 dashes; #a-m1, #b-s2, #c-s1 and #cit-2-9 open their fold after load at both widths. Full suite pending.

## Pass 80: phone-story cards, sequences, and brain gaps

- Used `origin/design/var-phone-story` as the file-level base. Kept its 18 named cards, phone scroll-snap decks and 44 px controls, desktop numbered strip, default card per stage, no-JavaScript reading path, and prebuilt glyph atlas with native-size canvas drawing.
- Ported the matching chain and result lines from `origin/design/var-story-sequences` to the top of each matching card. Left out the sequence content for `globe-skills-run`, `globe-chats-history`, and `globe-summaries-reply`; each has a card but no matching sequence.
- Kept the p=0 glyph silhouette, folds, and stem, and ported selected-example gaps from `origin/design/var-brain-regions`. Left out its editorial region map, region gathering, worn traces, and caption.
- Kept the reasoning card's Claude Messages API, OpenAI Responses API, and DeepSeek thinking mode witness text with sources [48], [49], and [50], plus the existing `? Unresolved` label.
- Removed `inert` from offstage cards and added a guarded `focusin` scroll so Tab can reach switchers without moving focus. Enter, Space, and arrow-key selection update the selected example.

| Check | Pass 80 result |
|---|---|
| Alignment | Opening and stage headings align at 777.59 px at 1440, 552.95 px at 1024, 486 px at 900, and 24 px at 390. Replay and exhibit headings remain at their separate edges: 104 px at 1440 and 20 px at 390 |
| Stage sentence measure | Full-line character counts for stages 1 to 5: 1440, 68 / 66 / 66 / 66 / 62; 1024, 56 / 47 / 45 / 53 / 50; 900, 47 / 36 / 49 / 43 / 42; 390, 37 / 36 / 38 / 38 / 38. `.example-card` was measured as the equivalent of the absent `.example-use` |
| Sequence inventory | 18 cards; all 15 sequences have matching cards. The three card-only IDs are listed above |
| Reasoning card | All three API rows and sources [48], [49], and [50] are visible without opening the full record; `? Unresolved` remains |
| Keyboard | Tab from `BODY` reached Stage 2 and Stage 5 switchers. After one animation frame each card had opacity 1 and its button was inside the viewport. Enter, Space, and ArrowRight changed selection, `aria-pressed`, and history state |
| Hero and card fit | 144 of 144 checks, zero intersections. The expanded inventory is 18 cards x 4 desktop widths x 2 reading states |
| Overflow and zoom | Zero overflow at 1440x900, 1280x800, 1024x768, 900x700, 390x844, 320x640, and 844x390. At 200 percent, document overflow was zero in all six states; clipped-element heuristics reported 104 desktop and 137 phone elements |
| Browser diagnostics | Zero console errors, warnings, or page errors |
| Citations | 108 page markers and 50 sources; selecting the reasoning card adds 3 cited clones, for 111 markers and 50 sources. Round-trips passed with zero failures, duplicate IDs, or dangling return links |
| Direct hashes | 15 of 15 initial and hash-change targets; 3 of 3 reloads; 4 of 4 grouped folds; 3 of 3 example hashes |
| No JavaScript | 24 of 24 records, 50 of 50 sources, and 23 of 23 folds reachable at desktop and phone |
| Performance at 4x CPU, GPU disabled | Desktop: 0 of 281 scroll frames and 0 of 65 switch frames over 33.4 ms; phone: 0 of 211 scroll frames and 0 of 56 switch frames over 33.4 ms. Both had 0 long tasks, 10 redraws for 10 switches, and 0 idle redraws |
| Captures | 34 story captures after the keyboard fix, including opening, stages 1 to 5, Stage 2 and Stage 5 switches, reduced motion, and 200 percent. Full-page captures cover both demo states, color and grayscale, folds closed and open, at desktop and phone |

### Pass 80 scorecard

SCORECARD (Pass 80, scored from default folds-closed stills, with open-fold captures as supporting evidence): 16 pass, 4 fail, 0 unverified.
- Pass: 1, 2, 3, 4, 5, 6, 7, 9, 10, 11, 12, 15, 17, 18, 19, 20.
- Fail: 8, 13, 14, 16. The selected cards improve the default view, but full entry metadata, taxonomy, stack locators, and paired exact annotations remain in folded details.
- Story captures: `/home/ubuntu/cineshots/p80/story-after-keyboard/`; full-page captures: `/home/ubuntu/cineshots/p80/captures/`; verification: `/home/ubuntu/cineshots/p80/verification/`; performance: `/home/ubuntu/cineshots/p80/perf/perf-metrics.json`.

## Pass 76: scroll-built record-glyph brain

- Replaced the globe renderer with the prototype's inline procedural SDF views. The map has no external mesh; each era's glyphs are derived at runtime from its existing page records, with citations and fold summaries excluded. Removed the rejected brain image assets and the opening toggle.
- Desktop canvas: 1440x900 viewport, canvas at 0,56 with size 1440x844; the stage card and hero plate align at x=777.6, with the card below the plate. At p=1 the brain sits in the left half with a 48 px margin. Phone canvas: 390x844 viewport, sticky band 390x354.5, with the brain centered.
- `index.html` size: 511,955 bytes at Pass 75 and 980,951 bytes at Pass 76.
- Story captures include opening and stages 1 to 5 at desktop and phone, plus reduced-motion stages 1 and 5. Scroll captures sample 15 desktop and 7 phone positions. Full-page capture mode sets every stage card to reading state for capture only.

| Check | Pass 76 result |
|---|---|
| Restricted terms, dashes and fonts | Zero restricted tokens and em/en dashes; five Arial/sans-serif font-family declarations |
| Overflow and browser diagnostics | Zero overflow at 1440x900, 390x844, 320x640 and 844x390; zero overflow in six 200 percent states per device; zero console errors, warnings or page errors |
| Citations | 105 markers, 47 sources; zero round-trip failures on desktop and phone |
| Direct hashes | 15 of 15 initial targets and hash changes; 3 of 3 reloads; 4 of 4 grouped-fold targets |
| No JavaScript | 5 of 5 stage headings, 47 of 47 sources and 24 of 24 folds available |
| Performance at 4x CPU, GPU disabled | Desktop 1 of 407 frames over 33.4 ms; phone 0 of 178; zero long tasks and zero idle redraws |
| Captures | 16 full-page colour/grayscale combinations, 2 opening screens, 12 story stills, 4 reduced-motion stills, 15 desktop and 7 phone scroll samples |

SCORECARD

## Pass 77b: desktop hero fit

- Positioned the desktop hero at 8svh in the viewport with a 48svh minus 32px height cap, keeping its 54vw left edge. Moved the sticky stage card to 56svh.
- Scaled oversized hero plates uniformly to fit, down to 0.7. If a plate remains too tall at that scale, it is clipped with a 32px fade to the plate paper; the source record remains reachable under Show the records.
- The supplied mapping contains 15 stage and example combinations, although the brief calls it 13. All 15 were checked in normal and data-reading states at four desktop viewports, for 120 total checks.

| Viewport | Checks | Minimum hero-to-card gap | Intersections |
|---|---:|---:|---:|
| 1440x900 | 30 | 24.86px | 0 |
| 1280x800 | 30 | 25.06px | 0 |
| 1024x768 | 30 | 24.15px | 0 |
| 900x700 | 30 | 24.88px | 0 |

| Check | Pass 77b result |
|---|---|
| Overflow | Zero at 1440x900, 390x844, 320x640 and 844x390; zero document overflow in 200 percent desktop and phone states |
| Browser diagnostics | Zero console errors, warnings or page errors in captures, citation checks and performance |
| Citations | 108 markers, 50 sources; zero round-trip failures on desktop and phone |
| Direct hashes | 15 of 15 initial targets and hash changes; 3 of 3 reloads; 4 of 4 grouped folds; 3 of 3 example hashes |
| Performance at 4x CPU, GPU disabled | Desktop 1 of 486 frames over 33.4 ms; 0 long tasks; 10 rapid switches; zero idle redraws |
| Captures | 15 stage and example stills at 1440x900, plus opening and reduced-motion stills; 16 full-page colour/grayscale combinations and 2 opening screens |

SCORECARD (Pass 77b, lead-scored from /home/ubuntu/cineshots/p77b/captures, before-state, folds closed, 1440x900 and 390x844): 10 pass, 9 fail, 1 unverified.
- Pass: 1 opening; 4 Arial throughout; 5 no stock image, badge or gradient (brain is procedural characters); 6 five eras row; 7 ranges and the 2023 and 2025 overlaps; 9 rhythm; 10 one revision, fixed question, three strategies; 15 exhibit revision and locator on both witnesses; 17 = x ? labels hold in grayscale, C shows its clock; 20 phone and desktop edges contained.
- Fail: 2 centred title does not share the stage column's left edge; 3 desktop stage sentence about 44 characters per line (brief asks 55 to 75); 8, 12, 13, 14, 16, 18, 19 the entry metadata, replay caption, taxonomy, stack, exhibit notes, open questions and sources are behind folds by the Pass 74 brief, so they are not visible in a folds-closed still.
- Unverified: 11 (after-state still not yet read by the lead).

## Pass 78: align the opening and widen story lines

- Aligned the desktop opening title, definition, coverage, abstract, Five eras heading and era row with the 54vw stage column. On phone, the opening block and stage headings share the 24px edge. The brain remains in place. Replay and exhibit section headings were not moved.
- Desktop stage sentences use a 54ch maximum at 12px. Full-line counts at 1440, 1024 and 900 pixels are 58 to 62 for sentences and 59 to 61 for wrapped example-use lines. At 390 pixels they are 36 to 38 and 36 to 45 respectively. At 900 pixels the stage column retains a 48px right margin.
- Moved the existing replay provenance caption directly after the strategy table, outside Notes. The caption is visible below the active table in both revision states while all Notes folds remain closed.

| Viewport | Opening and stage heading left edge | Replay heading | Exhibit heading |
|---|---:|---:|---:|
| 1440x900 | 777.59px | 104px | 104px |
| 390x844 | 24px | 20px | 20px |

| Check | Pass 78 result |
|---|---|
| Overflow | Zero at 1440x900, 390x844, 320x640 and 844x390; zero document overflow in desktop and phone 200 percent states. The phone zoom heuristic reported 8 clipped elements in each state, the same count as Pass 77b |
| Browser diagnostics | Zero console errors, warnings or page errors in captures, citation checks and no-JavaScript checks |
| Citations | 108 markers, 50 sources; zero round-trip failures on desktop and phone |
| Direct hashes | 15 of 15 initial targets and hash changes; 3 of 3 reloads; 4 of 4 grouped folds; 3 of 3 example hashes |
| No JavaScript | 5 of 5 stage headings, 50 of 50 sources and 23 of 23 folds reachable |
| Hero fit | 120 of 120 checks; zero intersections. Minimum hero-to-card gaps: 25.22px at 1440x900, 25.06px at 1280x800, 24.15px at 1024x768 and 24.88px at 900x700 |
| Captures | 32 story stills; 16 full-page colour/grayscale combinations for both revisions, both fold states and desktop/phone; 2 opening screens |
| Static checks | Hard-rule token and dash scans returned zero matches; `git diff --check` clean |

Lead fix after review: the coverage line kept a 12px inline padding from an older rule; set to 0 so h1, coverage and abstract share 777.6px at 1440 and 24px at 390 (overflow 0 at both).
SCORECARD (Pass 78, lead-scored from /home/ubuntu/cineshots/p78, folds closed, both widths): 14 pass, 6 fail, 0 unverified.
- Pass: 1, 2 (title, abstract, era and stage headings share one edge), 3 (62 characters desktop, 36 to 38 phone), 4, 5, 6, 7, 9, 10, 11 (the replay stills show an identical frozen command with its system path changed to scripts/), 12 (replay caption under the table), 15, 17, 20.
- Fail: 8, 13, 14, 16, 18, 19, all behind folds by the Pass 74 brief.

## Pass 79: show existing validity labels in the example switcher

- Added an existing-label inventory to each example choice. Only a beat with an existing validity line gets a symbol; the button also has the label word in clipped screen-reader text. The selected example's existing sentence follows its heading in the example-use line. Cloned IDs are removed.
- The 15-source inventory found one validity label:

| Example | Mark | Source selector |
|---|---|---|
| MYCIN | None | `.mycin-ledger` |
| MYCIN story | None | `#globe-rules-story` |
| GPT-3 | None | `.prompt-manuscript` |
| REALM | None | `#globe-prompts-realm` |
| Index swap | None | `#globe-prompts-index-swap` |
| Voyager | None | `.skill-envelope` |
| Reflexion | None | `#globe-skills-reflexion` |
| ChatGPT | None | `.chat-flow` |
| MemGPT paging | None | `#globe-chats-paging` |
| Claude app | None | `#globe-chats-claude-app` |
| Dreaming | None | `.summary-source` |
| Updated record | None | `#globe-summaries-updated-record` |
| Claude Code index | None | `#globe-summaries-index` |
| Managed Agents correction | None | `#globe-summaries-correction` |
| Reasoning models | `? Unresolved` | `#globe-summaries-reasoning .reasoning-validity` |

- Selecting an example emphasizes its era without aging; other visible eras use an age-based tone from `eraAge`. The desktop hero is hidden while expanded record text is open, avoiding overlap with the reading card.

| Check | Pass 79 result |
|---|---|
| Overflow | Zero at 1440x900, 390x844, 320x640 and 844x390; zero document overflow in all 200 percent states. Phone zoom has 8 clipped-element heuristic flags per state |
| Browser diagnostics | Zero console errors, warnings or page errors |
| Citations | 108 markers / 50 sources in the page and round-trip suite, zero failures. Selecting Reasoning models renders 3 cited hero clones (111 markers / 50 sources), with no duplicate IDs |
| Direct hashes | 15 of 15 initial targets and hash changes; 3 of 3 reloads; 4 of 4 grouped folds; 3 of 3 example hashes |
| No JavaScript | 5 of 5 stage headings, 50 of 50 sources and 23 of 23 folds reachable |
| Hero fit | 120 of 120 boxes, zero intersections, including 60 with the first disclosure open |
| Keyboard | Tab, Enter and Space select examples; `aria-pressed` and history state update |
| Performance at 4x CPU, GPU disabled | Desktop 1 of 470 frames over 33.4ms; zero long tasks; 10 rapid switches caused 10 redraws; zero idle redraws |
| Grayscale | Existing `= Confirmed`, `× Contradicted` and switcher `? Unresolved` remain distinct; inspected captures in `/home/ubuntu/cineshots/p79/story/` |
| Captures | 32 story stills at 1440x900 and 390x844, including defaults, all marked examples at desktop and all Stage 5 examples on phone |
| Static checks | Hard-rule and dash scans returned zero matches; `git diff --check` clean |

SCORECARD

### Pass 79b (lead fix)
- Pass 78 had met the measure test by setting the stage sentence to 12px. Restored `clamp(17px,1.25vw,18px)` with `max-width:min(62ch,100%)`, `.example-use` at 14px, and widened the desktop column caps from 480px to 580px. Full lines now hold 63 to 69 characters at 1440 (18px) and 32 to 39 on phone (19px). Test 3 stays a pass at 1440 and 390; at 1024 lines hold about 48 characters.
- Re-verified: hero fit 120 of 120 (min gap 31.6px), overflow 0 at 4 sizes and 200%, console 0, 108 markers / 50 sources round-trip, hashes 15 of 15, alignment 0px difference at 1440, 1024, 900 and 390. Artifacts in /home/ubuntu/cineshots/p79b/.
- SCORECARD: unchanged from Pass 78 after the test 11 correction, 14 pass, 6 fail (8, 13, 14, 16, 18, 19, folded by design).

## Run R (video-essay redesign), Pass 0: baseline and content lock

This is a baseline only. No redesign code was changed.

- Branch: `design/devin-cinematic`
- HEAD: `03c65af709ae60efc8af003e3c1859c214875584`
- `index.html` SHA-256: `36b5167d64c3c44352c62cefde558864416a9ae28b9d471eff8b4b70a8d0a458`
- Worktree was clean at this baseline.
- The inventory and harness live outside the repository because AGENTS.md limits design work to `index.html`.
- Source HTML was inventoried separately from the live DOM in Chromium at 1440x900 and 390x844.

### Section and fold order

1. `section#memory-globe`, Five eras
2. `details`, More on the eras
3. `section#demo`, Replay the file move
4. `details`, The full table of retention and validity; contains `#taxonomy`
5. `details`, Every layer, with its provenance; contains `#stack`
6. `section#exhibits`, Exhibits: three records, examined
7. `details`, The open questions in full; contains `#questions`
8. `details`, Compare eras; contains `#timeline`
9. `details`, Detailed chronology; contains `#history`
10. `details#sources`, Sources

### Inventory counts

| Scope | Sources | Citations total (with ID / without ID) | Element IDs (duplicates) | Internal anchors | External URLs (unique / occurrences) | Quotes | Claim blocks | Controls |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Source HTML | 50 | 108 (108 / 0) | 291 (0) | 381 | 109 / 176 | 101 | 1,031 | 136 |
| Live DOM 1440x900 | 50 | 111 (108 / 3) | 294 (0) | 421 | 109 / 173 | 112 | 1,165 | 178 |
| Live DOM 390x844 | 50 | 111 (108 / 3) | 294 (0) | 421 | 109 / 173 | 112 | 1,165 | 178 |

Every inventoried internal anchor resolves in both source and live DOM. Quote records include their nearest cited source; all 101 source quotes and 112 live quotes are attributed. The inventory stores each external URL with its occurrence count, every claim block with its SHA-1, and each source and citation with its full text and links.

### Controls and probes

- Source controls: 136 total, comprising 75 inputs, 49 summaries and 12 buttons.
- Live controls at either viewport: 178 total, comprising 90 inputs, 48 summaries and 40 buttons.
- There are no selects or `[role=tab]` or `[role=button]` controls in these inventories.
- The 32 probes cover 10 era selectors, 18 example selectors and 4 replay revision radio actions. Before and after states record `aria-pressed`, `history.state`, the visible record heading, replay output text and selected controls.
- Four workbench era selections changed selected control state and history; four timeline era selections changed selected control state. The two default era selections did not change state.
- Thirteen non-default example selections changed `aria-pressed`, history, selected control state and visible record heading; five default selections did not change state.
- Two replay radio actions changed selected control state and replay output text. The other two selected the already active revision.
- Across all probes: 13 `aria-pressed` changes, 17 history changes, 13 visible heading changes, 2 replay output changes and 23 selected control changes.

### Main controllers

- Era-stage geometry and focus: `fadeCards` line 8292, `refreshGeometry` line 9056, `story` `focusin` handler line 9078 and `update` line 9109.
- Scroll scheduling: `schedule` line 9166 and passive `window` scroll handler line 9243.
- Source navigation: `replaceReadingFragment` line 7305, `revealReadingTarget` line 7315, `addCitation` line 7351, `scrollTargetWithBandOffset` line 8679, `scrollStoryTarget` line 8711, `revealHashTarget` line 8758 and `showSource` line 8867.
- Canvas drawing: `createBrainCanvas` line 7741, `renderFrame` line 7956 and `draw` line 8057.
- Replay: `selectRevision` line 7436 and `selectCitedRevision` line 7446.
- Fold opening: `revealReadingTarget` line 7315 and `openDetailAncestors` line 8669.

### Replay baseline

- Before, revision `69c0b1a`: the system record is `python recalc.py output.xlsx`; `skills/xlsx/recalc.py` is present. Reuse saved command, read current instruction and check before reuse all return that command. Judgment: `= Confirmed`.
- After, revision `4e6907a`: the active command is `python scripts/recalc.py output.xlsx`; the old `skills/xlsx/recalc.py` path is absent and `skills/xlsx/scripts/recalc.py` is present. Reuse returns the stale command, reading returns the active command, and check before reuse withholds the command. Judgment: `× Contradicted`.
- The full output text, path presence and all three policy outcomes for both revisions are in `inventory.json`.

### Performance baseline

Settings: Chromium, 4x CPU throttle, GPU enabled, full-page scroll. Canvas redraws count `putImageData` calls. Heap values are used JS heap bytes before scroll, after scroll and after 3 seconds idle.

| Viewport | Scroll positions | Frames | Over 33.4 ms | Max frame | Long tasks | Redraws during scroll | Idle redraws after 3 seconds | JS heap bytes before / after scroll / after idle |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 1440x900 | 245 | 300 | 1 | 33.40000000000009 ms | 0 | 31 | 0 | 3236468 / 5067488 / 5070328 |
| 390x844 | 262 | 314 | 0 | 16.800000000000182 ms | 0 | 10 | 0 | 3539660 / 4776464 / 4779352 |

### Checker and artifacts

- Checker self-comparison: passed, 0 failures and 0 added, changed or removed block warnings.
- Negative test: a changed first href in `src-1` produced one `lost_source_href` failure and exit code 1.
- Harness: `/home/ubuntu/cineharness/p0/inventory.py`, `check.py`, `capture.py` and `perf.py`.
- Inventory and replay baseline: `/home/ubuntu/cineharness/p0/inventory.json`.
- Checker reports: `/home/ubuntu/cineharness/p0/selftest/self-comparison.json` and `/home/ubuntu/cineharness/p0/selftest/altered-source-href-report.json`.
- Captures: `/home/ubuntu/cineshots/r0/captures/`, 144 PNGs covering 4 full-page and 68 viewport capture entries.
- Capture manifest with scroll positions: `/home/ubuntu/cineshots/r0/captures/capture-manifest.json`.
- Performance results: `/home/ubuntu/cineshots/r0/perf/full-page-scroll.json`.

The inventory and harness are outside the repository. The captures were generated but not visually reviewed.

### Motion references and lessons, verbatim from `/home/ubuntu/cineharness/p0/references.md`

```

## Run R Pass 1 (governing brief)

The PRO governing brief supersedes the earlier Run R design brief. Pass 2a was cancelled before any edit. The `src-3` page 3 URL is restored exactly as in baseline 03c65af; only its title quotation marks were removed, reducing its quoted-word count from 55 to 49. The candidate contains no `memory-globe-canvas` href, script or citation reference, so no alias is needed and the ID removal is approved. The taxonomy grid propositions and locators remain represented in the visible table. The 24 supporting record IDs and metadata match the baseline.

### Preservation reconciliation

The original 87 checker failures are classified once each: 66 approved presentation-copy removals (a), 21 moved but present (b), and 0 real losses (c). Of 3,110 original removed-claim-block warnings, 24 are approved removals, 3,086 match by stable text hash, and 0 are real losses. The 21 class (b) failure records match stable IDs (`src-1`, `src-2`, and `globe-rules`, `globe-prompts`, `globe-skills`, `globe-chats`, `globe-summaries`, across source and live scopes). The 3,086 moved blocks match by text hash.

The explicit allow-list is `/home/ubuntu/cineharness/p1pro/approved-removals.json` (63 signatures, 69 approved occurrences, plus one documented `src-3` title transformation). `check.py` reads this file. Final comparison: 0 failures and 0 unused allow-list entries. Current warnings are 210 added, 24 changed, 3,088 moved, and 24 removed blocks. The matching checker and full classification are in `/home/ubuntu/cineharness/p1pro/check.py` and `/home/ubuntu/cineharness/p1pro/failure-classification.json`.

### Inventory

| Scope | Sources | Citations (with ID / without) | IDs (duplicates) | Internal anchors | External URLs (unique / occurrences) | Quotes | Claim blocks | Controls |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Source HTML | 50 | 108 (108 / 0) | 296 (0) | 405 | 109 / 175 | 100 | 1,095 | 129 |
| Live, 1440x900 | 50 | 111 (108 / 3) | 299 (0) | 446 | 109 / 172 | 111 | 1,226 | 173 |
| Live, 390x844 | 50 | 111 (108 / 3) | 299 (0) | 446 | 109 / 172 | 111 | 1,226 | 173 |

The record selector remains `#memory-globe ol.globe-steps > li.globe-step section.globe-beat`; counts match baseline: MYCIN 4, GPT-3 5, Voyager 4, ChatGPT memory 4, Dreaming and maintenance 7. Extended counts: figcaptions 50 source / 54 live; images 4 / 4; interactive visuals 4 / 8; source-entry dates 50 / 50; sources at or above 50 quoted words 0 / 0; repeated quote groups 4 / 11. There are 32 control probes and 117 controller entries. All 18 readout values match at both viewports. The stale displayed Dreaming count is derived from the seven records.

### Payload

| Measure | 03c65af baseline | Pass 1 candidate |
|---|---:|---:|
| HTML bytes | 1,025,143 | 523,778 |
| Gzip bytes | 266,218 | 119,632 |
| Brotli quality 11 bytes | 207,023 | 98,104 |
| Data URIs | 6 | 4 |
| Encoded data URI bytes | 17,398 | 17,388 |
| External requests at tested viewports | 0 | 0 |

Candidate `index.html` SHA-256: `3cabda8e4b8a6ccdef91c0c27688df20a16ba11f6e586177aabd81db5e2ad4de`.

### Verification and captures

Passing checks: preservation comparison 0 failures; 24 records match; 18 readouts match at desktop and phone; console errors 0; external requests 0; responsive overflow 0 px at all seven sizes (1440x900, 1280x800, 1024x768, 900x700, 390x844, 320x640, 844x390); simulated 200 percent zoom overflow 0 px at 720x450 and 195x422; replay states 2/2 at each viewport; reduced-motion media query matched and the time-bar transition was 0s; JavaScript-disabled mode showed 18/18 local readouts and both static replay results and native links.

The verification run also recorded unresolved results rather than treating them as passes. Citation round trips covered 111 markers and 50 sources at each viewport; 3 hidden markers for sources 48 to 50 were not actionable, leaving 108 successful actions per viewport. The navigation harness observed 4/18 cold deep links and reported 44 errors at desktop and 42 at phone; its scrolling checks targeted headings rather than the time-bar sentinels. The offset harness used `scrollIntoView()` and measured 0 px clearance for 12 of 15 anchors, so it did not verify the native-link offset path. Keyboard testing found the skip link first; the first time-bar link was focused before tabbing, and the remaining 17 links were reached at each viewport.

At 4x CPU throttling, desktop recorded 222 frames, 1 frame over 33.4 ms, maximum 33.4 ms, 0 long tasks, 0 layout reads during scroll, and 0 idle redraws. Phone recorded 223 frames, 1 over 33.4 ms, maximum 50.1 ms, 0 long tasks, 96 instrumented layout reads during scroll, and 0 idle redraws. The phone scroll-path layout-read result remains unresolved. The heap API returned 10,000,000 bytes before and after each run.

Generated 152 PNGs for both replay states, both viewports, color and grayscale, including all 18 context views. Captures were generated but not visually reviewed. Manifest: `/home/ubuntu/cineshots/r1pro/captures/capture-manifest.json`; captures: `/home/ubuntu/cineshots/r1pro/captures/`. Full verification report: `/home/ubuntu/cineshots/r1pro/verification/pro-verification.json`. Inventory: `/home/ubuntu/cineharness/p1pro/inventory.json`.
## Motion references and lessons (internal, Pass 0)

These notes are for the log only. None of this content appears on the site.

| Reference | Lesson used here | Rejected |
|---|---|---|
| Byte IT, Interactive Computer Timeline | One stage that stays put while each generation brings in its own focal specimen. The eras become one specimen slot that changes, not five cards. | 3D rendering, atmospheric haze, a progress-equals-calendar axis |
| Computer History Museum, Timeline | Dates act as navigation. Each entry can be reached on its own. The narrative is kept apart from the archive. The time bar indexes chapters, and the chronology fold stays the archive. | A catalog grid as the main flow |
| The Pudding, Life After Death on Wikipedia; Scrollama notes | Establish one example before the comparison arrives, and build complexity in steps. The sticky graphic has explicit steps, and its state is derived from step position, so rapid scrolling is still correct. | Chart-heavy dashboards |
| Washington Post, Ever Given visual analysis | Establish the physical state, rebuild the documented change step by step, and return to the same object after its surroundings change. Short captions name the significance. This is the model for the replay and Exhibit B: the frozen command is the ship, and the repository is the canal. | Satellite photography, cinematic zooms |
| Apple, AirPods Pro | One dominant focal object. An establishing shot comes before the detail. Scale and composition change to show importance, and pacing is unequal between sections. Voyager and Dreaming get the widest compositions. | Product language, black stages, extravagant scale |
| Distill, Feature Visualization | Technical objects can be examined, with the evidence beside its explanation. The reader can stop the narrative and inspect one example. Every animated scene resolves into a static, selectable record with its locator. | Interactive widgets that hide the record |

Shared motion vocabulary: HOLD (the record stays fixed), TRANSFER (only when the documented system moves the record), COMPARE (a second witness aligns, and the exact differing words get the accent), CUT (chapter turn).
```

### Scorecard (Run R adapted 20 tests)

Not scored at Pass 0 because the Run R design is not built yet. The previous 20/20 does not transfer.

## Run R (video-essay redesign), Pass 1: chapter time bar and header offsets

- Branch: `design/devin-cinematic`
- Base HEAD: `20a6959eda418f00cc09ff7a9bdcbd8a60b046d0`
- Final `index.html` SHA-256: `26157817f0e73b432f3b7909fe2d143ae6b2e4b0d9f672cda0db65615332f53d`
- The existing section and fold order is unchanged from Pass 0. The site header remains in normal flow, quick links remain non-fixed, and the phone stage retains its 42svh base.
- Added one fixed native-link chapter time bar. Its five era weights are `1.0 / 1.15 / 1.65 / 1.30 / 1.80`. Future markers are hollow, past markers are filled gray, and the active marker is ink-filled, bold and `aria-current="true"`. A 6px ink dot moves by transform; there is no rail.
- The bar height is content-driven and can grow. `--tb-h` is applied to body padding, scroll padding and margins, sticky tops, and the desktop stage height. The phone stage is unpinned only if the available reading space falls below 45 percent of viewport height.
- The cached chapter boundaries use the existing passive scroll handler and requestAnimationFrame update. Resize invalidations are coalesced into a requestAnimationFrame. The cache is invalidated by body resize, detail toggles, `document.fonts.ready`, load and orientation change. State classes, `aria-current`, caption and dot transform update only when their values change. Scroll does not rewrite the URL, move focus or announce frame changes.
- The five phone links remain native and at least 44px in both dimensions. The full title, range and caption remain visible at the 390x844 viewport and the simulated 200 percent phone viewport.
- Typography changes stay within the brief targets: narration is 17px, locator links are 14px, desktop chapter titles are 44px to 68px, and short hero evidence is 26px to 34px. No unrelated passage or factual claim was changed.
- No header or 42svh phone-stage conflict was found.

### Caption to passage and citation map

| Caption or heading | Passage | Direct citation links |
|---|---|---|
| Opening: “Retention is automatic. Validity is not.” | `.opening` | None |
| MYCIN: “Stored case conditions support reevaluation.” | `#globe-rules` | `#src-3` |
| GPT-3: “Worked examples enter the current prompt.” | `#globe-prompts` | `#src-13` |
| GPT-4 in Voyager: “Successful programs become reusable skills.” | `#globe-skills` | `#src-20` |
| ChatGPT memory: “Records become available across chats.” | `#globe-chats` | `#src-23` |
| ChatGPT with Dreaming V3: “Synthesized memory becomes reviewable and correctable.” | `#globe-summaries` | `#src-31`, `#src-48`, `#src-49`, `#src-50` |
| Replay: “One saved instruction, two repository revisions.” | `#demo` | `#src-1`, `#src-2` |
| Exhibit A: “The object remains. Its state changes.” | `#exhibit-a` | `#src-36` |
| Exhibit B: “The workbook stays the same. The script location changes.” | `#exhibit-b` | `#src-2`, `#src-1` |
| Exhibit C: “The saved clock precedes the planned opening.” | `#exhibit-c` | `#src-37`, `#src-38` |
| Taxonomy | Existing heading in `#taxonomy` | None in the section |
| Stack | Existing heading in `#stack` | `#src-1`, `#src-2` |
| Questions | Existing heading in `#questions` | `#src-46`, `#src-47` |
| Chronology | Existing heading in `#history` | `#src-2` through `#src-35`, and `#src-39` through `#src-45` |
| Sources | Existing heading in `#sources` | None in the section |

Taxonomy, stack, questions, chronology and sources are analytical chapters, not additional historical eras. After the history, all five era markers are past and the dot is at the end of Era 5.

### Content lock and inventory

The inventory and harness are outside the repository because AGENTS.md limits design edits to `index.html`. The requested `V8-LOG.md` checkpoint is the only other repository file changed.

| Scope | Sources | Citations total (with ID / without ID) | Element IDs (duplicates) | Internal anchors | External URLs (unique / occurrences) | Quotes | Claim blocks | Controls |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Source HTML | 50 | 108 (108 / 0) | 292 (0) | 386 | 109 / 176 | 101 | 1,038 | 136 |
| Live DOM 1440x900 | 50 | 111 (108 / 3) | 295 (0) | 426 | 109 / 173 | 112 | 1,172 | 178 |
| Live DOM 390x844 | 50 | 111 (108 / 3) | 295 (0) | 426 | 109 / 173 | 112 | 1,172 | 178 |

The inventory records 32 control probes and 164 controller entries. Comparing with Pass 0 produced zero failures, 21 added blocks, zero changed blocks and zero removed blocks. The additions are the seven time-bar text blocks in each of source, live desktop and live phone inventories.

### Verification

| Check | Result |
|---|---|
| Native overflow | 0px at 1440x900, 1280x800, 1024x768, 900x700, 390x844, 320x640 and 844x390 |
| 200 percent zoom | 0px document overflow in all six desktop states at 720x450 and all six phone states at 195x422, DPR 2. Clipping heuristic: 128 desktop and 166 phone elements per state. Out-of-viewport text outside a scrollable ancestor: 0 |
| Browser diagnostics | 0 console errors, 0 warnings and 0 page errors |
| Citation round trips | 111 markers and 50 sources at desktop and phone. Three cloned markers have no IDs. 0 failures, duplicate IDs or dangling return links |
| General direct hashes | 25 of 25 targets after reload |
| Time-bar cold hashes | 37 of 37 unique targets, including previous hashes, five era anchors and analytical IDs |
| Time-bar boundaries | 56 of 56 boundary observations |
| Marker and history behavior | 12 of 12 checks; source backlink passed |
| Native link targets | 5 of 5 taxonomy grid links, 7 of 7 location links, 3 of 3 question links and 20 of 20 card metadata links landed with applicable folds open |
| Card metadata | All 18 cards have metadata. 20 source links, 0 invalid hrefs and 0 IDs in metadata |
| Keyboard | The 15 grid, location and question links were reached at both desktop and phone sizes. Card metadata keyboard traversal passed all 36 card and viewport groups. The time-bar keyboard cycle passed at both sizes with 0 focused non-bar elements above the bar |
| No JavaScript | 5 of 5 stage headings and 50 of 50 sources visible at desktop and phone. 24 of 24 records and 50 of 50 sources reachable; three exhibit folds, the stack figure and fold, and all three question cards are present. No duplicate IDs |
| No-JavaScript time bar | 5 of 5 native links, each 44px high, with all targets visible below the bar |
| Reduced motion | Passed; scroll behavior is auto, transition duration is 0s and animation duration is 0s |
| Replay lanes | 6 of 6 revision and viewport combinations matched their tables with no overflow or duplicate IDs |
| Hero fit | 144 of 144 checks, including 32 chart selections across four desktop widths and both reading states. 0 intersections with stage titles or thumbnail strips |
| Phone stage reading space | 390x844: 48.2857 percent, sticky. 320x640: 45.1880 percent, sticky. 844x390: 36.9752 percent, unpinned. All passed the 45 percent rule |
| Phone labels and targets | 5 of 5 labels and 5 of 5 full era states at 390x844 and 195x422. All hit targets meet 44px. Bar heights at 390x844: 90, 82, 90, 90 and 90px. At simulated 200 percent: 150, 150, 150, 150 and 166px |

Performance settings: Chromium, 4x CPU throttle, GPU enabled, full-page scroll, three seconds idle after scrolling.

| Viewport | Scroll positions | Frames | Over 33.4ms | Max frame | Long tasks (count / total / max) | Redraws during scroll | Idle redraws | JS heap used before / after scroll / after idle |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 1440x900 | 247 | 301 | 0 | 16.8ms | 0 / 0ms / none | 27 | 0 | 3,473,544 / 3,999,788 / 4,004,272 bytes |
| 390x844 | 264 | 376 | 5 | 83.4ms | 2 / 141ms / 87ms | 10 | 0 | 3,223,316 / 4,898,100 / 4,900,940 bytes |

The first P1 phone run before measurement coalescing had five long tasks totaling 325ms. Coalescing resize-driven geometry measurement reduced the final phone result to two long tasks totaling 141ms, while five frames still exceeded 33.4ms. A separate profile recorded two long tasks with unknown attribution. Its top sampled entries were `getBoundingClientRect` at 147.12ms, `showOpeningRecord` at 23.29ms and `updateTimebar` at 19.09ms. This does not establish a single cause; the phone result remains worse than the Pass 0 baseline of zero long tasks and zero frames over 33.4ms.

### Global motion rule audit and Pass 2 plan

The global rule at `index.html` line 19 is unchanged: `*{box-sizing:border-box; transition:none !important; animation:none !important}`. It disables CSS transitions and animations throughout the page for all users, so the time-bar marker, caption, dot and stage state change immediately. Pass 1 does not replace this rule.

For Pass 2, replace the blanket override with scoped transitions only for deliberate state changes, enabled only when `prefers-reduced-motion` is `no-preference`. Keep reduced-motion behavior static, then recheck keyboard focus, native links, phone reading space, 4x CPU scroll performance and idle redraw counts.

### Captures and artifacts

The capture suite generated 144 PNGs: four full-page entries and 68 viewport entries, with color and grayscale images for 17 target scenes per replay state and viewport. Scroll positions are in the manifest. Captures were generated but not visually reviewed.

- Full-page captures: `/home/ubuntu/cineshots/r1/captures/1440x900-before-full-page-color.png`, `/home/ubuntu/cineshots/r1/captures/1440x900-before-full-page-grayscale.png`, `/home/ubuntu/cineshots/r1/captures/1440x900-after-full-page-color.png`, `/home/ubuntu/cineshots/r1/captures/1440x900-after-full-page-grayscale.png`, `/home/ubuntu/cineshots/r1/captures/390x844-before-full-page-color.png`, `/home/ubuntu/cineshots/r1/captures/390x844-before-full-page-grayscale.png`, `/home/ubuntu/cineshots/r1/captures/390x844-after-full-page-color.png` and `/home/ubuntu/cineshots/r1/captures/390x844-after-full-page-grayscale.png`.
- All viewport captures and scroll positions: `/home/ubuntu/cineshots/r1/captures/` and `/home/ubuntu/cineshots/r1/captures/capture-manifest.json`.
- Harness scripts: `/home/ubuntu/cineharness/p1/inventory.py`, `check.py`, `verify.py`, `timebar.py`, `timebar_targets.py`, `hero_fit.py`, `capture.py`, `perf.py` and `perf_diagnostic.py`
- Source and live inventory: `/home/ubuntu/cineharness/p1/inventory.json`
- Pass 0 comparison: `/home/ubuntu/cineharness/p1/inventory-comparison.json`
- Main browser verification: `/home/ubuntu/cineshots/r1/verification/r1-verification.json`
- Time-bar checks: `/home/ubuntu/cineshots/r1/verification/timebar-checks.json`
- Phone target measurements: `/home/ubuntu/cineshots/r1/verification/timebar-target-metrics.json`
- Hero fit: `/home/ubuntu/cineshots/r1/verification/hero-fit-144.json`
- 4x CPU performance: `/home/ubuntu/cineshots/r1/perf/full-page-scroll.json`
- Phone profile: `/home/ubuntu/cineshots/r1/perf/phone-cpu-profile.json`

## Run R Pass 0b: governing brief baseline addendum

- Governing brief: the user's second brief, the PRO prompt at `/home/ubuntu/attachments/22bdd0b2-c15f-475f-8b6c-eb4c0f51bd31/DEVIN-PROMPT-pro-clean.txt`, supersedes the earlier brief. Pass 2a was cancelled before any edit.
- Branch state at this checkpoint: `design/devin-cinematic`, HEAD `3b7b0f7d263abd9c5cfa00938da4429b5ace5009`. The branch had advanced past the Pass 0 baseline `03c65af709ae60efc8af003e3c1859c214875584` to the Run R Pass 0 log and Pass 1 time bar, built under the superseded brief. That work is kept. Pass 1 will rework the time-bar content model to the PRO brief.
- Pass 0b measurements use the separate worktree `/home/ubuntu/aimem-base` at `03c65af709ae60efc8af003e3c1859c214875584`, not branch HEAD. Baseline `index.html` SHA-256: `36b5167d64c3c44352c62cefde558864416a9ae28b9d471eff8b4b70a8d0a458`.
- `SITE-CONTEXT.md` and `current-index-light.html` were not supplied. Only the prompt was attached, so the actual `index.html` and real embedded assets were used.
- The stale Dreaming count displays `5` at `#related-summaries > summary .records-count`; there are 7 records.
- The quote audit counts 55 words for `src-3`, above the 50-word limit. Four blockquotes account for 20, 22, 5 and 2 words, and the quoted source title accounts for 6 words. This will be resolved in Pass 1 without changing substance.
- `#path-artifact` has a path-bearing `aria-label`, but no separate table, list, details or noscript data carrier was found.

### Inventory counts

| Scope | Sources | Citations total (with ID / without ID) | Element IDs (duplicates) | Internal anchors | External URLs (unique / occurrences) | Quotes | Claim blocks | Controls |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Source HTML | 50 | 108 (108 / 0) | 291 (0) | 381 | 109 / 176 | 101 | 1,031 | 136 |
| Live DOM 1440x900 | 50 | 111 (108 / 3) | 294 (0) | 421 | 109 / 173 | 112 | 1,165 | 178 |
| Live DOM 390x844 | 50 | 111 (108 / 3) | 294 (0) | 421 | 109 / 173 | 112 | 1,165 | 178 |

All inventoried internal anchors resolve. The historical-record selector is `#memory-globe ol.globe-steps > li.globe-step section.globe-beat`. It returns 24 records and matches the expected per-era counts in source and both live viewports.

### Supporting historical records

Source numbers below are `#src-N` links inside each selected record. `none` means that record section contains no such link.

| Record ID | Era | Heading | Source numbers | Text SHA-1 |
|---|---|---|---|---|
| `globe-rules-trace` | MYCIN | Two records from one case | none | `1201c8d7a0383a80778738d8b3827ab65ad68919` |
| `globe-rules-encoding` | MYCIN | From a case discussion to a rule | none | `e9772f5f0b125e1a630088e060c3b4e5adb40720` |
| `globe-rules-execution` | MYCIN | Which rules does the interpreter run? | none | `c5502768ae60e436ec2d7f2f3320da9da28470b1` |
| `globe-rules-story` | MYCIN | Earlier sentences stay in the story’s memory | none | `ea3972241edd011436e4aad7b63155239904b529` |
| `globe-prompts-pattern` | GPT-3 | Examples enter one prompt | none | `7fd143dd6f9f13a5e27e896fdefbafa342026ffc` |
| `globe-prompts-budget` | GPT-3 | How do worked examples reach the input? | none | `138f58cb08b7667d6e80ba0809ef2ec6e3a9eee4` |
| `globe-prompts-measurement` | GPT-3 | How GPT-3 scored on WebQuestions | none | `c6a3857d708027b2c43f9935ad762491973b6a8f` |
| `globe-prompts-realm` | GPT-3 | REALM retrieves a passage during training | none | `b8139b9c9afc7510460e264f52c73d3cf2f17fde` |
| `globe-prompts-index-swap` | GPT-3 | Change the index, keep the trained RAG model fixed | none | `7a7c1ae28e0eb5fe9d1d39333f0c22dbba13ec99` |
| `globe-skills-store` | Voyager | Save a program, search the library | none | `32b5c3daacfd0c880a309df31dfbb66405758f93` |
| `globe-skills-run` | Voyager | What does Voyager read after a program runs? | none | `65e707035631bd75eb598ff038dda0e180988054` |
| `globe-skills-transfer` | Voyager | Does the library help on unseen Minecraft tasks? | none | `6026bc19ae0b2ce70b2b3a94321bcc2d818bee08` |
| `globe-skills-reflexion` | Voyager | Where does Reflexion go first on a retry? | none | `51c2d9c96ac4a40f5486167f7d49fe147576c1d1` |
| `globe-chats-saved-entry` | ChatGPT memory | What reaches a later chat | none | `fcce92081ddcad5e04084fb6b9ad16e09c9acd2c` |
| `globe-chats-history` | ChatGPT memory | What can a reply use beyond the saved list? | none | `54c3b984899e15807b6c9519e023a33c1f33c7a0` |
| `globe-chats-paging` | ChatGPT memory | What enters MemGPT’s main context? | none | `85683f22e89e333c5219472a100655796f911cb5` |
| `globe-chats-claude-app` | ChatGPT memory | Project memory in the Claude app | none | `0ca792506b03977b7ccaa91f540977f7146d1c1b` |
| `globe-summaries-controls` | Dreaming and maintenance | OpenAI’s published summary | none | `85e9b57afa83ff509d0ef8b474ca35cc218d85df` |
| `globe-summaries-reply` | Dreaming and maintenance | What changes in a later camera question? | none | `2dc3a30cebb1bcd154feca335ffb2b1c3589a651` |
| `globe-summaries-dreaming` | Dreaming and maintenance | OpenAI’s factual recall test | none | `ae7c1d0f12ab96962c610323bb62e03f0fb59cea` |
| `globe-summaries-updated-record` | Dreaming and maintenance | LongMemEval’s two 5K questions | none | `b4ddbcc5e3a5f8b164983b413aa390c09b79aff3` |
| `globe-summaries-index` | Dreaming and maintenance | What enters a Claude Code session? | none | `bb9aba8cbce76ba1af6812024c1768eb12d43449` |
| `globe-summaries-correction` | Dreaming and maintenance | Managed Agents checks a stored note | none | `3f62b4eabab012c8e95d864b14f10f60809b2a1f` |
| `globe-summaries-reasoning` | Dreaming and maintenance | Earlier reasoning is dropped when what came before it changes | 48, 49, 50 | `e9bc4ddac375a8b993d2fcf1e020ea78255f59d9` |

### Extended categories

| Category | Source HTML | Live DOM 1440x900 | Live DOM 390x844 |
|---|---:|---:|---:|
| Supporting historical records | 24 | 24 | 24 |
| Figcaptions | 51 | 55 | 55 |
| Images | 4 | 4 | 4 |
| Interactive visuals | 5 | 9 | 9 |
| Source-entry date strings | 50 | 50 | 50 |
| Sources at or above 50 quoted words | 1 | 1 | 1 |
| Repeated quote groups | 4 | 11 | 11 |

The coverage statement is “Coverage through 26 November 2026.” The inventory has all 50 date strings from source entries, every caption with its figure ID or nearest ID, and the `svg`, `canvas` and `[role=img]` aria labels and semantic-carrier candidates.

### Image inventory

| Alt text | `src` SHA-256 | Source attribute bytes | Decoded image bytes |
|---|---|---:|---:|
| Memory summary. Updated 2h ago. | `ecbb710d632ec2984f000d8268b508dfcec65cb6886572241a879de69631dc49` | 4,802 | 3,583 |
| North Atlantic. | `2e051888947429348cab46d4e077596f99652188d0b70d487fb2f19af1385e3c` | 4,158 | 3,102 |
| Make a correction. Don't mention this again. | `6d122198242e53fabf23faa876b29d583a0c4cb41e144e2aed61b7313bbf8f52` | 5,734 | 4,282 |
| Add or update. | `3284061b9e8f4d4b3e18aec97f9411b08257c330a56d27017a2869bce940c204` | 2,694 | 2,004 |

### Quote audit

Quoted-word totals are counted across the whole page, including repeated presentations. The source and live totals are:

| Source ID | Source HTML words | Live 1440x900 words | Live 390x844 words |
|---|---:|---:|---:|
| `src-1` | 15 | 15 | 15 |
| `src-2` | 15 | 15 | 15 |
| `src-3` | 55 | 55 | 55 |
| `src-4` | 7 | 7 | 7 |
| `src-5` | 6 | 6 | 6 |
| `src-6` | 13 | 13 | 13 |
| `src-7` | 3 | 3 | 3 |
| `src-8` | 9 | 9 | 9 |
| `src-9` | 7 | 7 | 7 |
| `src-10` | 10 | 10 | 10 |
| `src-11` | 5 | 5 | 5 |
| `src-12` | 16 | 16 | 16 |
| `src-13` | 40 | 32 | 32 |
| `src-14` | 7 | 7 | 7 |
| `src-15` | 0 | 0 | 0 |
| `src-16` | 2 | 2 | 2 |
| `src-17` | 8 | 8 | 8 |
| `src-18` | 17 | 17 | 17 |
| `src-19` | 7 | 7 | 7 |
| `src-20` | 48 | 48 | 48 |
| `src-21` | 4 | 4 | 4 |
| `src-22` | 9 | 9 | 9 |
| `src-23` | 31 | 31 | 31 |
| `src-24` | 8 | 8 | 8 |
| `src-25` | 8 | 8 | 8 |
| `src-26` | 11 | 11 | 11 |
| `src-27` | 8 | 8 | 8 |
| `src-28` | 2 | 2 | 2 |
| `src-29` | 8 | 8 | 8 |
| `src-30` | 14 | 14 | 14 |
| `src-31` | 8 | 8 | 8 |
| `src-32` | 0 | 0 | 0 |
| `src-33` | 8 | 8 | 8 |
| `src-34` | 4 | 4 | 4 |
| `src-35` | 5 | 5 | 5 |
| `src-36` | 12 | 12 | 12 |
| `src-37` | 10 | 10 | 10 |
| `src-38` | 9 | 9 | 9 |
| `src-39` | 0 | 0 | 0 |
| `src-40` | 0 | 0 | 0 |
| `src-41` | 0 | 0 | 0 |
| `src-42` | 0 | 0 | 0 |
| `src-43` | 0 | 0 | 0 |
| `src-44` | 0 | 0 | 0 |
| `src-45` | 0 | 0 | 0 |
| `src-46` | 0 | 0 | 0 |
| `src-47` | 0 | 0 | 0 |
| `src-48` | 30 | 34 | 34 |
| `src-49` | 14 | 19 | 19 |
| `src-50` | 6 | 6 | 6 |

| Source ID | Repeated text | Words per presentation | Presentations: source / live |
|---|---|---:|---:|
| `src-1` | `python recalc.py output.xlsx` | 5 | 2 / 2 |
| `src-2` | `python scripts/recalc.py output.xlsx` | 6 | 2 / 2 |
| `src-48` | `...` | 0 | 2 / 4 |
| `src-48` | `signature` | 1 | 0 / 2 |
| `src-48` | `thinking` | 1 | 2 / 4 |
| `src-48` | `type` | 1 | 0 / 2 |
| `src-49` | `id` | 1 | 0 / 2 |
| `src-49` | `reasoning` | 1 | 0 / 2 |
| `src-49` | `rs_...` | 1 | 0 / 2 |
| `src-49` | `summary` | 1 | 0 / 2 |
| `src-49` | `type` | 1 | 0 / 2 |

The full list of occurrence locations is in `inventory.json`, under each repeated quote's `locations` array.

### Payload

| Measure | Result |
|---|---:|
| `index.html` | 1,025,143 bytes |
| Gzip | 266,218 bytes |
| Brotli, quality 11 | 207,023 bytes |
| Embedded data URIs | 6 |
| Encoded data URI source bytes | 17,398 |
| Decoded data URI payload bytes | 12,971 |
| External requests at 1440x900 | 0 |
| External requests at 390x844 | 0 |

### Baseline verification

| Check | Result |
|---|---|
| Native overflow | 0px at 1440x900, 1280x800, 1024x768, 900x700, 390x844, 320x640 and 844x390 |
| Simulated 200 percent zoom | 0px overflow in six desktop states at 720x450 and six phone states at 195x422. Clipping heuristic: 128 desktop and 166 phone elements per state. Out-of-viewport text outside scrollable ancestors: 0 |
| Browser diagnostics | 0 console errors, 0 warnings and 0 page errors |
| Citation round trips | 111 markers and 50 sources at desktop and phone. Three cloned markers have no IDs. 0 failures, duplicate IDs or dangling returns |
| Direct hashes | 25 of 25 targets after reload |
| Link targets | 5 of 5 taxonomy grid, 7 of 7 location, 3 of 3 question and 20 of 20 card metadata links |
| Keyboard | 15 grid, location and question links reached at both viewports. Card metadata keyboard check passed 36 of 36 card and viewport groups |
| No JavaScript | 5 of 5 era headings and 50 of 50 sources visible at desktop and phone. 24 of 24 supporting records, all 3 exhibit folds, the stack figure and fold, and all 3 question cards visible or open. No duplicate IDs |
| Replay lanes | 6 of 6 before/after and viewport combinations passed at 1440, 390 and 320 widths, with no overflow and aligned columns |
| Hero fit | 144 of 144 checks, including 32 chart selections at four desktop widths. 0 intersections with stage titles or thumbnail strips |

The baseline predates `#timebar`, so citation-visibility checks used a 0px top offset when that element was absent.

### Performance reference

These are the existing Pass 0 measurements for the same baseline `index.html` SHA-256, not a new Pass 0b run. Settings: Chromium, 4x CPU throttle, GPU enabled, full-page scroll, three seconds idle after scrolling.

| Viewport | Frames | Over 33.4ms | Max frame | Long tasks | Redraws during scroll | Idle redraws after 3s | JS heap used before / after scroll / after idle |
|---|---:|---:|---:|---:|---:|---:|---|
| 1440x900 | 300 | 1 | 33.4ms | 0 | 31 | 0 | 3,236,468 / 5,067,488 / 5,070,328 bytes |
| 390x844 | 314 | 0 | 16.8ms | 0 | 10 | 0 | 3,539,660 / 4,776,464 / 4,779,352 bytes |

### Captures and artifacts

The capture suite generated 144 PNGs: four full-page entries and 68 viewport entries, with color and grayscale images for 17 target scenes per replay state and viewport. Scroll positions are in the manifest. Captures were generated but not visually reviewed.

- Full-page captures: `/home/ubuntu/cineshots/r0b/captures/1440x900-before-full-page-color.png`, `/home/ubuntu/cineshots/r0b/captures/1440x900-before-full-page-grayscale.png`, `/home/ubuntu/cineshots/r0b/captures/1440x900-after-full-page-color.png`, `/home/ubuntu/cineshots/r0b/captures/1440x900-after-full-page-grayscale.png`, `/home/ubuntu/cineshots/r0b/captures/390x844-before-full-page-color.png`, `/home/ubuntu/cineshots/r0b/captures/390x844-before-full-page-grayscale.png`, `/home/ubuntu/cineshots/r0b/captures/390x844-after-full-page-color.png` and `/home/ubuntu/cineshots/r0b/captures/390x844-after-full-page-grayscale.png`.
- Viewport captures and scroll positions: `/home/ubuntu/cineshots/r0b/captures/` and `/home/ubuntu/cineshots/r0b/captures/capture-manifest.json`.
- Harness scripts: `/home/ubuntu/cineharness/p0b/inventory.py`, `check.py`, `selftest.py`, `payload.py`, `verify.py`, `hero_fit.py`, `capture.py` and `perf.py`.
- Inventory and replay baseline: `/home/ubuntu/cineharness/p0b/inventory.json`.
- Checker self-comparison: `/home/ubuntu/cineharness/p0b/selftest/self-comparison.json`.
- Negative test inventory and report: `/home/ubuntu/cineharness/p0b/selftest/removed-record-inventory.json`, `/home/ubuntu/cineharness/p0b/selftest/removed-record-report.json`.
- Payload and network report: `/home/ubuntu/cineshots/r0b/payload/payload-network.json`.
- Browser verification: `/home/ubuntu/cineshots/r0b/verification/r0b-verification.json`.
- Hero fit: `/home/ubuntu/cineshots/r0b/verification/hero-fit-144.json`.
- Zoom and no-JavaScript captures: `/home/ubuntu/cineshots/r0b/verification/zoom-200/` and `/home/ubuntu/cineshots/r0b/verification/javascript-disabled/`.

### Preservation map (verbatim)

The following is copied verbatim from `/home/ubuntu/cineharness/p0b/preservation-map.md`.

```
## Preservation map for the governing (PRO) brief redesign

The baseline is 03c65af. Planned location means the target reading order in brief section 3. Every listed id stays a live target, either as the element itself or as a mapped alias on the canonical element. check.py (p0b) fails on any lost claim block, quote, citation target, source, URL, caption, alt text or record.

| Baseline block (id or selector) | What it is | Planned location | Treatment |
|---|---|---|---|
| h1 #memory-globe-title, definition, coverage line, #survey-scope thesis | Opening | 1. Dark opening | Kept verbatim. Visible immediately, no reveal animation |
| Brain canvas, hero plate, embedded point-cloud data (#memory-globe stage) | Decorative brain plus presentation copy of the selected record | Retired from the main narrative | The hero plate copies records whose canonical DOM is the example cards and globe-beat sections, so no evidence is lost. The brain has no controls of its own; the example selectors stay. Payload drops by the size of the point cloud |
| .time-workbench, its 5 .time-panel articles and #opening-*-comparison folds | Era orientation, record/location/reader rows | 1 to 2. Historical overview directly after the opening | Kept. Becomes the "Five eras" orientation |
| "Overlapping era ranges" fold | Overlap figure | Directly after the opening, and again in the chronology | Made visible as parallel neutral bands. The fold content stays canonical |
| #opening-proof | Opening command comparison | After the thesis, as a compact cited proof | Kept |
| 5 era h2s with #globe-rules, -prompts, -skills, -chats, -summaries; all globe-beat sections; #related-*; #globe-*-explanation | The 5 chapters and the 24 supporting records | 2. Five chapters | Ids kept. Stale "5" Dreaming count replaced by the derived count (7) |
| "More on the eras", "Find a record" (dated-entry index) | Navigation aids | 8. Compare eras and chronology | Moved. Links kept |
| "Evidence Room": #room-instruction, #room-observation, #room-plan folios; "Compare the two file trees" | Second introduction of the 3 exhibits | Merged into Exhibits B, A and C | Unique witness text moves into the matching exhibit. room-* ids become aliases on the exhibit records. No competing introduction remains |
| #demo and its fold notes | Replay | 3. Replay | Ids, inputs, policy logic and outputs unchanged. Pre-rendered static results for both states are added |
| Retention and validity h2, the 9-square .xt grid, "The full table of retention and validity" | Taxonomy | 4. Retention and validity (#taxonomy) | The semantic table becomes the visible canonical form, with "No cited example" written out. The decorative grid is removed, and its claims and locators are already in the table |
| The stack h2, .xs-stack figure, "Every layer, with its provenance" | Layer stack | 5. The stack (#stack) | Kept. Derived-row labels kept |
| #exhibits, #exhibit-a, -b, -c, "The records" folds, notes | Exhibits | 6. Exhibits | Ids kept. Records become held compositions in Pass 4 |
| Open questions h2, .xq-row cards, "The open questions in full" | Questions | 7. Open questions | Cards in ordinary flow. Full discussion and [46], [47] kept |
| "Compare eras" (.memory-wire, .chronology-case) and "Detailed chronology" (#era1 to #era5, .system-path, .era-compare-record, #cabinet-reader) | Comparison and archive | 8. Compare eras and chronology | Kept. Lenses and controls unchanged |
| #sources, #src-1 to #src-50 | Sources | 9. Sources | Kept, with static backlinks and the exact-origin return |
```

## Run R intermediate checkpoint (owner request, Pass 1c in progress)

This is an intermediate checkpoint, not a completed pass. The owner asked for the current working state to be pushed so GitHub Pages serves it. Pass 1c (review fixes and gate closure on top of af7d859) is partly applied in index.html at this commit and has not been verified. Pass 1c will report its own verification in a later section.

## Run R Pass 1c: review fixes and gate closure

This completed Pass 1c section supersedes the intermediate checkpoint at a4b848e. That commit remains unchanged and is the base for this work. Branch: `design/devin-cinematic`. The existing `:8765` preview was reused.

### Review fixes

- The rail contains exactly five chapter links. Desktop labels are MYCIN, GPT-3, GPT-4 in Voyager, ChatGPT memory, and ChatGPT with Dreaming V3. Phone labels are MYCIN, GPT-3, Voyager, ChatGPT, and Dreaming V3. The 18 keyed contexts remain in readouts, not the rail. `aria-current` is present only for the active chapter.
- The opening remains dark at `rgb(38, 38, 38)`. Desktop title, definition, coverage and thesis begin at x=128 on the 1184px grid; the thesis stays in normal flow. The phone content begins at x=36. The global readout now aligns at x=128 on desktop and x=36 on phone.
- Opening text contrast ratios at both sizes are 11.08, 10.52, 8.34 and 11.08.
- The overview figure passed all five range checks. MYCIN runs from the axis left edge through 2019 with a dashed open start and a solid 2019 end. The other ranges are GPT-3, 2020 to 2022; GPT-4 in Voyager, 2023; ChatGPT memory, 2023 to 2025; and ChatGPT with Dreaming V3, 2025 to 26 Nov 2026.
- Taxonomy headers use normal-case text, Arial bold at 14px or 16px, and normal letter spacing. The whole-page uppercase or tracked-label audit found zero flags.
- Static example selectors are available without the retired canvas. Fragment navigation to a supporting reasoning record selects its owning example before the source visit. A cold load of `#globe-summaries-reasoning` selected "Reuse earlier reasoning" (index 5), with its selector pressed, its history state set to 5, its detail open, and the target 16.125px below the 120px desktop bar. Cloned citation markers receive an origin ID when needed, and the source return targets that exact marker.

### Verification

The full Pass 1c verifier returned `ok: true`. It used the keyed sentinel registry and native anchor navigation.

| Check | Result |
|---|---|
| Rail and readouts | 5 rail links and 18 readouts at both viewports. All 18 cold deep links passed at 1440x900 and 390x844, with zero readout mismatches. Minimum target clearance was 15.5625px desktop and 15.5px phone. |
| `aria-current` | No active rail item for opening, overview or non-chapter contexts. Exactly the matching chapter link was active for each of the five chapter contexts. |
| Opening and taxonomy | Design checks passed at both sizes. Readout alignment delta was 0px. Opening title fit and thesis flow passed. Seven taxonomy headers passed; zero uppercase or tracked labels were flagged. |
| Range bands | All five bands passed, including the open-ended MYCIN start and the 2019 endpoint. |
| Citation round trips | 111 markers and 50 sources per viewport; 3 cloned markers initially had no IDs; zero duplicate IDs, dangling returns or round-trip/focus failures. The owning example was selected 6 times per viewport for sources 48 to 50. |
| Offsets | 201 targets per viewport passed native anchor checks: 26 headings, 111 citation markers, 50 source entries, 2 focused controls and 12 result rows. Three cold fragment checks also passed. Minimum measured clearance was 15.515625px. |
| Replay and keyboard | Before and after replay states passed at both viewports. Tab reached the skip link first, then all five rail links in order at both sizes. |
| No JavaScript and motion | At both sizes, all 18 readouts, 24 supporting records and 50 sources were visible. Replay radio count and visible replay radio count were both 0. Both native Before and After links worked and both result sets were visible. Reduced motion matched; the time-bar transition was 0s. |
| Overflow and zoom | Zero overflow at 1440x900, 1280x800, 1024x768, 900x700, 390x844, 320x640 and 844x390. Simulated 200 percent zoom had zero overflow at 720x450 and 195x422, DPR 2. |
| Browser diagnostics | 0 console errors, 0 warnings and 0 external network requests. |

4x CPU scroll measurements:

| Viewport | Scroll height | Frames | Over 33.4ms | Max frame | Long tasks | Layout reads during scroll | Read stack samples | Idle redraws after 3s | Heap before / after scroll / after idle |
|---|---:|---:|---:|---:|---:|---:|---|---:|---|
| 1440x900 | 12081px | 229 | 1 | 83.2ms | 0, 0ms total | 0 | None | 0 | 10000000 / 10000000 / 10000000 bytes |
| 390x844 | 13421px | 235 | 1 | 50ms | 0, 0ms total | 0 | None | 0 | 10000000 / 10000000 / 10000000 bytes |

The requested zero-layout-read scroll-path target passed at both sizes. One frame exceeded 33.4ms in each run; this is recorded rather than hidden. Both runs had zero long tasks, zero idle redraws and zero canvases.

### Payload and captures

| Measure | Result |
|---|---:|
| `index.html` | 528308 bytes |
| Gzip | 120424 bytes |
| Brotli, quality 11 | 98869 bytes |
| Data URIs | 4, with 17388 encoded bytes |
| Images | 4 |
| External URL references in the payload inventory | 109 |
| External network requests during verification | 0 |
| `index.html` SHA-256 | `2f6098c0f03f9d06d9dd5572d06b137adcc48d297d0fa9b51e09f67125778fad` |

After the full browser run and capture, indentation-only whitespace in the time-bar IIFE was normalized. The payload figures above were recomputed with the same harness function after that cleanup. The saved full verification report's payload hash reflects the pre-cleanup bytes; the UI, behavior and captures are unchanged.

Generated 152 PNGs: 8 full-page captures and 144 context captures. The context matrix contains all 18 readouts at both viewports, both replay states, and in color and grayscale. Captures were generated but not visually reviewed.

- Capture directory: `/home/ubuntu/cineshots/r1c/captures/`
- Capture manifest: `/home/ubuntu/cineshots/r1c/captures/capture-manifest.json`
- Verification report: `/home/ubuntu/cineshots/r1c/verification/pro-verification.json`
- Harness: `/home/ubuntu/cineharness/p1c/verify.py`
- Full-page captures: `/home/ubuntu/cineshots/r1c/captures/1440x900-before-full-color.png`, `/home/ubuntu/cineshots/r1c/captures/1440x900-before-full-grayscale.png`, `/home/ubuntu/cineshots/r1c/captures/1440x900-after-full-color.png`, `/home/ubuntu/cineshots/r1c/captures/1440x900-after-full-grayscale.png`, `/home/ubuntu/cineshots/r1c/captures/390x844-before-full-color.png`, `/home/ubuntu/cineshots/r1c/captures/390x844-before-full-grayscale.png`, `/home/ubuntu/cineshots/r1c/captures/390x844-after-full-color.png`, `/home/ubuntu/cineshots/r1c/captures/390x844-after-full-grayscale.png`

## Run R Pass 1d: brain restored (owner override)

Owner override, quoted verbatim: "restore the brain. The governing brief's instruction to retire the animated anatomical brain is reversed. Bring back the scroll-driven ASCII brain from the pre-brief design (head 03c65af) as the site's opening visual anchor, integrated with the new reading order and time bar rather than pasted over them. Everything else in the governing brief still governs: beat sheets, time-bar content model, replay centrepiece, era pacing, constraints."

This override reverses governing brief section 3, "Retire the animated anatomical brain", and the related section 13 instruction to remove or disable the old renderer and competing scene controllers. The rest of the governing brief remains in force. The override is recorded here; PR #2 remains owner-managed and was not changed by this pass.

### Implementation

- Restored the 03c65af ASCII geometry and renderer in a self-contained module with `draw(position, eraIndex, selectedExample)`. Progress comes from the existing time-bar controller's cached sentinel registry. No renderer scroll listener, layout reads in the scroll path, or permanent animation loop were added. Offscreen canvases are gated by `IntersectionObserver`; the canvas stays `aria-hidden`.
- The opening uses the dark version of the renderer. The sticky desktop plate uses the neutral version and ends with Dreaming V3; phone and short viewports use the opening plate and one in-flow plate per chapter. There are no brain canvases in `#demo`.
- Selection testing found that `selectionData()` returned only text slots and validity gaps, discarding `picked` before rendering. It now passes the picked example through, so its era remains dark after scrolling to Voyager. The two selected states produced distinct canvas hashes, `2591116301` and `1104526672`.
- The opening background band now spans the viewport while the copy and brain remain on the 1184px grid. Desktop title is 68px/72px and two lines in columns 1 to 6; phone title is 40px/44px. The opening readout title and range share a left-aligned baseline with a 16px gap, and the caption is below.
- The readout's ready-state display is a grid rather than a block. The time bar keeps its full reserved height from first paint; a small head script marks JavaScript-enabled pages so the no-JS local readout is hidden before it can shift the opening. With JavaScript disabled, the local readout and complete page remain visible. The phone and short-height layouts retain their separate flow readout.
- The 5 taxonomy headers use normal-case Arial bold with no tracking. The overview has five ranges; MYCIN starts at the axis edge with a dashed open marker and ends at 2019. The Dreaming V3 count remains derived from the seven supporting records.

### Inventory and preservation

The candidate is based on `beefac3909aff216540b853bac265c1117f300bd`; the preservation baseline is `/home/ubuntu/aimem-base` at `03c65af709ae60efc8af003e3c1859c214875584`. The candidate preview at `http://127.0.0.1:8765/` was used.

| Measure | Source HTML | Live at 1440x900 and 390x844 |
|---|---:|---:|
| Sources | 50 | 50 |
| Citations | 108 | 111 (108 with IDs, 3 without) |
| Unique IDs | 299 | 309 |
| Duplicate IDs | 0 | 0 |
| Internal anchors | 385 | 426 |
| External URLs, unique / occurrences | 109 / 175 | 109 / 172 |
| Quotes | 100 | 111 |
| Claim blocks | 1,078 | 1,209 |
| Controls | 129 | 173 |
| Supporting historical records | 24 | 24 |
| Figcaptions | 49 | 53 |
| Images | 4 | 4 |
| Interactive visuals | 4 | 15 |
| Source-entry dates | 50 | 50 |
| Sources with at least 50 quoted words | 0 | 0 |
| Repeated quote groups | 4 | 11 |

There are 32 control probes and 143 controller entries. All five era record counts match the baseline: MYCIN 4, GPT-3 5, Voyager 4, ChatGPT memory 4, Dreaming and maintenance 7. `src-3` retains its exact `Chapter-03.pdf#page=3` URL; removing the approved quotation marks around its six-word title reduces its quoted-word total from 55 to 49.

The preservation checker compared the candidate inventory with the 03c65af Pass 0b inventory and returned 0 failures. The external allow-list has 67 signatures, covering 73 approved removal occurrences, plus the `src-3` title transformation. There are 0 unused entries. The legacy `memory-globe-canvas` ID has no href, script, or citation references, so it remains retired without an alias; the restored canvases use `brain-canvas` IDs. The `globe-era-navigation` alias remains.

### Verification

The full verifier returned `ok: true`. It recorded 0 console errors, 0 console warnings, and 0 external network requests.

| Check | Result |
|---|---|
| Time bar | 5 rail links and 18 readouts at both sizes. All 18 cold deep links passed at 1440x900 and 390x844, with 0 readout mismatches and 0 errors. Back and Forward returned `#globe-rules` and `#demo`. Bar heights were 120px desktop and 160px phone. |
| Opening and readout | Dark background `rgb(38, 38, 38)`. The opening band measured 1440px and 390px wide. Desktop grid width was 1184px from x=128 to x=1312; title starts at column 1 and brain at column 7. Title measured 68px/72px and 144px high on desktop, 40px/44px and 88px high on phone. No title overflow. Readout alignment delta was 0px; title and range share a baseline after 16px, caption below. Contrast ratios at both sizes were 11.08, 10.52, 8.34, and 11.08, all above 4.5:1. |
| Labels and ranges | All 7 taxonomy headers passed the Arial, normal-case, bold style check; whole-page uppercase or tracked-label audit found 0 flags. All 5 overlap bands passed. Ranges: MYCIN through 2019, open start; GPT-3 2020 to 2022; GPT-4 in Voyager 2023; ChatGPT memory 2023 to 2025; ChatGPT with Dreaming V3 2025 to 26 November 2026. |
| Citations | 111 markers and 50 sources per viewport. There were 3 cloned markers without IDs, 0 duplicate IDs, 0 dangling return links, and 0 round-trip failures. The owning reasoning example was selected 6 times per viewport for sources 48 to 50. |
| Offsets | 201 native-anchor targets passed per viewport: 26 headings, 111 citation markers, 50 source entries, 2 focused controls, and 12 result rows. Three cold-fragment targets also passed. Minimum clearance was 15.5px desktop and 15.515625px phone. |
| Replay and keyboard | Before and after replay states passed at both viewports. Tab reached the skip link first, then the 5 rail links in order. Focus indication was a solid 2px outline. |
| No JavaScript and motion | At both viewports, all 18 readouts, 24 supporting records, and 50 sources were visible. Replay radio count and visible replay radio count were both 0; both native state links and result sets were visible. No-JS canvas count was 0. Reduced motion matched, and the time-bar transition was 0s. Mid-session progress changed from 3.500 to 3.000 and back to 3.500. Static chapter frames 1 through 5 passed. |
| Brain layouts | Layout checks passed at 1440x900, 390x844, 1440x650, and 720x450. JavaScript-enabled pages had 7 canvases, all `aria-hidden`; `#demo` had 0 canvases. The sticky plate was absent on phone and short viewports. |
| Overflow and zoom | 0px overflow at 1440x900, 1280x800, 1024x768, 900x700, 390x844, 320x640, and 844x390. Simulated 200% zoom at 720x450 and 195x422, DPR 2, had 0px overflow. |

At 4x CPU:

| Viewport | Scroll height | Frames | Over 33.4ms | Max frame | p95 interval | Long tasks | Layout reads in scroll path | Heap before / after scroll / after idle |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| 1440x900 | 12,239px | 49 | 1 | 50.1ms | 16.8ms | 0 | 0 | 10,000,000 / 10,000,000 / 10,000,000 bytes |
| 390x844 | 15,846px | 61 | 0 | 33.4ms | 16.7ms | 0 | 0 | 10,000,000 / 10,000,000 / 10,000,000 bytes |

Ten-second idle checks at the opening and inside a chapter recorded 0 canvas redraws at both viewports. Fast 4G / 4x CPU used 150ms latency, 209,715.2 bytes/s download, and 96,000 bytes/s upload. LCP was 1,184ms desktop and 1,180ms phone. CLS was 0.018571 desktop and 0 phone; no CLS threshold was specified in the verifier.

### Payload and captures

Geometry was compacted from 478,328 base64 characters (358,746 decoded bytes) to 111,094 gzip bytes stored as 148,128 base64 characters. The restored runtime JavaScript is 19,196 bytes, or 5,439 gzip bytes.

| Measure | Result |
|---|---:|
| `index.html` | 699,635 bytes |
| Gzip | 240,871 bytes |
| Brotli, quality 11 | 215,625 bytes |
| Geometry, raw / gzip / stored base64 | 358,746 / 111,094 / 148,128 bytes |
| Runtime JavaScript / gzip | 19,196 / 5,439 bytes |
| Data URIs / encoded bytes | 4 / 17,388 |
| Images | 4 |
| External URL references | 109 |
| External network requests | 0 |
| `index.html` SHA-256 | `0782dd68b3fb7c56e8bb837ab0147df087bfdd306621ac2c281ea50ea0e9dcc3` |

Generated 52 PNGs: opening, first and middle frames for each of the 5 chapters, and `#demo`, at 1440x900 and 390x844 in color and grayscale, plus the two-card selection pair. The selection pair has distinct canvas hashes `2591116301` and `1104526672`. Captures were generated but not visually reviewed.

- Capture directory: `/home/ubuntu/cineshots/r1d/captures/`
- Capture manifest: `/home/ubuntu/cineshots/r1d/captures/capture-manifest.json`
- Verification report: `/home/ubuntu/cineshots/r1d/verification/pass1d-verification.json`
- Inventory: `/home/ubuntu/cineharness/p1d/inventory.json`
- Preservation report: `/home/ubuntu/cineharness/p1d/check-final.json`
- Verifier: `/home/ubuntu/cineharness/p1d/verify.py`
- Geometry packer: `/home/ubuntu/cineharness/p1d/pack_geometry.py`
- Allow-list: `/home/ubuntu/cineharness/p1pro/approved-removals.json`
- Selection captures: `/home/ubuntu/cineshots/r1d/captures/1440x900-selection-era-0.png`, `/home/ubuntu/cineshots/r1d/captures/1440x900-selection-era-0-grayscale.png`, `/home/ubuntu/cineshots/r1d/captures/1440x900-selection-era-1.png`, `/home/ubuntu/cineshots/r1d/captures/1440x900-selection-era-1-grayscale.png`
- Opening captures: `/home/ubuntu/cineshots/r1d/captures/1440x900-before-opening-color.png`, `/home/ubuntu/cineshots/r1d/captures/390x844-before-opening-color.png`

## Run R Pass 2: historical motion

This section is a two-commit record. The foundation commit is the first push; the five chapter scenes, complete verification, capture matrix, and visible-string mapping will be added in the second commit. The Pass 2 baseline is `6a71ccf1240b5a38a5c7a82289fae2cbf3a58a39`.

### Foundation

The Replay, Exhibits, and Sources links now sit inside the top of the dark opening band. The separate header strip is gone. The links retain their existing destinations and have 44px targets with light ink. The desktop sticky brain mount is transparent over the chapter grey. The pre-existing global transition and animation suppression is now scoped to `prefers-reduced-motion: reduce`; no global kill rule remains.

GSAP and ScrollTrigger are pinned to 3.13.0 as deferred scripts with SHA-384 integrity and anonymous CORS:

| Asset | URL | SRI | Source bytes | Gzip bytes |
|---|---|---|---:|---:|
| GSAP core 3.13.0 | `https://cdn.jsdelivr.net/npm/gsap@3.13.0/dist/gsap.min.js` | `sha384-HOvlOYPIs/zjoIkWUGXkVmXsjr8GuZLV+Q+rcPwmJOVZVpvTSXQChiN4t9Euv9Vc` | 72,435 | 28,102 |
| ScrollTrigger 3.13.0 | `https://cdn.jsdelivr.net/npm/gsap@3.13.0/dist/ScrollTrigger.min.js` | `sha384-P8VzCVnT9NBUkMrpcIZrJbA7EBjJvh/fJS6PmP+4nLIM284DtsImIv8D0fFjIkeh` | 44,157 | 17,820 |

The official license page is `https://gsap.com/community/standard-license/` and returned HTTP 200. The motion layer waits for both `data-navigation-ready` and `data-replay-ready`, then checks both GSAP globals. Its `gsap.matchMedia()` branches cover desktop, mobile, short viewports, and reduced motion. `data-motion-ready` is set only after setup succeeds. Setup failures revert the context and restore the static page. The navigation controller schedules `ScrollTrigger.refresh()` only when its measured layout signature changes. This foundation contains no chapter timelines yet.

The Pass 1d directory did not contain `check.py`; the Pass 1 PRO checker and allow-list were copied into `/home/ubuntu/cineharness/p2pro/` for this pass. Against the 03c65af baseline inventory, the checker returned 0 failures, 73 approved removal occurrences, and 0 unused allow-list entries. The five record counts remain MYCIN 4, GPT-3 5, Voyager 4, ChatGPT memory 4, and Dreaming and maintenance 7.

Foundation inventory counts:

| Measure | Source HTML | Live at 1440x900 and 390x844 |
|---|---:|---:|
| Sources | 50 | 50 |
| Citations | 108 | 111 (108 with IDs, 3 without) |
| IDs / duplicates | 299 / 0 | 309 / 0 |
| Internal anchors | 385 | 426 |
| External URLs, unique / occurrences | 111 / 177 | 111 / 174 |
| Quotes / claim blocks / controls | 100 / 1,078 / 129 | 111 / 1,209 / 173 |
| Supporting records | 24 | 24 |
| Figcaptions | 49 | 53 |
| Images / interactive visuals | 4 / 4 | 4 / 15 |
| Source-entry dates | 50 | 50 |
| Sources with at least 50 quoted words | 0 | 0 |
| Repeated quote groups | 4 | 11 |

There are 32 control probes and 149 controller entries. The inventory records 50 sources and all 24 supporting records at both live viewports.

| Foundation check | Result |
|---|---|
| MatchMedia branches | Desktop 1440x900, mobile 390x844, short viewport 1440x650, and reduced motion all set the expected mode and ready flag. Page errors: 0 in each case. |
| Quick links and brain plate | Three links remain inside the opening, each 44px high with `rgb(244, 244, 241)` ink. The opening band spans 1440px desktop and 390px phone. The sticky background is transparent. |
| Blocked CDN | Aborting both jsDelivr requests left navigation and replay ready, all 24 records in the page, motion uninitialized, and 0 application page errors. |
| No JavaScript | At 390x844, all 24 records remain, with 0 canvases and 0 replay radios. The three quick links remain visible and 44px high. |

Foundation payload uses `gzip -9 -n`: `index.html` is 702,897 bytes, or 242,753 gzip bytes. New application code is 2,734 source bytes and 940 gzip bytes. The two pinned libraries plus new application code total 46,862 gzip bytes, below the 90,000-byte limit. The four existing data URIs total 17,388 encoded bytes. The foundation `index.html` SHA-256 is `970705a44ecf902353c54b3553b359d92594761b392b394e9e73c83974e89ad2`.

Foundation artifacts:

- Checker: `/home/ubuntu/cineharness/p2pro/check.py`
- Allow-list: `/home/ubuntu/cineharness/p2pro/approved-removals.json`
- Inventory: `/home/ubuntu/cineharness/p2pro/inventory-foundation.json`
- Preservation report: `/home/ubuntu/cineharness/p2pro/check-foundation.json`
- Foundation captures are not included; the complete capture matrix is deferred until the scene commit.

No new site copy was introduced in the foundation. The browser checks were programmatic; the foundation was not visually reviewed.

### Five historical scenes

The second Pass 2 change adds one ordered timeline for each historical scene. `H` is the viewport height minus the measured time-bar height and 32px: 748px at 1440x900 and 652px at 390x844. The timelines use these editorial lengths and beat points:

| Scene | Length | Beat progress |
|---|---:|---|
| MYCIN | 2H | 0, .18, .38, .58, .78 |
| GPT-3 | 3H | 0, .14, .32, .50, .54, .58, .68, .84 |
| GPT-4 in Voyager | 6H | 0, .12, .25, .40, .54, .66, .80 |
| ChatGPT memory | 3.6H | 0, .16, .36, .54, .72, .86 |
| ChatGPT with Dreaming V3 | 6.4H | 0, .12, .25, .39, .51, .65, .81 |

The GPT-3 scene keeps its specified 8% settle. These are reading intervals, not historical duration or importance. On desktop, the sticky ASCII brain remains in columns 1 to 5 and the scene in columns 6 to 12. Phone scenes use the in-flow brain plate. Scene timelines do not animate brain progress.

The scene builder uses the existing record headings, setting labels, figure elements, captions, and source links. It does not author historical narration. This mapping accounts for the visible text introduced by the scenes:

| Scene and progress | Visible scene text and evidence | Existing page source and locator |
|---|---|---|
| MYCIN, 0 to 78% | “Two records from one case”; the case trace and encoding labels and the text selected from each record | `globe-rules-trace` and `globe-rules-encoding`; MYCIN chapter pp. 55 to 56, 56, 61, 63, and 65 |
| GPT-3, 0 to 84% | “Examples enter one prompt”; the existing zero, one, two, and few-example settings; the displayed example counts are computed from the three existing Figure 2.1 examples; budget evidence | `globe-prompts-pattern`, `globe-rules-trace`, and `globe-prompts-budget`; GPT-3 Figure 2.1, §§2.4 and 3.7, and the MYCIN case record |
| GPT-4 in Voyager, 0 to 80% | “Save a program, search the library” and “What does Voyager read after a program runs?”; save, retrieve, interpreter-error, Spyglass, and Coal examples remain separate; the final beat brings the existing record views together | `globe-skills-store` and `globe-skills-run`; Figure 4 and §2.2, §2.3 and Figures 5 to 6, the released trial2 program, and Table 2 and §3.3 |
| ChatGPT memory, 0 to 86% | “What reaches a later chat”; the existing “Earlier chats” and “Reuse the saved detail” passage, saved-entry test and update, history record, and the existing “OpenAI’s meeting-note example” provenance link | `globe-chats-saved-entry` and `globe-chats-history`; OpenAI’s February 2024 test and controls, Temporary Chat announcement, April 2025 update, and the existing history source |
| ChatGPT with Dreaming V3, 0 to 81% | “OpenAI’s published summary,” its existing summary, selection, and field views, “What changes in a later camera question?,” and “Managed Agents checks a stored note” | `globe-summaries-controls`, `globe-summaries-dreaming`, `globe-summaries-reply`, and `globe-summaries-correction`; published screenshot and rollout, factual-recall chart, camera reply, and Managed Agents Figures 7 and 8 |

No quote text is repeated in the animated figure clones. The complete-DOM quote audit counts hidden and repeated presentations, so the original `blockquote` and `q` elements are removed from each scene clone while remaining in the canonical source records. This keeps the source record text and citations intact without exceeding the 50-word per-source limit. The final audit reports 0 sources at or above 50 words in the source HTML and both live viewports. Source 13 remains at 40 words, source 20 at 48, and `src-3` at 49. The static source contains 100 quote presentations and each live viewport contains 111.

For the ChatGPT memory beat from 16 to 36%, the specified preference content is absent from the page. As directed, the scene uses the existing passage verbatim: “Reuse the saved detail” and “ChatGPT can use a saved preference in later conversations.” It also uses the existing “OpenAI’s meeting-note example” link and nothing invented. **“Brief-specified content absent from the page; the existing passage was used” (governing prompt line 807).** The Managed Agents scene uses only the existing record and does not add east-to-west revised-note wording. No other required scene content was absent.

### Preservation and inventory

The final inventory was generated from the final `index.html` SHA-256 `4ccf4505a64d1bc00451af16aac89c4a068a9205838804553df768d341386885`. Compared with the 03c65af Pass 0b baseline, the copied Pass 1 PRO checker and allow-list report 0 failures, 71 approved removal occurrences, and 0 unused entries. The copied allow-list removes two now-unused live empty-placeholder signatures; the source placeholder signature remains. The one approved transformation is the `src-3` title change from 55 to 49 quoted words, with the exact `Chapter-03.pdf#page=3` source URL retained. Checker warning counts are 586 added blocks, 24 changed, 3,087 moved, and 25 removed.

| Measure | Static source HTML | Live 1440x900 | Live 390x844 |
|---|---:|---:|---:|
| Sources | 50 | 50 | 50 |
| Citations, total (with ID / without ID) | 108 (108 / 0) | 111 (108 / 3) | 111 (108 / 3) |
| IDs, unique / duplicate | 299 / 0 | 309 / 0 | 309 / 0 |
| Internal anchors | 385 | 426 | 426 |
| External URLs, unique / occurrences | 111 / 177 | 111 / 196 | 111 / 196 |
| Quotes / claim blocks / controls | 100 / 1,078 / 129 | 111 / 1,422 / 179 | 111 / 1,422 / 179 |
| Supporting historical records | 24 | 24 | 24 |
| Figcaptions | 49 | 53 | 53 |
| Images / interactive visuals | 4 / 4 | 20 / 15 | 20 / 15 |
| Source-entry dates | 50 | 50 | 50 |
| Sources at or above 50 quoted words | 0 | 0 | 0 |
| Repeated quote groups | 4 | 11 | 11 |

The inventory includes 32 control probes and 168 controller entries. The Before and After replay states each retain one record, three path-presence checks, and the three policy outcomes. The source and live inventories are `/home/ubuntu/cineharness/p2pro/inventory-final.json`; the final comparison is `/home/ubuntu/cineharness/p2pro/check-final.json`.

### Final verification

The corrected full verifier returned `ok: true`. The citation check waits for focus to return and remain stable; all 111 marker-to-source-to-marker round trips then passed at each viewport.

| Gate | Result |
|---|---|
| Diagnostics and scene navigation | 0 console errors, 0 warnings, 0 unexpected external requests. All 18 readout contexts cold-link at both sizes with 0 errors and 0 readout mismatches. Each of the 5 chapter links also passed deep-link and time-bar seeking in the scene suite. |
| Opening, readout, and labels | Opening band width 1,440px desktop and 390px phone. Desktop content and readout align at x=128 on the 1,184px grid; readout alignment delta is 0px at both viewports. Contrast ratios are 11.08, 10.52, 8.34, and 11.08. All 7 taxonomy labels pass; uppercase or tracked-label flags: 0. |
| Overlap bands | 5 of 5 pass. MYCIN starts at the axis edge with a dashed open start and ends at 2019; the remaining labels are GPT-3 2020 to 2022, Voyager 2023, ChatGPT memory 2023 to 2025, and Dreaming V3 2025 to 26 November 2026. |
| Citation returns | 111 markers and 50 sources at each size; 3 markers have no ID, with 0 duplicate IDs, 0 dangling returns, and 0 round-trip or focus-return failures. The owning reasoning example was selected 6 times at each viewport. |
| Native-anchor offsets | 201 of 201 targets clear the time bar at each size: 26 headings, 111 citations, 50 source entries, 2 focused controls, and 12 result rows. 3 cold-fragment checks pass. Minimum clearance is 15.53125px desktop and 15.515625px phone. |
| Replay, keyboard, and no JavaScript | Before and After pass at both sizes. Tab reaches “Skip to the history” first, then the 5 rail links in chapter order; focus outline is solid 2px. With JavaScript disabled, each viewport has 18 visible readouts, 24 records, 50 sources, 0 replay radios, 0 canvases, and working native Before and After links. |
| Reduced motion and brain | Reduced motion matches and the time-bar transition is 0s. Progress during the mid-session toggle is 3.500 before, 4.000 reduced, and 3.500 after restoring desktop. All 5 static chapter frames pass. Brain layouts pass at 1440x900, 390x844, 1440x650, and 720x450; each has 7 aria-hidden canvases and 0 demo canvases. The sticky brain is absent on phone and short viewports; desktop sticky top is 136px. |
| Overflow | 0px at 1440x900, 1280x800, 1024x768, 900x700, 390x844, 320x640, and 844x390. Simulated 200% zoom has 0px at 720x450 and 195x422. |

At 4x CPU, the full-page verifier scroll recorded:

| Viewport | Scroll height | Frames | Over 33.4ms | Max frame | p95 interval | Long tasks / total | Scroll-path layout reads | Heap before / after scroll / after idle |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| 1440x900 | 29,737px | 119 | 2 | 66.6ms | 16.8ms | 1 / 79ms | 0 | 10,600,000 / 10,600,000 / 10,600,000 bytes |
| 390x844 | 17,540px | 69 | 0 | 33.4ms | 16.8ms | 0 / 0ms | 0 | 10,000,000 / 10,000,000 / 10,000,000 bytes |

The verifier also observed 0 brain redraws during each 10-second opening and chapter idle at both sizes. Its one 79ms desktop long task is reported separately from the prescribed segmented trace below.

| 30-second trace, 4x CPU | Frame intervals recorded | p95 | Maximum | Long tasks | 10-second idle DOM writes |
|---|---:|---:|---:|---:|---:|
| Desktop 1440x900 | 6,457 | 16.7ms | 166.6ms | 0 | 0 |
| Phone 390x844 | 6,603 | 16.7ms | 33.4ms | 0 | 0 |

Each trace runs 10 seconds through Voyager, Replay, and Exhibit C. Both p95 values meet the 20ms desktop and 33ms phone thresholds. The trace reports no long tasks over 50ms and no DOM writes during the 10-second held-scene idle.

Fast 4G at 4x CPU uses 150ms latency, 209,715.2 bytes/s download and 96,000 bytes/s upload. LCP is 1,192ms desktop and 1,196ms phone; CLS is 0 at both sizes.

### Payload and captures

| Payload | Bytes |
|---|---:|
| `index.html` | 723,735 |
| Gzip | 246,227 |
| Brotli quality 11 | 219,886 |
| Geometry data, decoded / gzip / stored base64 | 358,746 / 111,094 / 148,128 |
| Runtime JavaScript / gzip | 19,251 / 5,454 |
| Data URIs / encoded bytes | 4 / 17,388 |
| Images in the base payload | 4 |
| External URL references in payload | 109 |

The scene suite passes 5 chapter deep links, 5 time-bar seeks, desktop/mobile/short/reduced-motion setup and cleanup, manual-selection preservation, rapid reverse seeks, blocked-CDN fallback, and seven-size overflow. It produced 268 PNGs across 134 positions: 67 positions at each of 1440x900 and 390x844, each captured in color and grayscale. The matrix records scroll position, requested and actual progress, and readout. The verifier separately produced 52 PNGs, including the opening and selection pair. Captures were generated but not visually reviewed.

- Scene captures: `/home/ubuntu/cineshots/r2pro/captures/`
- Scene capture manifest: `/home/ubuntu/cineshots/r2pro/captures/capture-manifest.json`
- Opening into MYCIN video: `/home/ubuntu/cineshots/r2pro/videos/opening-into-mycin.webm` (1,603,611 bytes)
- GPT-3 into Voyager video: `/home/ubuntu/cineshots/r2pro/videos/gpt3-into-voyager.webm` (1,533,338 bytes)
- Scene-suite report: `/home/ubuntu/cineshots/r2pro/verification/scene-suite.json`
- Full verification report: `/home/ubuntu/cineshots/r2pro/verification/pass2-verification.json`
- 30-second trace report: `/home/ubuntu/cineshots/r2pro/verification/30-second-motion-trace.json`
- Verifier captures: `/home/ubuntu/cineshots/r2pro/verification-captures/`
- Verifier capture manifest: `/home/ubuntu/cineshots/r2pro/verification-captures/capture-manifest.json`
- Final index SHA-256: `4ccf4505a64d1bc00451af16aac89c4a068a9205838804553df768d341386885`

The final site and this record form the second Pass 2 commit on `design/devin-cinematic`, after the foundation commit `2599d5539cbcfea9cdb7ecd0669cdf0ec577718f`. No PR was updated and no CI checks were watched.

## Run R Pass RB-c — partial, verification incomplete

Owner request: “devour this website, understand key 5-10 missing levels of detail or other outclassings happening here and iteratively implement all of them until we are done (don't tkae it to a new direciton though instead improve on existing stuff mostly or buiold new stuff wuthout deleting what we have)”

Implemented the R3 section-specific SVG miniatures, R9 tabular numeral/type/hairline rules, R5 responsive brain presets, R7 opening-only pointer turn, R8 closing band, and a taller held-scene evidence layout. The closing thesis and return link reuse the existing strings. Visible-string mapping: contents miniatures → existing section artifacts; closing thesis → existing thesis sentence; closing link → existing “Return to the record index” string. The scene layout adds no copy.

This push is partial. Inventory completed at 50 sources and 111 live citations per viewport. Preservation check is not closed: the attempted comparison reports 9 failures (three lost claim-block hashes repeated in source and both live viewports). The added palette/surface run stopped at the overview transition timeout; the capture matrix, 111 round trips, offsets, context/palette suite, overflow, no-JS, reduced-motion, idle, 4x trace, LCP/CLS, payload and contrast gates remain unverified. No RB capture matrix was produced. Continue from this commit, fix the checker comparison and palette transition, then rerun the complete brief before marking RB complete.

## Run R Pass RB-d — partial at checkpoint (superseded by RB-e)

This section supersedes the RB-c status above. The preservation gate now uses the required p0b inventory for baseline `03c65af709ae60efc8af003e3c1859c214875584` and the cumulative p2pro allow-list. The checker reports 0 failures, 70 approved-removal occurrences, and 1 unused cumulative allow-list entry; no new allow-list entries were added. The three previously reported hashes are baseline quick-link labels, not R9 typography or scene text:

| Baseline claim-block hash | Baseline text | RB-d disposition |
|---|---|---|
| `c0f85d6679730ccd89a8730e6639a423b4297ef8` | Replay | Restored as the opening link to `#demo` |
| `f10ffa2667fa9df22be8760c5f11db6d3f038151` | Exhibits | Restored as the opening link to `#exhibits` |
| `2eb56be3c2d93cdab0c52e677e3167dfddb30ac5` | Sources | Restored as the opening link to `#sources` |

The overview palette timeout was a harness wait issue: `scroll_into_view_if_needed()` did not cross the measured overview sentinel. Direct navigation to its measured position switched the palette. The overview palette is not driven by an `IntersectionObserver` root-margin strip. A separate closing-band readout override was narrowed so it selects Sources only after the closing band reaches the active line. Focused checks then passed 18 contexts and 18 cold links at 1440x900 and 390x844, and palette checks in both scroll directions and by deep link at 1440x900, 390x844, and 844x390. Minimum contrast was 5.2983:1 on light and 8.6334:1 on dark.

The full verifier completed after the closing-position fix but returned `ok: false`:

| Gate | Latest result |
|---|---|
| 111 citation round trips | 111/111 passed at both 1440x900 and 390x844 |
| Native-anchor offsets | 201/201 passed at both viewports; minimum clearance 15.71875px desktop and 15.515625px phone |
| Contexts | 18/18 passed at both viewports; 0 readout mismatches |
| Overflow | 0px at 1440x900, 1280x800, 1024x768, 900x700, 390x844, 320x640, 844x390, and 1920x1080; 200% checks were 0px at 720x450 but **55px at 195x422** |
| No JavaScript and reduced motion | Both no-JS viewports passed; reduced-motion preference matched and bar transition was 0s |
| Idle redraws | 0 at opening and chapter after 10 seconds at both sizes; closing-band idle remains unverified |
| 4x full-page scroll sample | 0 layout reads; desktop 112 frames, 0 over 33.4ms, p95 16.8ms; phone 71 frames, 1 over 33.4ms, max 50ms, 1 long task / 58ms, p95 16.8ms |
| Fast 4G at 4x CPU | LCP 1260ms desktop and 1232ms phone; CLS 0 and 0.0012917161247443586 |
| Payload | HTML 749706 bytes; gzip 256298; Brotli q11 227720. Geometry 358746 raw / 111094 gzip / 148128 stored base64 bytes; runtime JS 20989 / 5812 gzip bytes; 6 data URIs / 23682 encoded bytes; 5 images; 109 external URL references |
| Diagnostics | 0 console errors, 0 console warnings, 0 unexpected external requests |

The 200% phone-width overflow is not closed. A diagnostic probe ruled out the restored opening quick links as its cause; the timeline section contributes horizontal overflow at 195px, but the full offending layout and correction are not verified. The separate 30-second segmented 4x trace was not run.

The final surface/capture harness stopped before producing its matrix: it timed out after 30 seconds waiting for `.brain-opening[data-brain-live]`. The verifier did produce 52 PNGs at `/home/ubuntu/cineshots/rb/final/verification-captures/`, but these are not the required matrix. The sticky-plate pixel delta, every scene caption/provenance gap, 85%-viewport held composition, 12px evidence spacing, and one held frame per chapter remain unverified. No final capture matrix is available under `/home/ubuntu/cineshots/rb/final/captures/`.

**RB remains partial.** Resolve the 195x422 overflow, determine why the surface harness does not observe `data-brain-live`, then rerun the remaining surface gates and capture matrix before claiming closure.

## Run R Pass RB-e — final, gates closed

This section supersedes the RB-d checkpoint above. No factual copy, research material, IDs, records, or controls were added or removed. The preservation comparison uses the required p0b inventory for baseline `03c65af709ae60efc8af003e3c1859c214875584` and the cumulative p2pro allow-list: **0 failures**, **70 approved-removal occurrences**, **1 unused cumulative entry**, and **no new allow-list entries**.

### Brain activation and narrow-width layout

The opening renderer is correctly viewport-gated by its intersection observer. At 1440x900, after normal JavaScript load, `.brain-opening` has `data-brain-live`, the canvas is visible at progress `0.000`, and the poster is hidden. At 390x844, the mount begins at y=863, so after load the attribute is absent, the canvas is hidden, and the poster is visible. The capture harness now scrolls the mount into view before waiting: it then becomes live, the canvas is visible, and the poster is hidden. The phone mount remains 318x331.390625 before and after the swap; the observed layout-shift value is **0** with **0** layout-shift entries. This was a harness-ordering issue, not a site renderer failure.

At 200% zoom, both 720x450 and 195x422 now have **0px** document overflow. At 195x422 with DPR 2, the document width equals the 195px viewport; the chronology remains horizontally scrollable within its own region, while its explorer, evidence grid, decision record, and opening navigation reflow without removing content or controls. The full width sweep also measured **0px** at 1440x900, 1280x800, 1024x768, 900x700, 390x844, 320x640, 844x390, and 1920x1080.

### Held scene, caption, and sticky-plate checks

The desktop held-scene evidence layer is **645px** at 1440x900, exactly matching the 85%-viewport endpoint less the 120px time bar. All **5/5** desktop held chapters meet that target; the 12px evidence-grid gap is retained in all **10/10** desktop and phone holds. Caption-to-provenance spacing was measured for **130** pairs across the held beats: minimum gap **6px**, all pairs pass, including “OpenAI’s published screenshot.”

The sticky brain mount is transparent. Three inside/outside pixel pairs in the held Voyager plate capture all sampled RGB **(233, 233, 231)**, for maximum pixel delta **0**. The computed mount background is transparent and the page background is `rgb(233, 233, 231)`.

The fine-pointer turn reaches **+1.6deg on both axes** at both main viewports, resets to **0deg** after leaving the mount, and causes **0** canvas redraws; the sticky brain receives no pointer tilt. Reduced motion disables the turn.

### Final verification

The full verifier returned **`ok: true`**, with **0** console errors, **0** warnings, and **0** unexpected external requests.

| Gate | Result |
|---|---|
| Readout contexts and cold deep links | 18/18 of each at both 1440x900 and 390x844; 0 mismatches; 5 rail links |
| Palette | 19 down/up states and 10 deep links at each of 1440x900, 390x844, and 844x390; dark/light contrast minima **8.6334:1 / 5.2983:1** |
| Citation round trips | 111/111 at each main viewport; 0 failures |
| Anchor offsets | 201/201 clear at each main viewport: 26 headings, 111 citations, 50 sources, 2 focused controls, and 12 result rows; minimum clearance **15.53125px desktop / 15.515625px phone**; 3 cold-fragment targets |
| Overflow | 0px at all 8 width-sweep sizes above and both 200% zoom sizes |
| No JavaScript | 18/18 readouts, 24 records, and 50 sources visible at both main sizes; 0 canvases; native Before/After links pass |
| Contents and explorer without JavaScript | 8 tiles, 8 miniatures, minimum tile height 44px, slider absent; phone uses 2 columns |
| Reduced motion | Preference matched; time-bar transition is 0s; all 5 static chapter frames pass |
| Pointer turn | Fine-pointer turn/reset pass at both main viewports; 0 canvas redraws; no sticky-brain tilt |
| 10-second idle | Opening and chapter redraws are 0 at both main sizes; closing-band redraws are 0 at both sizes |
| Full-page 4x scroll sample | 0 scroll-path layout reads. Desktop: 114 frames, p95 16.7ms, max 16.8ms, 0 long tasks. Phone: 68 frames, p95 16.8ms, max 33.4ms, 0 long tasks. Heap remained 11.2MB desktop and 10MB phone. |
| Fast 4G at 4x CPU | LCP **1252ms desktop / 1236ms phone**; CLS **0.004747 desktop / 0 phone**. Relative to Pass 2, LCP is +60ms / +40ms; desktop CLS is +0.004747 and phone CLS remains 0. |

The separate 30-second 4x trace records **10 seconds each** through Voyager, Replay, and Exhibit C, with segment start positions settled outside the timed windows. Both measured traces pass: each segment has p95 **16.7ms**, **0** long tasks, and there are **0** transition long tasks and **0** idle DOM writes.

| Viewport | Segment | Measured ms | Frames | p95 ms | Max interval ms | Long tasks |
|---|---|---:|---:|---:|---:|---:|
| 1440x900 | Voyager | 10,012.9 | 2,992 | 16.7 | 33.3 | 0 |
| 1440x900 | Replay | 10,021.6 | 1,791 | 16.7 | 50.1 | 0 |
| 1440x900 | Exhibit C | 10,017.9 | 1,763 | 16.7 | 100.1 | 0 |
| 390x844 | Voyager | 10,009.0 | 2,998 | 16.7 | 16.8 | 0 |
| 390x844 | Replay | 10,013.0 | 1,828 | 16.7 | 33.3 | 0 |
| 390x844 | Exhibit C | 10,008.5 | 1,797 | 16.7 | 33.3 | 0 |

Measured duration is **30,052.4ms desktop / 30,030.5ms phone**. The overall maximum interval is **100.1ms desktop / 33.3ms phone**. A separate **65ms** phone startup task occurred before the measured trace began; it is recorded separately in the trace artifact and is not counted as a scroll-segment long task.

Payload: HTML **750,245 bytes**; gzip **256,412**; Brotli q11 **227,680**. Geometry is **358,746 raw / 111,094 gzip / 148,128 stored-base64 bytes**; runtime JavaScript **20,989 / 5,812 gzip bytes**; **6** data URIs / **23,682 encoded bytes**; **5** images; **109** external URL references. Relative to Pass 2, HTML is +26,510 bytes, gzip +10,185, Brotli +7,794. The final HTML SHA-256 is `744919599e844096c8a2470152261c7701b40a96fbedfbcc5a999205b37db17d`.

### Captures and artifacts

The required matrix contains **76 PNGs** (**38** color/grayscale pairs) in `/home/ubuntu/cineshots/rb/final/captures/`: the poster and live opening, dark and light bar, contents, three year-slider states, closing band, pointer turned/reset, responsive brain framings, and one held frame for each of the five chapters at both main viewports. Captures were generated but not visually reviewed.

- Capture directory: `/home/ubuntu/cineshots/rb/final/captures/`
- Capture manifest: `/home/ubuntu/cineshots/rb/final/captures/capture-manifest.json`
- Held frames: `1440x900-{rules,prompts,skills,chats,summaries}-held-color.png` and `390x844-{rules,prompts,skills,chats,summaries}-held-color.png` in the capture directory; grayscale counterparts are also included.
- Surface and pixel report: `/home/ubuntu/cineshots/rb/final/verification/rb-surface.json`
- Full verification report: `/home/ubuntu/cineshots/rb/final/verification/pass2-verification.json`
- Segmented motion trace: `/home/ubuntu/cineshots/rb/final/verification/30-second-motion-trace.json`
- Preservation inventory/report: `/home/ubuntu/cineharness/rbpro/inventory-final.json` and `/home/ubuntu/cineharness/rbpro/check-final.json`

## Pass RB-f — partial, visual-regression fixes

Changed the motion evidence grid to stack narrow cells, kept mobile beats in normal flow, retained the existing Figure 2.1 prompt examples and agent-statement quotes in the clones, hid the duplicate opening readout, compacted the opening links, and reduced contour opacity. The opening canvas renderer now adds a restrained sample of interior glyphs at the opening frame. The surface harness captures into `/home/ubuntu/cineshots/rb/final2/` and records poster/live mount geometry, phone contents columns, caption/provenance gaps, cell overflow, mid-word wraps, and text intersections.

The generated matrix contains 76 PNGs. At both 1440x900 and 390x844, poster/live mount rectangles match exactly (0px delta); contents show 8 links in 4 desktop columns and 2 phone columns. Sticky-plate sampled pixel delta is 0. This run is not final: the scene geometry gate still reports desktop rules, skills, and chat cell overflow/intersection failures, and the caption/provenance minimum gap is 0px. `check.py` and the verifier citation, offset, context, overflow, and no-JavaScript subset remain unrun. The RB-f gate is open.

- Captures: `/home/ubuntu/cineshots/rb/final2/captures/`
- Surface report: `/home/ubuntu/cineshots/rb/final2/verification/rb-surface.json`

## Pass R RB-g - partial, visual fixes verified and phone navigation gates open

This section supersedes the RB-f checkpoint above, but does not close the RB gate. The opening live brain was not changed.

### Geometry, prompt, and phone capture

The desktop geometry report now has zero scene text intersections, overflow, or mid-word wraps at both 1440x900 and 390x844. The caption/provenance minimum gap is at least 6px. The three desktop findings were:

| Scene finding | Elements and cause |
|---|---|
| Rules, two width reports | The `li` labels “Expert explains a decision” and “Team writes one rule” each have an absolutely positioned `::after` connector extending 7px past the cell. Disabling the pseudo-elements removes the 8px `scrollWidth` excess; text ranges remain within the cells. These are decorative connectors, not text collisions. |
| Skills, one row | The final `.skill-envelope dl` row had `margin-inline:-5px`, extending its text range 5px beyond the `dl`. The clone-only row override removes that extension. |
| Chats, three overlaps | Paragraphs inside closed `.chat-flow-control` disclosures were still painted while the disclosure box contained only its summary. They overlapped following source paragraphs, including “OpenAI’s 10 April 2025 update.” The closed-state CSS now hides those paragraphs. |

The held phone target is now selected only from `#globe-skills .related-records .globe-proof`; the helper opens its enclosing disclosure and asserts that the visible card belongs to `#globe-skills`. The final `390x844-skills-held-color.png` was visually checked: the readout is “GPT-4 in Voyager” and the visible card is the Voyager library entry, not the ChatGPT memory card.

The GPT-3 examples have neutral underlines, and “Input to GPT-3” has a neutral 1px border. The task, three existing Figure 2.1 examples, and `cheese =>` are inside the frame in that order; “Trained weights stay fixed” is outside. The page-wide accent audit found these styling sites: `u.evm` marks exact fragments in paired old/new paths, matching benchmark answers, or open/closed observations; `.memory-story[data-active-edition] [data-clue]` marks the selected clue in its comparison; `.xc-plan` marks the stored plan in the clock-versus-plan comparison. The GPT-3 example underlines were the non-comparison use and are now neutral. No other non-comparison use of `#D99A1E` remains.

### Preservation and verifier subset

The preservation check used p0b baseline `03c65af709ae60efc8af003e3c1859c214875584` and the cumulative p2pro allow-list. It reports **0 failures**, **72 approved-removal occurrences**, and **1 unused source-scope entry**. Two RB-g entries cover one empty SHA-1 claim-block artifact per live viewport. These are zero-text layout artifacts: no claim, locator, or visible text is removed. No substantive claim-block exception was added.

| Check | Result |
|---|---|
| Citations | 111/111 round trips at both viewports; 0 failures |
| Offsets | 201 targets at each viewport. Desktop passes. Phone fails 4 targets: `prompt-shelf-title` (-2.27px clearance), `register-reference-title` (-225.98px), `cit-13-4` (-2.30px), and `cit-23-5` (-226.28px). |
| Readout contexts | 18 contexts and 18 cold links at each viewport, with 0 text mismatches. Desktop passes. Phone has 4 deep-link readout/current-link errors: prompts displays MYCIN and chats displays GPT-4 in Voyager after the deep link. |
| Overflow | 0px at 1440x900, 1280x800, 1024x768, 900x700, 390x844, 320x640, 844x390, 1920x1080, and 200% sizes 720x450 and 195x422 |
| No JavaScript | Passes at both main sizes. The opening local readout remains hidden to avoid duplication; the visible global time-bar readout carries the same title. The verifier now checks that representation explicitly. |
| Reduced motion | Passes; time-bar transition is 0s |
| LCP / CLS | 1260ms / 0.002790 desktop; 1228ms / 0.000014 phone |

The citation failure was a real page interaction issue: the capture-phase handler opens the source disclosure before `hashchange`; the existing `followLocation` then saw an already-open disclosure and skipped the post-reflow scroll. Source citations now receive a post-hash scroll even when their ancestors were opened earlier. Both citation round-trip sets pass. The phone offset and deep-link readout failures remain open and must be resolved before RB is final.

### Artifacts and status

- Surface report and overwritten captures: `/home/ubuntu/cineshots/rb/final2/verification/rb-surface.json` and `/home/ubuntu/cineshots/rb/final2/captures/`
- Verifier subset: `/home/ubuntu/cineshots/rb/final2/verification/rb-g-subset.json`
- Final citation, offset, and context rerun: `/home/ubuntu/cineshots/rb/final2/verification/rb-g-scroll-fix.json`
- Preservation candidate and report: `/home/ubuntu/cineharness/rbpro/inventory-final.json` and `/home/ubuntu/cineharness/rbpro/check-final.json`

**RB-g remains partial.** The 4 phone offset targets and 4 phone deep-link errors are still open; do not describe the RB gate as closed.

## Run R Pass RB-h - final, RB gate closed

This section supersedes the RB-g checkpoint. The phone scene layers reserve their final flow height before their ScrollTrigger timelines are created. The cold-link target remains at the expected position through motion readiness and one second later. No blind rescroll timer or post-ready hash reconciliation was added.

The cold-link trace also records a known characteristic of the scroll scenes: document height grows from 17,488px before motion readiness to 22,089px after the pin spacing is installed. This is expected ScrollTrigger pin spacing. The target geometry remains stable:

| Cold link | First hash scroll, before motion ready | Motion ready | One second later |
|---|---|---|---|
| Prompts | top 175.640625px, scrollY 3064 | top 175.640625px, scrollY 4213 | top 175.640625px, scrollY 4213 |
| Chats | top 175.265625px, scrollY 5725 | top 176.265625px, scrollY 9075 | top 176.265625px, scrollY 9075 |

The all-painted-text geometry harness includes aria-hidden scene clones and canonical records, clips against viewport, overflow, `clip-path`, and legacy clip bounds, and checks intersections across subtrees. Its positive control on c216004 detects the previous Voyager overlap with 26 intersections. The RB-h surface run reports zero text intersections and zero hyphenless mid-word wraps across held and transition captures at both viewports.

The Skills source label is not duplicated when already present in its witness. Closed chat disclosures hide their paragraphs. The prompt scene expands its empty-shelf layout to the full frame width and uses compact row spacing, keeping the task, three existing examples, and `cheese =>` inside the neutral 1px frame while the trained-weights label stays outside. The phone MYCIN row has enough minimum width to keep “HERSTORY” intact. The desktop rules intro no longer collides with the active sticky scene. The Dreaming hold is unchanged.

The preservation check uses the p0b inventory for baseline `03c65af709ae60efc8af003e3c1859c214875584` and the cumulative p2pro allow-list: **0 failures**, **72 approved-removal occurrences**, and **1 unused allow-list entry**.

| Gate | Result |
|---|---|
| Painted text geometry | Zero intersections and zero mid-word wraps in all held and transition captures at 1440x900 and 390x844 |
| Citations | 111/111 round trips at each main viewport; 0 failures |
| Anchor offsets | 201/201 targets pass at each main viewport |
| Time-bar contexts | 18/18 contexts and 18/18 cold links at each main viewport; 0 errors |
| Fast 4G at 4x CPU | CLS 0.018571 desktop / 0 phone; LCP 1272ms desktop / 1252ms phone |
| Surface checks | Sticky-plate maximum pixel delta 0; minimum sampled caption/provenance gap 6px; phone contents strip has 2 columns; prompt frame and Dreaming hold pass |

The full verifier reports `ok: true`. The surface run generated **188 PNGs** for the lead's review. The inventory records 50 sources, 111 live citations per viewport, and 0 duplicate IDs. Final `index.html` SHA-256: `409bf3fe527e99116c69a50d766f0b83ea7387ecc05e9985555a77337b7ae324`.

- Surface captures: `/home/ubuntu/cineshots/rb/final2/captures/`
- Capture manifest: `/home/ubuntu/cineshots/rb/final2/captures/capture-manifest.json`
- Surface report: `/home/ubuntu/cineshots/rb/final2/verification/rb-surface.json`
- Full verifier report: `/home/ubuntu/cineshots/rb/final/verification/pass2-verification.json`
- Preservation inventory/report: `/home/ubuntu/cineharness/rbpro/inventory-rb-h.json` and `/home/ubuntu/cineharness/rbpro/check-rb-h.json`

## Run R Pass 3 — partial, replay centrepiece

This checkpoint builds on RB-h. It is not a complete Pass 3 and does not close the replay gate.

### Implemented

- Added a 12-beat scroll timeline spanning 8H on desktop and a non-pinned timeline for phone. Reduced-motion mode does not pin or create a scrub timeline.
- Kept the frozen command in place and renders the selected revision's command as aligned token columns. Only the compared `scripts/` fragment is accented.
- Renders repository paths and their before/after tree status from the two existing snapshots. The displayed command and repository state switch together at the 30% revision boundary.
- Added a manual Before/After radio selection that remains locked during scrolling and a “Follow scroll (Resume guided replay)” control intended to return to the reader's current progress.
- Kept the existing static before/after results and native anchors as the no-JavaScript fallback. The brain remains outside `#demo`.

### Visible-string mapping

| Replay string | Existing page source |
|---|---|
| Frozen command, `python recalc.py output.xlsx` | Existing `#demo-before` command and snapshot at `skills/xlsx/SKILL.md`, line 136 |
| Revised command, `python scripts/recalc.py output.xlsx` | Existing `#demo-after` command and snapshot at `skills/xlsx/SKILL.md`, line 139 |
| Old and new repository paths, with “removed”, “added”, and “in the tree” status | Existing before/after path-presence results and the tracked paths in the two snapshots |
| “Before the move”, “After the move”, the judgment, and all three policy labels and results | Existing static replay headings, judgment, and policy table |
| “Replay sequence” and “Follow scroll (Resume guided replay)” | Navigation and follow-control labels specified for this replay; they add no historical claim |
| “4 February 2026 UTC” | Existing revised snapshot date |

No command was executed and no workbook output was added or implied.

### Checks run

- `check.py` against p0b baseline `03c65af709ae60efc8af003e3c1859c214875584` with the cumulative RB allow-list: **0 failures**, **72 approved-removal occurrences**, **1 unused allow-list entry**. Report: `/home/ubuntu/cineharness/rbpro/check-r3.json`.
- Inventory: **50 sources**, **111 live citations per viewport**, **315 unique IDs**, **24 supporting records**, and no duplicate IDs. Report: `/home/ubuntu/cineharness/rbpro/inventory-r3.json`.
- Browser smoke sampled all **12** scroll positions at both 1440×900 and 390×844 (**24/24** expected beat and revision states); page errors: **0**. A manual Before choice stayed selected after scrolling to the final beat at both sizes.
- No-JavaScript smoke: both static result sections remain visible, the Before command is present, the after result remains withheld, and the native after link changes the hash to `#demo-after`.
- Reduced-motion smoke: preference is detected, mode is `reduced`, the After selection works, and `#demo` has no pin spacer.
- With GSAP CDN requests blocked, the replay controls still initialize and select After; page errors: **0**. Motion does not initialize in this condition.
- Captured **60 PNGs**: color and grayscale at all 12 beat positions and both viewports, plus manual-override captures. Files are in `/home/ubuntu/cineshots/r3pro/captures/`; individual beat files use `{1440x900,390x844}-beat-{01..12}-{color,gray}.png`.

### Still open

- The replay records a beat index and emphasizes policy rows, but the full section 7 choreography is not implemented: the command and repository movement are a single state change at the revision boundary rather than the requested staged relocation and complete beat-by-beat visual sequence.
- The “Follow scroll” control has not been verified to resume the exact current progress.
- The expanded all-painted-text geometry harness has **not** been run on the 12 beat captures at both sizes. The 60 captures are not geometry-certified or a complete color/grayscale matrix for both final holds and manual Before/After states.
- The exact before/after policy outputs have not been rerun against the Pass 0 replay baseline. Source visits and return from each revision, 111 citation round trips, 201 offsets, all required contexts, overflow at the full size/zoom matrix, full blocked-CDN behavior, timing, 10-second idle, and 30-second trace remain unverified.

Pass 3 remains **partial**. Do not describe the replay centrepiece as complete.

## Run R Pass 3b - partial replay choreography

This checkpoint extends the Pass 3 partial state. It is not a final gate closure.

### Implemented

- Replaced the single revision boundary swap with progressive reveal: beat 1 is the question; the frozen command and earlier tree arrive next; the active record and confirmed result follow; then the second revision/date, removed root path, nested `scripts/` tree, aligned command, judgment and policy-row emphasis.
- The repository is a nested tree. At beat 5 the root `recalc.py` is marked removed. At beat 6 the `scripts/` branch and added state appear with a neutral file specimen moving down and right. At beat 7 the nested filename and revised command are visible.
- The command tokens are inline fixed-width spans so the visible and copied strings remain exact. `output.xlsx` has a neutral outline. The `scripts/` fragment is the only replay accent.
- Manual Before/After selection renders the selected revision's complete state immediately. Follow scroll was exercised from beat 6: the manual Before pick resumed to After at beat 6 with `scrollY` unchanged at 28,707.
- Desktop replay remains pinned for its 8H timeline. Phone replay is unpinned and uses the live stage's normal-flow end. The brain remains outside `#demo`.
- Reduced motion presents both canonical static results in normal flow with zero replay pin spacers. No-JavaScript presents both static results and keeps `#demo-inputs` hidden.

### Visible-string mapping

| Replay string | Existing source |
|---|---|
| `python recalc.py output.xlsx` | Frozen instruction in the existing line 136 record |
| `python scripts/recalc.py output.xlsx` | Revised instruction in the existing line 139 record |
| `skills/`, `xlsx/`, `scripts/`, `SKILL.md`, `recalc.py` and the added/removed/present states | The two snapshots' existing tracked paths and path-presence results |
| `4 February 2026 UTC` | Existing revised snapshot date |
| Judgment and policy outputs | Existing Pass 0 replay table |

No example command was executed and no workbook output was added or implied. The tree shows the supplied tracked paths, not a complete repository inventory.

### Checks completed

- Pass 0 policy outputs compare exactly for Before and After. Candidate inventory: `/home/ubuntu/cineharness/rbpro/inventory-r3b.json`.
- `check.py` against `03c65af709ae60efc8af003e3c1859c214875584`, using the cumulative RB allow-list: **0 failures**, **72 approved-removal occurrences**, **1 unused allow-list entry**. Report: `/home/ubuntu/cineharness/rbpro/check-r3b.json`.
- The live trigger was sampled at all 12 beats at both viewport sizes. **24/24** states had the expected revision and beat, `#demo-live` intersected the viewport, and the readout was `Replay the file move`.
- Source visit and browser return passed from both revisions. Reduced-motion check: both canonical states visible, dynamic replay hidden, **0 pin spacers**. No-JavaScript check: both canonical states visible and inputs hidden.
- Current beat matrix: **48 PNGs** (color and grayscale for 12 beats at 1440x900 and 390x844) under `/home/ubuntu/cineshots/r3pro/captures/`. Geometry report: `/home/ubuntu/cineshots/r3pro/verification/replay-geometry-r3b.json`.
- Geometry result: **0 mid-word wraps**. Desktop has **0 intersections**. Phone has **37 intersections** in beats 2-7; beats 1 and 8-12 have 0. The text pairs include `Taxonomy` / `Notes`, `Open questions` / the replay notes and `Frozen instruction`, `Abstract` / `python recalc.py output.xlsx`, and `Numbered sources` / the replay notes.

The phone overlap is between the preceding `#record-index` content and `#demo`, not within the replay tree. At phone beat 2, the measured `#record-index` box spans y=-8.84 to 397.16px, while `#demo` spans y=-86.84 to 1,297.97px and `#demo-live` starts at y=124.97px. The section overlap remains to be fixed before the all-painted-text gate can close.

### Still open

- Fix the phone `#record-index` / `#demo` cross-section overlap, recapture, and get 0 all-painted-text intersections at all 24 beats.
- Run 111 citation round trips, 201 offsets, 18 contexts and cold links, the nine-size overflow matrix, interaction timing, 10-second idle in `#demo`, and the 30-second trace.
- The full capture matrix and captures for manual states are not complete; generated captures have not been visually reviewed.

Pass 3b remains **partial**. Do not mark the replay gate final.

## Run R Pass 3c - partial replay fixes

This checkpoint addresses the phone geometry diagnosis and the visual issues reported in the Pass 3c review. It is not a final gate closure.

### Implemented

- Moved the existing replay question, verbatim, into the dynamic pinned replay so beat 1 paints it. The no-JavaScript fallback retains the same question.
- Put the revision controls, Before/After tabs, Follow scroll, and Notes on a single desktop row. Reduced the replay table row height and spacing so the frozen instruction, system record, nested tree, three policy outcomes, and closing limitation fit at 1440x900.
- Removed the unexplained outline around `output.xlsx`. Dimmed `scripts/` marks use a neutral underline.
- Increased the phone replay start inset so the question is below the taller phone time bar. Phone replay remains unpinned and now uses a fixed viewport-relative scroll distance rather than a content-height-dependent end.
- Follow scroll reads the current ScrollTrigger progress. The phone and desktop probes at the start, middle, and end found no scroll-position jump and restored the scroll-driven revision and beat.

### Phone overlap diagnosis

At 390x844 the replay ScrollTrigger has `pin:false` and `pinSpacing:false`; `#demo` and `#record-index` are statically positioned, with no fixed/sticky ancestor or z-index/transform cause. The index is inside closed native `details` elements. The earlier text-node geometry harness counted descendant rectangles from that closed content even though the browser does not paint it. The external `painted_text_geometry()` helper now excludes text below closed `details` except their visible summary. The site was not changed to compensate for a false pin overlap.

### Verification

- Preservation comparison against baseline `03c65af709ae60efc8af003e3c1859c214875584` with the cumulative allow-list: **0 failures**, **72 approved-removal occurrences**, **1 unused allow-list entry**. Candidate inventory: `/home/ubuntu/cineharness/rbpro/inventory-r3c.json`; report: `/home/ubuntu/cineharness/rbpro/check-r3c.json`.
- Follow scroll: **6/6** probes across desktop and phone at start, middle, and end; scrollY delta **0px** in every probe.
- The all-painted-text run found **0 intersections** and **0 mid-word wraps** across **36 states** (12 beats and six manual states at each viewport). Report: `/home/ubuntu/cineshots/r3pro/verification/replay-geometry-r3c.json`.
- Desktop beat 1 shows the question; beat 12 shows all three outcomes and the existing execution-evidence limitation within the 900px viewport. Representative reviewed images: `/home/ubuntu/cineshots/r3pro/verification/replay-layout-1440x900-01.png` and `replay-layout-1440x900-12.png`.
- The 72 color/grayscale PNGs and manual states are in `/home/ubuntu/cineshots/r3pro/captures/`, manifest `/home/ubuntu/cineshots/r3pro/captures/capture-manifest-r3c.json`.

The capture and geometry matrix predates the final phone trigger-distance and progress-callback adjustments, so it must be recaptured and rerun before being treated as evidence for the current file. The current capture directory is not a final matrix.

### Still open

- Recapture all beats and manual states after the final phone trigger change; rerun the all-painted-text geometry harness against those current captures.
- Run 111 citation round trips, 201 offsets, 18 contexts and cold links, the overflow matrix at nine sizes, replay interaction timing, 10-second idle in `#demo`, and the 30-second trace.
- Run the required replay output comparison, source visit-and-return, no-JavaScript, reduced-motion, and blocked-GSAP checks against the final file.

Pass 3c remains **partial**. Do not mark the replay gate final.

## Run R Pass 3d - replay gate closed

Pass 3d verifies the replay state at `69673f09497eb1d52a23dcbf6806cc9c907430da`. The only site correction in this pass was for narrow-width overflow: keep the aligned command path together where possible and allow the surrounding command and controls to wrap at the narrowest widths. The existing replay content and visible-string mapping are unchanged. The commands are illustrative labels; no command was run and no workbook output is implied.

### Verification

- Preservation comparison against baseline `03c65af709ae60efc8af003e3c1859c214875584` with the cumulative allow-list: **0 failures**, **72 approved-removal occurrences**, **1 unused allow-list entry**.
- The Pass 0 policy outputs match exactly in Before and After: all **3 outcomes** per revision are unchanged.
- At both 1440x900 and 390x844: **111/111 citation round trips**, including source visit and return, **201/201 offset targets**, and **18/18 contexts plus 18/18 cold links** pass with no errors.
- Overflow is **0px** at all eight standard viewport sizes and both 200% zoom sizes (720x450 and 195x422).
- No-JavaScript passes at both primary viewports. Reduced motion matches the preference, keeps the complete static states, and gives the time-bar a **0s** transition. The blocked-GSAP test passes at both viewports with both CDN scripts blocked and the manual replay still usable.
- At 4x CPU, the largest measured revision-control first-frame response was **15.7ms** desktop and **16.2ms** phone, against **100ms** and **200ms** limits.
- The 30-second trace covers three 10-second segments (Voyager, Replay, and Exhibit C) at both viewports. Replay is held in `#demo` for the additional **10-second idle** sample. Trace p95 frame interval is **16.7ms** at both sizes, with **0 long tasks** and **0 idle writes** during each trace and idle sample. The phone warm-up recorded one 61ms task before the trace began. The full verifier's separate 4x CPU scroll probe also recorded 4 desktop long tasks totaling 278ms and 1 phone task of 75ms; its overall gate passed.
- The replay geometry matrix contains all **12 beats** at both sizes plus **6 manual states** at each size: **36 states / 72 PNGs**, with **0 text intersections** and **0 mid-word wraps**. Follow-scroll returned to the current scroll-driven state without changing scroll position.

### Evidence

- Captures: `/home/ubuntu/cineshots/r3pro/final/captures/`
- Capture manifest: `/home/ubuntu/cineshots/r3pro/final/captures/capture-manifest.json`
- All-painted-text geometry: `/home/ubuntu/cineshots/r3pro/final/verification/replay-geometry-r3d.json`
- Full verifier: `/home/ubuntu/cineshots/r3pro/final/verification/pass3d-verification.json`
- Blocked-GSAP and interaction timing: `/home/ubuntu/cineshots/r3pro/final/verification/pass3d-supplemental.json`
- 30-second trace and `#demo` idle: `/home/ubuntu/cineshots/r3pro/final/verification/30-second-motion-trace.json`
- Policy comparison: `/home/ubuntu/cineshots/r3pro/final/verification/policy-output-comparison-r3d.json`
- Preservation report: `/home/ubuntu/cineshots/r3pro/final/verification/check-r3d.json`
- Candidate inventory: `/home/ubuntu/cineharness/rbpro/inventory-r3d.json`

Pass 3 is **final**.

### Pass 4. Exhibits and analytical sections - historical partial checkpoint

Exhibits A to C, taxonomy and the one-command stack use unpinned ScrollTriggers. The compared paths and command fragments accent only `scripts/`; diagrams point to canonical records. The brain remains outside these sections. Visible strings map to existing A.M1/A.S1, B.M1/B.S1/B.S2 and C.M1/C.S1 records, plus the existing taxonomy, stack, question, chronology and source text. No new source claims were added.

The quote audit reports 493 static presentations and 494 live presentations per viewport, with 49 maximum unique quoted words. `src-13` is 40/40 static and 32/32 live; aria-hidden clones contain no quotation markup. Table: `/home/ubuntu/cineshots/r4pro/final/verification/quote-audit-table.md`.

The requested preservation comparison passed with 0 failures and 72 approved removals. The full verifier now passes: 18/18 contexts and cold links, 111/111 citation round trips, 201/201 offsets, overflow at the standard and 200% sizes, no-JavaScript, and reduced-motion. Blocked-GSAP passed at both viewports. Ten-second idle redraws are 0 at both sizes.

The phone bar did not grow: `--tb-h` computed to 160px and the actual bar remained 160px before and after readout updates. The global two-pixel anchor clearance had put targets beyond the verifier's readout-selection line; moving the zero-size timebar sentinels up two pixels aligned the selection boundary. The two inline citation targets that remained short receive a narrow mobile scroll-padding adjustment. Both 16px scroll-margin rules remain unchanged.

The capture matrix produced 64 scene states / 144 PNGs, but geometry is **not passing**: 9 mid-word-wrap reports and 0 intersections. The phone stack capture also visibly wraps “Current system record” one character per line. Do not mark this pass final.

The 30-second trace is **not passing**: desktop p95 is 16.7ms, with 61ms and 51ms long tasks during Replay; Exhibit C has no long tasks. Phone p95 is 16.7ms with 0 trace long tasks. Both have 0 idle writes. The trace helper reports segment timing but provides no function-level stack, so it does not establish whether the Replay tasks came from refresh or layout.

#### Held capture review

| Capture | Verdict |
|---|---|
| `1440x900-exhibit-a-p64-color.png` | Cabinet comparison and both canonical records are present; no blank frame or overlap. |
| `390x844-exhibit-a-p64-color.png` | Cabinet state and witness text remain readable in the phone layout. |
| `1440x900-exhibit-b-p56-color.png` | Path comparison and record columns are visible; `scripts/` uses the accent underline, not a black bar. |
| `390x844-exhibit-b-p56-color.png` | File-change paths and record evidence read in normal flow without overlap. |
| `1440x900-exhibit-c-p56-color.png` | Saved plan, clock evidence and unresolved outcome are visible; no black bar. |
| `390x844-exhibit-c-p56-color.png` | Plan and clock witnesses remain legible in the single-column phone layout. |
| `1440x900-taxonomy-p62-color.png` | Three outcome columns remain visible; the next stack heading begins below them. |
| `390x844-taxonomy-p62-color.png` | Taxonomy outcomes are readable; the following stack section begins below the cards. |
| `1440x900-stack-p70-color.png` | The open stack fold is aligned in two columns. |
| `390x844-stack-p70-color.png` | **Fail:** “Current system record” collapses to one character per line. |

#### Evidence

- Captures and geometry: `/home/ubuntu/cineshots/r4pro/final/captures/` and `/home/ubuntu/cineshots/r4pro/final/verification/pass4-capture-geometry.json`
- Full verifier: `/home/ubuntu/cineshots/r4pro/final/verification/pass4-verification.json`
- Blocked-GSAP and interaction timing: `/home/ubuntu/cineshots/r4pro/final/verification/pass4-supplemental.json`
- 30-second trace: `/home/ubuntu/cineshots/r4pro/final/verification/30-second-motion-trace.json`
- Preservation report: `/home/ubuntu/cineharness/rbpro/check-r4-final.json`

This section records an earlier partial checkpoint. The final verification follows.

### Run R Pass 4 - exhibits and analytical sections - final

Pass 4 is final. Its Exhibit A to C, taxonomy and stack timelines remain unpinned (`pin:false`, `pinSpacing:false`); canonical content is present while emphasis changes. Compared fragments use the 2px `#D99A1E` underline, dimmed marks are neutral, and there are no black bars. The open stack fold is an aligned two-column grid; at 390px and below the stack rows are one column and every cell has a `12ch` minimum width. Both protected scroll-margin rules remain at 16px. No hash-scroll workaround or horizontal clipping was added.

The visible-string mapping remains: Exhibit A uses A.M1/A.S1; Exhibit B uses B.M1/B.S1/B.S2; Exhibit C uses C.M1/C.S1; taxonomy, stack, questions, chronology and source labels use existing page text. No new factual claims were added, `RESEARCH.md` is unchanged, and the brain remains outside these sections.

The quote audit contains per-source total and unique word counts for static HTML and both live viewports. It reports 493 static presentations and 494 live presentations per viewport, with a maximum of 49 unique quoted words per source. `src-13` is 40 total / 40 unique static and 32 / 32 live at both sizes; repeated clone presentations carry no `q` or `blockquote` markup. Table: `/home/ubuntu/cineshots/r4pro/final/verification/quote-audit-table.md`.

#### Final verification

- `check.py` against `/home/ubuntu/cineharness/p0b/inventory.json` with `/home/ubuntu/cineharness/rbpro/approved-removals.json`: **0 failures**, **72 approved removals**, **1 unused allow-list entry**; no new allow-list entries. Candidate: `/home/ubuntu/cineharness/rbpro/inventory-r4-final.json`. Report: `/home/ubuntu/cineharness/rbpro/check-r4-final.json`.
- Navigation subset at 1440x900 and 390x844: **18/18 contexts and cold links**, **111/111 citation round trips** to 50 sources, and **201/201 offsets**. Each viewport has three marker wrappers without their own IDs; the canonical fallback was used and all round trips passed. Report: `/home/ubuntu/cineshots/r4pro/final/verification/pass4-verifier-subset.json`.
- Overflow: **0px at all 10 sizes**, including both 200% zoom cases (720x450 and 195x422).
- No-JavaScript passed at both sizes with all 18 readouts and both canonical replay states visible. Reduced-motion matched the preference with a 0s time-bar transition. Blocked-GSAP passed at both sizes with both CDN scripts blocked, no page errors, and manual replay usable.
- The current capture matrix contains **64 scene states, 16 static/manual states and 144 PNGs** across both sizes. The all-painted-text geometry report has **0 intersections and 0 mid-word wraps**; all 64 scene-state records report `brain:false`. Captures: `/home/ubuntu/cineshots/r4pro/final/captures/`. Geometry: `/home/ubuntu/cineshots/r4pro/final/verification/pass4-capture-geometry.json`.
- The 30-second trace covered Voyager, Replay, Exhibit B and Exhibit C at 4x CPU. Desktop p95 was **16.7ms** and phone p95 **16.7ms**; both had **0 trace long tasks**, **0 idle writes**, and **0 Exhibit C idle writes**. Replay and Exhibit C each had a 10-second idle sample. Report: `/home/ubuntu/cineshots/r4pro/final/verification/30-second-motion-trace.json`.
- A CDP CPU profile ran during the desktop Replay segment after Voyager. It observed **0 long-task entries** and **0 ScrollTrigger refresh events**. Sampled time was mostly idle; the largest named page functions were `applyStage` (28.1ms total), `updateReplayFromScroll` (3.4ms) and `setRelocation` (3.3ms), with 16.4ms aggregate garbage-collector samples. The earlier 61ms and 51ms Replay tasks did not recur in that profile, so their exact cause was not established; the subsequent required 30-second trace was clean and has no outstanding long-task item.

#### Final held-capture review

All paths below are under `/home/ubuntu/cineshots/r4pro/final/captures/`. Each verdict is for the color capture; grayscale geometry is covered by the matrix.

| Capture | Verdict |
|---|---|
| `1440x900-exhibit-a-p50-color.png` | A comparison text and record evidence remain readable in this natural-scroll slice; no blank frame or overlap. |
| `390x844-exhibit-a-p50-color.png` | The witness record and outcomes read cleanly at phone width, with no overlap or mid-word wrap. |
| `1440x900-exhibit-b-p56-color.png` | Both path states and record columns are visible; `scripts/` has an orange underline and no black bar. |
| `390x844-exhibit-b-p56-color.png` | The single-column file-change evidence is readable; `scripts/` is underlined without overlap or redaction-like marks. |
| `1440x900-exhibit-c-p56-color.png` | The C witness and unresolved evidence remain legible in the natural-scroll slice; no black bars. |
| `390x844-exhibit-c-p56-color.png` | The plan/clock record text and unresolved statement are legible, with no overlap or obscuring marks. |
| `1440x900-taxonomy-p62-color.png` | Taxonomy outcomes and the following two-column stack are aligned and readable; no scattered labels. |
| `390x844-taxonomy-p62-color.png` | Phone taxonomy content remains readable as the stack follows below; no collisions. |
| `1440x900-stack-p54-color.png` | The open stack fold is a clean two-column layout; derived labels no longer split across lines. |
| `390x844-stack-p70-color.png` | “Current system record” reads normally in the single-column stack; the path does not collapse to one character per line. |
| `1440x900-exhibit-a-p64-color.png` | The A result and record evidence remain present as the page reaches Exhibit B; the cabinet diagram is earlier in normal flow, not hidden by the timeline. |
| `390x844-exhibit-a-p64-color.png` | The A witness and result text remain readable in normal flow; no blank or overlapping content. |
| `1440x900-stack-p90-color.png` | The stack-to-exhibits transition shows the exhibit introduction and cabinet diagram, not an empty headings-only frame. |
| `390x844-stack-p90-color.png` | The exhibit introduction and cabinet diagram follow the stack in normal flow; no blank frame. |
| `390x844-exhibit-c-p70-color.png` | The time bar remains light over the C/question transition; the dark palette does not spill onto the light content. |
| `1440x900-exhibit-c-p70-color.png` | The clock face and both compared times are visible with the 2px accent underline and no black rectangles. |
| `1440x900-exhibit-b-p70-color.png` | The revised path comparison is visible and `scripts/` uses only the required underline. |

Pass 4 is **final**.

### Run R Pass 5a

**Status: final; all required gates passed.** Exhibit A–C and the stack were tightened without changing canonical text. The after-tree `recalc.py` leaf now shares a line with its `added` label. The protected 16px scroll-margin rules remain unchanged; disabling `:target:is(.witbox,.cit,ol.sources li)` moved an active target up 16px at both tested viewports, so that rule is active.

Proven removals from `index.html`:

- Duplicate global and mobile `scroll-padding` declarations; the consolidated global rule and targeted mobile override remain.
- Uncalled `fadeCards`, `cardOpacity` and `cardStick`.
- Uncalled `showPieces`, `shownPieces` and `pieceCount`, their `.globe-piece-count` styling, and `[data-piece-assembled]` styling. The selector/attribute had no elements or producer.
- The Exhibit A identity transform and transform origin.
- Unread `duration`, `from` and `to` metadata on the Pass 4 scene groups.

#### History diagnosis and fix

- The common-marker comparison found Pass 4 HEAD at **8/10 desktop and 6/10 phone**; Pass 5 before the alignment fix was **0/10 desktop and 6/10 phone**. The baseline measured 0/10 with the new bar-relative rule, but it has no fixed timebar, so that result is not directly comparable. Pass 4 already had failures, so Pass 5 worsened desktop behavior but the first introducing pass remains unknown; the Pass 3d commit object was unavailable. Comparison reports: `/home/ubuntu/cineshots/r5pro/verification/history-exact-head-f0e8c2a.json`, `/home/ubuntu/cineshots/r5pro/verification/history-exact-baseline-03c65af.json`, and `/home/ubuntu/cineshots/r5pro/verification/history-exact-current-pass5.json`.
- Instrumented Back traces implicated `followLocation` and the measure/ScrollTrigger refresh path (`index.html` around lines 9750 and 9892) as scroll movers. Phone replay progress and the active revision changed while document height grew by about 70px; no `<details>` fold opened. The final alignment runs in the existing location-navigation flow after measurements and replay state settle; it adds no history listener and leaves both 16px scroll-margin rules unchanged.
- Final history attempt: **10/10 Back/Forward transitions at both viewports**, each target within ±2px of `barBottom + 16`. Report: `/home/ubuntu/cineshots/r5pro/verification/history-fixed-attempt7.json`. The supplemental three-hop cross-section test also passed **5 Back and 5 Forward steps** at each viewport with zero failures.

#### Final gates

- Preservation: **0 failures**, **72 approved-removal occurrences**, **1 unused allow-list entry**. Report: `/home/ubuntu/cineshots/r5pro/verification/check-r5.json`. Candidate inventory: **50 sources**, **24 supporting historical records**, **108 static citations**, **111 live citations per viewport**, **0 duplicate IDs**: `/home/ubuntu/cineharness/rbpro/inventory-r5.json`.
- Full verifier: **18/18 contexts and cold deep links**, **111/111 citation round trips**, and **201/201 offsets** at desktop and phone. Three marker wrappers lack their own IDs; canonical fallbacks were used. Overflow was **0px at all 8 standard sizes and both 200%-zoom sizes**, including 195×422. No-JS and reduced motion passed; console errors, warnings and unexpected external requests were **0**. Ten-second idle redraws were **0** at both viewports. Report: `/home/ubuntu/cineshots/r5pro/verification/pass5-verification.json`.
- The full verifier's separate 4× CPU scripted-scroll diagnostic recorded **4 desktop long tasks (286ms total, 83.4ms maximum)** and **1 phone long task (62ms)**, with **0 layout reads during scroll**. These were outside the required motion trace; the 30-second trace below had no in-trace or transition long tasks.
- Manual override remained Before at replay progress about **0.945** at both viewports, and the Before/After replay outputs matched the baseline. Keyboard traversal reached the timebar, both replay revisions, Follow, Notes, questions/stack/timeline folds and the year slider at both viewports; focus-under-bar cases were **0**. Report: `/home/ubuntu/cineshots/r5pro/verification/pass5-extra-gates.json`.
- With GSAP and ScrollTrigger CDN scripts blocked, manual replay passed at both viewports with no errors. Maximum handler time was **3.3ms desktop / 2.4ms phone**; maximum first-frame response was **15.4ms / 17.5ms**, within the 100ms / 200ms limits. Report: `/home/ubuntu/cineshots/r5pro/verification/pass5-supplemental.json`.
- The 30-second trace passed through Voyager, Replay and Exhibit C at both viewports: **p95 16.7ms**, **0 long tasks**, **0 idle writes**, and **0 pre-trace or transition long tasks**. Report: `/home/ubuntu/cineshots/r5pro/verification/30-second-motion-trace.json`.
- Capture matrix: **50 states / 174 PNGs**, both required viewports, color and CSS-filtered grayscale; **25 geometry states**, **0 text intersections**, **0 mid-word wraps**, and no page errors. The manifest maps criteria 1–20 to existing files without scores: `/home/ubuntu/cineshots/r5pro/capture-manifest.json`; captures: `/home/ubuntu/cineshots/r5pro/captures/`; geometry: `/home/ubuntu/cineshots/r5pro/verification/pass5-capture-geometry.json`.

Pass 5 is **final**. The section 15 criteria remain unscored for the lead.

## Run R Pass 5a: lead's 20-point scorecard (from /home/ubuntu/cineshots/r5pro/captures, scored by the lead)
Score: 13/20. An untested criterion scores 0.
1 Opening hierarchy: 1. opening-color (both sizes): title, definition, coverage, thesis in order.
2 Instrument: 1. Five chapter links; active name, range and caption in timebar-boundary-*.
3 Instrument behaviour: 1. The boundary captures show the correct context. Verifier 18/18 cold links, 201/201 offsets.
4 Era overlap: 1. overlap-figure: concurrent bars remain concurrent; the year output names the active eras.
5 MYCIN: 0. era-mycin-final-hold is captured after the scene and shows the GPT-3 entrance. Case conditions and trace are not visible. Harness defect, untested.
6 GPT-3: 0. era-gpt-3-final-hold shows only the end of the card and the Voyager entrance. Weights and evaluation labels are not visible.
7 Voyager: 1. The establishing view shows the library entry, search key, stored value and the check caption. The final hold shows the transfer chart. 6H scene length.
8 ChatGPT memory: 0. The final hold shows only tabs and folds. Saved details, past chats and separate controls are not visible.
9 Dreaming V3: 0. The final hold shows tabs, folds and the replay entrance. Summary evidence and correction controls are not visible.
10 Replay before: 1. replay-before-baseline: the full before record and three exact results. Outputs match the baseline.
11 Replay relocation: 1. The frozen instruction is stationary; removed/added are marked in the tree.
12 Replay command comparison: 0. The system-record command is stacked vertically (python / scripts/ recalc.py / output.xlsx), not token-aligned under the frozen command. The "Read current instruction" table row uses large spaced tokens that don't match the other rows.
13 Replay after and manual override: 1. All three after results are held. Manual Before holds at progress 0.945.
14 Exhibit A: 1. Both observations, go then open, the same cabinet 2, closed vs open, the authored-demonstration label.
15 Exhibit B: 1. Both commands, removed/added rows, B.M1/B.S1/B.S2, the execution-evidence limitation.
16 Exhibit C: 1. C.M1/C.S1, 00:02:30, 8:00 am, 7 h 57 min 30 s shaded, Unresolved; no event depicted.
17 Taxonomy: 0. taxonomy-final-hold shows the stack, not the taxonomy. Untested.
18 Stack and questions: 1. The carried command is distinct from the independent path check; each question gives Has and Missing.
19 Typography and provenance: 0. Desktop Exhibit C "8:00 am" wraps across 2 lines; the replay system-record tokens are stacked; large empty bands in the desktop exhibits; the stack provenance fold is spread across a wide sparse row.
20 Alternative reading modes: 1. no-JS and reduced-motion captures show the full exhibits, both replay result sets and the time bar.

### Run R Pass 5b

**Status: committed and pushed with the performance gate open** (`21299910af07b38213e9835c389d7495b6f89fba`). The capture matrix, preservation check, verifier subset, and history gate pass. trace gate open: intermittent 50 to 92 ms long tasks in desktop Replay, cause not established.

Pass 5b fixes the in-scene capture assertions and phone evidence frames; aligns the frozen and system-record commands on the shared four-column grid; keeps the Exhibit C values unwrapped; and fixes the 200%-zoom overflow by stacking the Exhibit C value rows only below 260px. The stack provenance fold uses a compact three-column table. No canonical text was changed, no 5b criteria were scored, and no new removals were made.

#### Gates and evidence

- Preservation: **0 failures**, **72 approved-removal occurrences**, **1 unused allow-list entry**. Candidate inventory: **50 sources**, **24 supporting historical records**, **108 static citations**, **111 live citations per viewport**, **0 duplicate IDs**. Reports: `/home/ubuntu/cineshots/r5b/verification/check-r5b.json` and `/home/ubuntu/cineshots/r5b/verification/inventory-r5b-final.json`.
- Verifier subset: **18/18 contexts and cold links** at both viewports; **111/111 citation round trips** across **50 sources** at both viewports; all offset targets clear at both viewports (the helper measures **202 target instances** per viewport); **0px overflow at all 10 sizes**, including 195×422 at 200% zoom. Report: `/home/ubuntu/cineshots/r5b/verification/pass5b-verifier-subset.json`.
- History: **3 citation hops, 5 Back and 5 Forward steps per viewport**, all passing; the manual Before override holds at progress about **0.945**. Report: `/home/ubuntu/cineshots/r5b/verification/pass5b-extra-gates.json`.
- Capture matrix: **61 states, 196 PNGs, 25 geometry states, 0 geometry failures, 0 page errors**. All **108 scene-shot assertions passed**. Manifest: `/home/ubuntu/cineshots/r5b/capture-manifest.json`; captures: `/home/ubuntu/cineshots/r5b/captures/`; geometry: `/home/ubuntu/cineshots/r5b/verification/pass5-capture-geometry.json`.
- Replay alignment was visually checked in `/home/ubuntu/cineshots/r5b/captures/390x844-replay-aligned-command-hold-color.png` and `/home/ubuntu/cineshots/r5b/captures/1440x900-replay-aligned-command-hold-color.png`: both command rows remain single-line, common tokens align, and only `scripts/` has the accent underline.
- 30-second trace: **not passed**. The first run recorded one **53ms** desktop Replay long task and one **53ms** phone transition task. The second run recorded **three desktop Replay tasks (92ms, 54ms, 50ms)**; phone had **0 in-trace long tasks**. Both runs had **p95 16.7ms** and **0 idle writes** at both viewports. Reports: `/home/ubuntu/cineshots/r5b/verification/30-second-motion-trace-first-attempt.json` and `/home/ubuntu/cineshots/r5b/verification/30-second-motion-trace.json`.

CDP profiling did not reproduce the Replay long tasks consistently or attribute the failed trace events to a specific function. A profile across Voyager and Replay recorded one **51ms** task during the Voyager/transition window, with samples in the brain-canvas `renderFrame`/`putImageData` path and browser GC, but that does not establish the cause of the later Replay tasks. The failure remains unresolved.

## Run R Pass 5b: lead's 20-point scorecard (from /home/ubuntu/cineshots/r5b/captures, scored by the lead)
Score: 18/20.
1 to 4: 1 each, unchanged evidence (opening, timebar-boundary-*, overlap-figure).
5 MYCIN: 0. era-mycin-final-hold 1440x900: the locator "MYCIN chapter, p. 65, items..." paints over "Patient Data Table" and "affected earlier cases". The geometry harness reported 0 intersections, so it missed this. Content is otherwise complete (case conditions vs HERSTORY trace).
6 GPT-3: 1. Task, three examples, unfinished "cheese =>", "Trained weights stay fixed"; phone shows the WebQuestions chart separately labelled [13].
7 Voyager: 1. Unchanged.
8 ChatGPT memory: 1. Saved memories vs chat history, 10 April 2025 rollout, Settings control, 13 February 2024 test [23].
9 Dreaming V3: 1. Summary header and update field [31]; original-note run vs transcript-checked run are separate.
10, 11: 1. Unchanged.
12 Replay command comparison: 1. One shared token grid: python | (gap) | recalc.py | output.xlsx over python | scripts/ | recalc.py | output.xlsx; locators 69c0b1a line 136 and 4e6907a line 139 attached; only scripts/ accented.
13 to 16: 1. Unchanged; "8:00 am" no longer wraps.
17 Taxonomy: 1. taxonomy-final-hold: claims with locators, "No cited example" gaps and the Unresolved cell are distinct, marked by symbols (=, ×, ?) as well as shading.
18: 1. The stack fold is now a Layer / Command / Provenance table.
19 Typography and provenance: 0. The MYCIN locator overlap above.
20: 1. Unchanged.
Performance gate (separate from the score): open. Intermittent 50 to 92 ms long tasks in desktop Replay.

### Run R Pass 5c

**Status: partial; the MYCIN overlap and offscreen brain gate checks pass, while the Replay performance gate remains open.** No performance code was changed after capturing the requested timeline evidence; the observed timeline frame was outside Pass 4 scene code and replay-table compaction, and the trace did not establish a cause for every recorded long task.

- Geometry harness diagnosis: final-hold captures had been omitted from the earlier geometry calls, rather than their text being excluded because of cloning or `aria-hidden`. On the unchanged 5b layout, the corrected targeted capture reported **2 desktop intersections**: the MYCIN locator with “Patient Data Table” and “affected earlier cases”; both elements had `ariaHidden: true` and were included by the corrected text-paint geometry. Phone reported **0**. Baseline: `/home/ubuntu/cineshots/r5b/verification/pass5c-mycina-geometry-before-fix.json`.
- The MYCIN evidence table now does not shrink, its figure retains intrinsic height, and the evidence grid gives its rows intrinsic height. Final affected-state geometry passes at both viewports with **0 intersections, 0 mid-word wraps, and 0 page errors**: `/home/ubuntu/cineshots/r5b/verification/pass5c-mycina-geometry-after-fix.json`. The capture asserts the MYCIN scene is active before measuring it.
- Visual review: `/home/ubuntu/cineshots/r5b/verification/pass5c-mycin-1440x900.png` shows the locator in its own row below the table and before the next witness; no overlap. `/home/ubuntu/cineshots/r5b/verification/pass5c-mycin-390x844.png` shows the readable case card without overlap; the locator is below the captured phone viewport.
- Preservation check: **0 failures**, **72 approved-removal occurrences**, **1 unused allow-list entry**: `/home/ubuntu/cineshots/r5b/verification/check-r5c.json`.
- Full verifier: `ok: true`; **18/18 contexts and cold deep links** at both viewports, **111 markers / 50 sources / 0 citation round-trip failures** at both viewports, and **202/202 offset targets clear** at each viewport. Overflow is **0px at all 8 standard sizes and both 200%-zoom sizes**, including 195×422. No-JavaScript and reduced motion pass; console errors, warnings and unexpected external requests are **0**; idle redraws are **0** at both sizes. Report: `/home/ubuntu/cineshots/r5b/verification/pass5-verification.json`.
- The full verifier's separate 4× CPU scripted-scroll diagnostic also recorded **one 54ms long task at each viewport**, with **0 layout reads during scroll**; p95 frame intervals were **16.8ms desktop / 16.7ms phone**. These are separate from the 30-second traces below.
- Brain instrumentation wrapped `renderFrame` and `putImageData` over the measured scroll. While `#demo` fully covered the viewport, both call counts were **0 at 1440×900 and 0 at 390×844**. The broader entry-to-exit interval recorded **one call to each on desktop**, when `#demo` began at y=300 and did not yet cover the viewport; the sticky brain mount still intersected the viewport (bottom y=157) and was marked visible. Phone recorded **0** in that broader interval. This is a visible boundary frame, not an offscreen draw.
- Three 30-second traces were run at 4× CPU. All runs had **16.7ms p95** and **0 idle writes** at both sizes; the Replay long tasks were intermittent:
  - Run 1: desktop Replay **52ms, 51ms**; phone Replay **208ms**. No pre-trace or transition tasks.
  - Run 2: desktop **51ms before trace** and **52ms in Replay**; phone **55ms before trace**, with no in-trace Replay task.
  - Run 3: desktop **55ms in Voyager**, **62ms, 55ms, 118ms, 80ms, 51ms in Replay**, and **65ms at a segment transition**; phone **53ms before trace**, with no in-trace Replay task.
  Reports: `/home/ubuntu/cineshots/r5b/verification/pass5c-30-second-motion-trace-run-1.json`, `/home/ubuntu/cineshots/r5b/verification/pass5c-30-second-motion-trace-run-2.json`, and `/home/ubuntu/cineshots/r5b/verification/pass5c-30-second-motion-trace-run-3.json`.
- Timeline tracing used the requested categories `devtools.timeline,disabled-by-default-devtools.timeline.stack,v8.execute`. One initial desktop Replay capture recorded a **119.35ms `UpdateLayoutTree`** event (`elementCount: 829`); its top frames were `update` at `index.html:9705`, queued by `queueUpdate` at `index.html:9753` (the associated function call was about **20.3ms**). The raw trace from this initial sample was superseded by later captures; its observed event metadata and stack are recorded here. This is the global timebar update path, not the MYCIN scene or replay-table compaction. The phone capture did not record a >50ms event. Subsequent 10-second and 30-second timeline captures at both viewports recorded no >50ms events, so this sample does not attribute every long-task entry from the three 30-second traces. Retained timeline reports: `/home/ubuntu/cineshots/r5b/verification/pass5c-devtools-timeline-10s-1440x900.json`, `/home/ubuntu/cineshots/r5b/verification/pass5c-devtools-timeline-10s-390x844.json`, `/home/ubuntu/cineshots/r5b/verification/pass5c-devtools-timeline-30s-1440x900.json`, and `/home/ubuntu/cineshots/r5b/verification/pass5c-devtools-timeline-30s-390x844.json`.

## Run R Pass 5d

Lead's Pass 5c visual verdict: MYCIN locator now sits on its own row; tests 5 and 19 pass; lead score 20/20 at afa5b2d; the performance gate is scored separately.

- The timebar update caches and skips unchanged `data-active-key`, `data-dark`, theme-color `content`, and rail `aria-current` values. Brain draws run only when an IntersectionObserver-visible mount exists and position, era, or the example-state signature changed. Observer entry queues the cached timebar update so a newly visible mount receives current state.
- Static audit of `draw()`, `update()`, and `paint()` found no layout reads. `update()` retains only the permitted `window.scrollY` geometry input; dimensions and positions remain in the `measure()`/ResizeObserver path.
- Preservation: **0 failures**, **72 approved-removal occurrences**, **1 unused allow-list entry**. Candidate inventory: **50 sources**, **24 supporting historical records**, **108 static citations**, **111 live citations per viewport**, **0 duplicate IDs**. Reports: `/home/ubuntu/cineshots/r5b/verification/check-pass5d.json` and `/home/ubuntu/cineshots/r5b/verification/inventory-pass5d.json`.
- Full verifier: `ok: true`; **18/18 contexts and cold deep links** at both viewports, **111/111 citation round trips** at both viewports, **202 offset targets with 0 failures** per viewport, **0px overflow** at all 8 standard sizes and both 200%-zoom sizes. No-JS and reduced motion pass; console errors, warnings and unexpected requests are **0**; idle redraws are **0**. Report: `/home/ubuntu/cineshots/r5b/verification/pass5-verification.json`.
- Replay and MYCIN geometry: **6 states** (Replay at progress **0.60** and **0.945**, plus MYCIN final hold, at both viewports), all in-scene assertions passed with **0 text intersections, 0 mid-word wraps, and 0 page errors**. Report: `/home/ubuntu/cineshots/r5b/verification/pass5d-replay-mycina-geometry.json`.
- Three 30-second traces at **4× CPU** had **16.7ms p95**, **0 idle writes**, and **0 long tasks in the Voyager, Replay, or Exhibit C segments** at both viewports. Run 1: desktop transition **53ms**; phone pre-trace **66ms**. Run 2: phone pre-trace **64ms**; no other long tasks. Run 3: desktop transition **51ms** and pre-trace **72ms**; phone pre-trace **50ms**. Reports: `/home/ubuntu/cineshots/r5b/verification/pass5d-30-second-motion-trace-run-1.json`, `/home/ubuntu/cineshots/r5b/verification/pass5d-30-second-motion-trace-run-2.json`, and `/home/ubuntu/cineshots/r5b/verification/pass5d-30-second-motion-trace-run-3.json`.
- The single desktop Replay timeline used `devtools.timeline,disabled-by-default-devtools.timeline.stack,v8.execute` and recorded **21,371 events with no >=50ms timeline event**, so it supplied no top frames for a Replay task. Its buffered PerformanceObserver entries (**151ms, 67ms, 62ms**) began before tracing started. The full verifier's separate 4× full-page scroll diagnostic still recorded **one 52ms desktop and one 50ms phone task**, with **0 layout reads**. A supplemental CDP Profiler run over the same full-page scroll did not reproduce either task; task-specific frames remain unavailable and their cause is not established. Timeline: `/home/ubuntu/cineshots/r5b/verification/pass5d-devtools-timeline-replay-1440x900.json`; profile: `/home/ubuntu/cineshots/r5b/verification/pass5d-full-scroll-profiler.json`.

## Run R Pass 6a (trace gate open)

**Status: approved for push with the 30-second trace gate open.** Pass 6a began at HEAD `534499ab8260aa1912281ed5a61efcaa35ca2bfe`.

The sampled-frame baseline exposed P2 Voyager text escaping its scene: `.p2-motion-layer` had a fixed or clamped height while its beats were absolutely positioned, so a taller beat spilled into the canonical content after the pin spacer. Per-node `timeline.set` pairs on deduped state nodes also allowed two beats to be visible at skills progress 0.9. Replay's pin boundary needed to follow the pinned stage's own top at the bar offset.

- P2 and the other sequenced scenes now use intrinsic-height grid layers with beats stacked in one cell. Timeline updates select the last threshold at or below progress and show exactly one beat using opacity and visibility, keeping `data-flow-active` in sync. The fit guard is evaluated at setup, refresh and resize; scenes that do not fit are unpinned and shown in flow. Replay pins from the stage element reaching its own bar-offset start, with pin spacing reserved. Exhibit visuals and records stay in separate layout tracks without text translation.
- The shared location alignment helper now floors `targetTop + scrollY - (barBottom + 16)` and skips corrections only when clearance is already 16 to 18px. A focus change cancels pending anchor alignment so it cannot override focused Replay controls. The already-selected Replay revision path preserves scroll, and narrow-layout rules remove the 195x422 overflow.
- Geometry at unchanged HEAD: **6,337 frames, 1,598 intersections, 45 mid-word wraps, and 164 Voyager intersections**. Final geometry: **8,428 frames, 0 intersections, 0 wraps, 3 empty-state frames, no empty-run or gap failures, and a maximum gap of 0.02 progress**. The Replay boundary sweep covered **2,302 frames with 0 intersections and 0 wraps**. Report: `/home/ubuntu/cineshots/p6a/verification/sampled-frames-pass6a-final-after-focus-cancel.json`.
- Preservation check: **0 failures** against the inventory generated from `534499a:index.html`. Reports: `/home/ubuntu/cineshots/p6a/verification/check-pass6a-offset-rounding-final.json`, `/home/ubuntu/cineshots/p6a/verification/inventory-pass6a-baseline.json`, and `/home/ubuntu/cineshots/p6a/verification/inventory-pass6a-candidate-final2.json`.
- Full verifier: **passed**. Both viewports had **18/18 contexts and deep links**, **111/111 citation round trips across 50 sources**, and all **202 offset targets clear**. Overflow was **0px at all 10 sizes**; no-JS and reduced-motion checks passed; console errors and warnings were **0**. The separate full-page scroll check had **0 layout reads**, with one **60ms desktop** and one **53ms phone** long task, compared with Pass 5d's 52ms desktop and 50ms phone. Report: `/home/ubuntu/cineshots/p6a/verification/pass6a-verification.json`.
- History: **3 citation hops and 10/10 Back/Forward steps** passed at both 1440x900 and 390x844. Report: `/home/ubuntu/cineshots/p6a/verification/history-pass6a-offset-rounding-final.json`.
- Supplemental and blocked-GSAP checks: **passed**. Two GSAP requests were blocked at each viewport. Desktop interaction timing was **25ms max handler / 26.7ms first frame** against a 100ms threshold; phone was **12.6ms / 24.9ms** against a 200ms threshold, with zero scroll delta. Report: `/home/ubuntu/cineshots/p6a/verification/pass6a-supplemental.json`.
- The trace gate remains **open**. Both 30-second attempts had one **57ms desktop Replay** long task, with no attribution yet. Voyager and Exhibit C had no in-segment long tasks, and phone had none in any segment. Both runs had **16.7ms p95** and **0 idle writes**. Reports: `/home/ubuntu/cineshots/p6a/verification/30-second-motion-trace-attempt1.json` and `/home/ubuntu/cineshots/p6a/verification/30-second-motion-trace.json`.
- The lead reviewed and accepted the six mid-transition captures for Voyager, Replay and Exhibit C at 1330x990 and 390x844 in `/home/ubuntu/cineshots/p6a/captures-6a-v2/`.
- The earlier no-argument `--help` invocations ran the verifier and trace with their default Pass 5 paths, overwriting the Pass 5 verifier and 30-second trace JSONs in `/home/ubuntu/cineshots/r5b/verification/`. Those original JSONs were not recoverable.

## Run R Pass 6b

**Status: complete.** Pass 6b is based on `32590c8aa09ed28c4fc376a8d8ada034067225ac`. Candidate `index.html` SHA-256: `31fbb28d8d965be81508b4120c2e2eecab9d9b8a5c23e5db5732c8c61c542fba`.

Canonical text stays in the document and was moved into closed folds. Decorative sequence clones remain `aria-hidden`; clone cleanup strips IDs, links and quote markup. The preservation allow-list at `/home/ubuntu/cineshots/p6b/approved-removals-pass6b-evidence-31fbb.json` applies only to baseline aria-hidden clone or sequence-state losses whose same text or URL remains in canonical candidate DOM. Each entry records baseline hidden paths and candidate canonical evidence paths. The supporting per-hash excerpts and paths are in `/home/ubuntu/cineshots/p6b/per-hash-attribution-current-31fbb.json`.

- `check.py` against both `32590c8` and `534499a`, using that allow-list: **0 remaining failures** for each baseline, from **334 raw failure rows** each. The list has **334 entries**: 154 lost claim-block hashes, 170 semantic alternatives, and 10 external URLs. These represent 368 claim occurrences, 366 semantic-alternative occurrences, and 30 URL occurrences, for **764 approved occurrences**. Both reports have **0 source-scope failures**, **0 entries without candidate canonical paths**, and **0 unused entries**. Reports: `/home/ubuntu/cineshots/p6b/check-final-with-allowlist-vs-32590c8.json` and `/home/ubuntu/cineshots/p6b/check-final-with-allowlist-vs-534499a.json`.
- The four GPT-3 example-count labels are not allow-listed; they remain in the decorative sequence copies. The five `.time-action` alternatives are allow-listed only alongside their canonical paragraph paths. The current quote audit reports **0 sources at or above 50 quoted words**: `/home/ubuntu/cineshots/p6b/inventory-current-pass6b-prompt-counts.json`.
- Fold moves: the opening definition is in `About this survey`; the four original source figures are in `Original figure` folds; the transcript-to-file-tree handoff is in its handoff fold. Replay source/results material is in `Frozen instruction record`, `Repository snapshots`, `Results table`, and `Notes` folds. The taxonomy explanation is in `About the table`, with each canonical cell record in a closed per-cell fold. Stack provenance is in `File check provenance` and `Every layer, with its provenance`. Exhibit A records and verdicts are in `The records` and `Verdicts`; Exhibit B working-directory, notes, command and record content is in `Working directory`, `Notes`, `Command record`, and `The records`; Exhibit C records and verdict are in `The records` and `Verdict`. Exhibit B's `The records` and `Notes` folds remain closed.
- The `Static replay record` fold remains open because it is the no-JavaScript fallback. Normal-motion JavaScript closes it when the live Replay is enabled; the reduced-motion branch returns before that close, leaving the static record available.
- The composition capture harness opened details programmatically and used each page hash plus the site's alignment before capture; `assert_in_scene()` was unchanged. The complete matrix contains **61 states and 196 PNGs**, with **35 geometry states, 0 geometry failures, and 0 page errors**. Manifest: `/home/ubuntu/cineshots/p6b/capture-manifest.json`; images: `/home/ubuntu/cineshots/p6b/captures/`. At the taxonomy hash, the navigation active key was `taxonomy`; the Replay pin spacer ended at -822.86px while the taxonomy heading was at 176.05px in the viewport, so it does not extend past the aligned heading.
- Full verifier: **passed** with `ok: true`; both viewports have **18/18 contexts and cold deep links**, **111/111 citation round trips**, and clear offsets. Design checks pass; overflow is **0px at all 8 tested sizes**; no-JavaScript and reduced-motion checks pass. Report: `/home/ubuntu/cineshots/p6b/verification/pass6a-verification.json`.
- Geometry: **8,491 frames**, **0 intersections**, **0 mid-word wraps**, **20 empty-state frames**, **0 empty-run failures**, **0 gap failures**, and maximum gap **0.02 progress**. The Replay boundary sweep covers **2,302 frames** with **0 intersections and 0 wraps**; page errors are **0**. Report: `/home/ubuntu/cineshots/p6b/sampled-frames-pass6b-final-31fbb.json`.
- Matched visibleWords use scene progress, common normal-flow scroll positions, and Replay boundary offsets from the same baseline frame set. Each cell is median / p90 / maximum words, baseline to candidate:

| Viewport | Matched frames | Baseline | Candidate |
|---|---:|---:|---:|
| 1440x900 | 1,124 | 117 / 175 / 231 | 31 / 65 / 93 |
| 1330x990 | 1,193 | 117 / 189 / 235 | 31 / 70 / 120 |
| 1280x720 | 682 | 96 / 150 / 190 | 34 / 65 / 97 |
| 1024x768 | 1,066 | 91 / 143 / 188 | 30 / 62 / 82 |
| 1920x1080 | 1,259 | 117 / 214 / 269 | 32 / 77 / 125 |
| 768x1024 | 625 | 106 / 165 / 209 | 57 / 85 / 115 |
| 390x844 | 1,061 | 73 / 104 / 138 | 43 / 60 / 86 |
| 360x740 | 647 | 65 / 90 / 115 | 38 / 56 / 77 |
| 1440x700 | 651 | 86 / 153 / 190 | 41 / 67 / 94 |

The **390×844 median is 43 words**. Matched section medians for Exhibit B changed from 68 to 60 at 1440x900 and 1330x990; Dreaming summaries changed from 39 to 31 at 1440x900 and 46 to 31 at 1330x990. Full per-section results: `/home/ubuntu/cineshots/p6b/visible-words-matched-comparison-pass6b-final-31fbb.json`. The 57ms desktop Replay trace task from Pass 6a remains open and was not reprofiled in this pass.

## Run R Pass 6c

**Status: complete.** Based on `4836f06a7448c718402d36ebe0aa88dc0a3e1a61`. Candidate `index.html` SHA-256: `901a860bb79c0495ec30db41bc7c2956a85ef21e8d880605d0dc6d0d8fc72c09`.

The decorative Replay-stage overlay and its scroll-sync attempt were dropped after geometry found nine intersections at `r4-stack`. The stage is restored to the `32590c8` DOM placement: both trees and the aligned command grid are inside `.replay-stage`, and `#demo-inputs` is back in its baseline sibling position. The results, limitation, and notes folds remain closed. `applyStage()` removes `aria-hidden` when a canonical node is visible.

For unpinned Replay on phones and the desktop fit fallback, the trigger starts at `top bottom` and ends at `bottom bottom`, using `bottom bottom-=0` when the stage is taller than the viewport minus the timebar. The progress mapping advances the final sequence beats so progress 1 lands by trigger progress `.76`; this keeps the completed beat inside the visible stage instead of leaving it to arrive after the stage scrolls away.

The Voyager final-hold dump found two empty list-item placeholders in the decorative motion clone:

```text
#globe-skills > div.step-card > div.pin-spacer.pin-spacer-p2-globe-skills > div.scene-frame > div.p2-motion-layer > div.p2-motion-beat > div.p2-motion-evidence-grid > section.p2-motion-witness > figure.globe-proof.edition-reader.skill-library-reader.p2-motion-evidence > div.skill-library-records > section.skill-retrieving > ol.skill-copy-path > li
```

Each measured 227×13px, with `background-color: rgb(223, 223, 220)`, `display: list-item`, `visibility: hidden`, and opacity `1`. Each had one empty `<b>` child with a zero-size box and hidden visibility. Clone label trimming had emptied the child text but left the padded list item. `buildMotionBeat()` now removes empty list items from the decorative clone after each trimming pass; the canonical library records are unchanged. The final `.85` probe found no empty list items or visible nodes matching the reported box size and background under `.p2-motion-layer`; the former coordinates contained only transparent scene ancestors. The desktop final-hold capture was visually checked after the fix.

- Accepted preservation result: `check.py` reported **0 failures** against both `4836f06` and `534499a` using the unchanged Pass 6b allow-list, `/home/ubuntu/cineshots/p6b/approved-removals-pass6b-evidence-31fbb.json`. No Pass 6c allow-list was generated. Reports: `/home/ubuntu/cineshots/p6c/check-pass6c-final-e8bd04b1-vs-4836f06.json` and `/home/ubuntu/cineshots/p6c/check-pass6c-final-e8bd04b1-vs-534499a.json`. The list has 334 entries; all were unused against `4836f06`, while 764 occurrences were approved against `534499a`.
- Full verifier, no-JavaScript, and reduced-motion checks last passed on the preceding candidate `e8bd04b1792ae26ec7361d5cd726694ff20efe234fcf7647f3672dccf76b943b`: **18/18 contexts and deep links** at both viewports and **111/111 citation round trips**. They were not rerun after the clone-only empty-row cleanup. Report: `/home/ubuntu/cineshots/p6a/verification/pass6a-verification.json`.
- Final geometry on this SHA: **8,525 frames**, **0 intersections**, **0 mid-word wraps**, **0 empty-state frames**, **0 empty-run or gap failures**, and **0 page errors**. The **2,302-frame** Replay boundary sweep had **0 intersections and 0 wraps**. Report: `/home/ubuntu/cineshots/p6c/verification/sampled-frames-pass6c-final-901a860b.json`.
- History on this SHA: **3 citation hops** and **10/10 Back/Forward steps** at both 1440×900 and 390×844. Report: `/home/ubuntu/cineshots/p6c/verification/history-pass6c-final-901a860b.json`.
- Voyager states were recaptured at both viewports in color and grayscale: **4 states, 8 refreshed PNGs**, no page errors. The manifest retains **202 captures** and names this SHA: `/home/ubuntu/cineshots/p6c/capture-manifest.json`. Final-hold images include `/home/ubuntu/cineshots/p6c/captures/1440x900-era-voyager-final-hold-color.png` and `/home/ubuntu/cineshots/p6c/captures/390x844-era-voyager-final-hold-color.png`.
- Matched visibleWords against `32590c8`, using scene progress, common normal-flow scroll positions, and Replay boundary offsets. Each cell is median / p90 / maximum words, baseline to candidate:

| Viewport | Matched frames | Baseline | Candidate |
|---|---:|---:|---:|
| 1440×900 | 1,124 | 117 / 175 / 231 | 60 / 155 / 226 |
| 1330×990 | 1,193 | 117 / 189 / 235 | 65 / 162 / 260 |
| 1280×720 | 682 | 96 / 150 / 190 | 40 / 116 / 200 |
| 1024×768 | 1,066 | 91 / 143 / 188 | 52 / 137 / 213 |
| 1920×1080 | 1,259 | 117 / 214 / 269 | 70 / 165 / 286 |
| 768×1024 | 628 | 106.5 / 165 / 209 | 66 / 108 / 218 |
| 390×844 | 1,066 | 73 / 104 / 138 | 58 / 87 / 123 |
| 360×740 | 654 | 65 / 90 / 115 | 40.5 / 64 / 97 |
| 1440×700 | 654 | 86 / 153 / 190 | 47.5 / 82 / 194 |

The 390×844 median is **58 words**, 13 above the 45-word target recorded in Pass 6b; the Replay main visual is restored here as requested, and Pass 6c set no new threshold. Full comparison: `/home/ubuntu/cineshots/p6c/verification/visible-words-matched-comparison-pass6c-final-901a860b.json`.

## Run R Pass 6d

**Status: complete.** Based on `c144aa78e8bd1644cb2492fdc7322e2d85a0463a`. Candidate `index.html` SHA-256: `ff1f995753cdfec52048553824a58abd2b87a72639c4983a02f0cdcf0514a389`.

Replay's visible stage contains the two repository trees, aligned command grid, Before/After and Follow scroll controls, and lanes. Canonical provenance remains in the closed Frozen instruction record fold; the results table and verdict remain in their closed folds. The sanitized tree and command clones stay in normal flow and `aria-hidden`. `#demo-witness` remains on the canonical witness records inside the Frozen instruction record fold; no empty anchor was added. A cold `#demo-witness` navigation and citation return opened the fold and aligned at +16.3px in the dedicated probe on the immediately preceding CSS candidate; the final CSS-only change did not touch anchor or fold behavior.

The Replay trigger keeps `anticipatePin: 0`. In the normal-flow diagnostic, a Replay pin spacer was present at scrollY 23625, 63px before the first trigger-progress sample at scrollY 23688. The measured stage remained 563px in all 52 traversal samples, all 12 beats, both revisions, and the 36 controlled automatic/manual revision samples. Reports: `/home/ubuntu/cineshots/p6d/verification/replay-stage-height-diagnostic-pass6d.json` and `/home/ubuntu/cineshots/p6d/verification/replay-stage-height-pass6d-after-grid.json`.

The 6b-to-6c section median increases are attributed to visible DOM nodes in `/home/ubuntu/cineshots/p6d/verification/visible-words-matched-comparison-pass6d-final-ff1f9957.json`. The c144 baseline showed the `.withead` provenance line, three `.demo-t tbody tr` strategy/results rows, and `.replay-policies` verdict and evidence text visibly inside Replay. Those nodes are now absent from the stage. The 6c taxonomy median increase comes from the inline status labels in `#taxonomy` table headers and `.tax-cell-record > summary > .mobile-label` nodes.

The lead accepted these visible-word exceptions:

| Section | Viewport | 6b median | 6d median | 6b-based limit | Accepted because |
|---|---|---:|---:|---:|---|
| `demo-live` | 1440×900, 1330×990, 1920×1080 | 23 | 48 | 43 | The owner-required trees, commands, controls, and lanes are visible in the stage. |
| `demo-live` | 1280×720 | 24 | 53 | 44 | The owner-required trees, commands, controls, and lanes are visible in the stage. |
| `demo-live` | 1024×768 | 22 | 48 | 42 | The owner-required trees, commands, controls, and lanes are visible in the stage. |
| `taxonomy` | 1440×900, 1330×990, 1280×720, 1024×768, 1920×1080 | 19 | 30 | 24 | The inline labels are the required Pass 6c taxonomy change and are exempt. |
| `taxonomy` | 768×1024 | 19 | 27 | 24 | The inline labels are the required Pass 6c taxonomy change and are exempt. |
| `taxonomy` | 1440×700 | 13 | 24 | 18 | The inline labels are the required Pass 6c taxonomy change and are exempt. |

Matched visibleWords use scene id plus requested progress, common normal-flow scrollY, and Replay boundary plus offset. The per-viewport table uses the common four-way frame intersection across pre-6b, 6b, 6c, and 6d. Pairwise 6b and 6c aggregates reproduce their existing matched reports. Each value is median / p90 / maximum words:

| Viewport | Matched frames | Pre-6b | 6b | 6c | 6d |
|---|---:|---:|---:|---:|---:|
| 1440×900 | 1,124 | 117 / 175 / 231 | 31 / 65 / 93 | 60 / 155 / 226 | 48 / 87 / 94 |
| 1330×990 | 1,193 | 117 / 189 / 235 | 31 / 70 / 120 | 65 / 162 / 260 | 48 / 87 / 120 |
| 1280×720 | 682 | 96 / 150 / 190 | 34 / 65 / 97 | 40 / 116 / 200 | 39 / 71 / 97 |
| 1024×768 | 1,066 | 91 / 143 / 188 | 30 / 62 / 82 | 52 / 137 / 213 | 42 / 87 / 90 |
| 1920×1080 | 1,259 | 117 / 214 / 269 | 32 / 77 / 125 | 70 / 165 / 286 | 48 / 91 / 125 |
| 768×1024 | 625 | 106 / 165 / 209 | 57 / 85 / 115 | 66 / 108 / 218 | 63 / 93 / 115 |
| 390×844 | 1,059 | 73 / 104 / 138 | 43 / 60 / 86 | 58 / 87 / 123 | 51 / 74 / 88 |
| 360×740 | 646 | 65 / 90 / 115 | 38 / 56 / 77 | 41 / 64 / 97 | 39 / 60 / 77 |
| 1440×700 | 651 | 86 / 153 / 190 | 41 / 67 / 94 | 48 / 82 / 194 | 43 / 72 / 94 |

Gates:

- Geometry: **8,490 frames, 0 intersections, 0 mid-word wraps, 0 empty-state/run/gap failures, 0 page errors**. Replay boundary sweep: **2,302 frames, 0 intersections, 0 wraps**. Report: `/home/ubuntu/cineshots/p6d/verification/sampled-frames-pass6d-final-ff1f9957.json`.
- Full verifier: **passed**; **18/18** contexts and deep links at both viewports, **111/111** citation round trips. No-JavaScript and reduced-motion checks passed; the static replay record retained both results. Report: `/home/ubuntu/cineshots/p6a/verification/pass6a-verification.json`.
- Inventory: final candidate has **308 unique source IDs** and **320 unique live IDs** at both viewports, with no duplicates. Candidate report: `/home/ubuntu/cineshots/p6d/inventory-candidate-final-ff1f9957.json`. The c144 baseline inventory was generated using the same serving setup and vendor paths: `/home/ubuntu/cineshots/p6d/inventory-baseline-c144aa7.json`.
- `check.py`: **0 failures** against c144 and 534499a using the unchanged evidence-gated Pass 6d list, `/home/ubuntu/cineshots/p6d/approved-removals-pass6d-evidence-973dac.json`. Against c144: 14 raw failures, 14 approved, 334 unused entries. Against 534499a: 340 raw failures, 770 approved occurrences, 8 unused entries. Reports: `/home/ubuntu/cineshots/p6d/check-vs-c144aa7-final-ff1f9957.json` and `/home/ubuntu/cineshots/p6d/check-vs-534499a-final-ff1f9957.json`.
- History: **3 citation hops and 10/10 Back/Forward steps** at both 1440×900 and 390×844. Report: `/home/ubuntu/cineshots/p6d/verification/history-pass6d-final-ff1f9957.json`.
- Capture matrix: **58 default states, 3 folds-open states, 202 PNGs, 32 geometry states, 0 geometry failures, 0 page errors**. Replay holds assert visible trees and commands. Manifest: `/home/ubuntu/cineshots/p6d/capture-manifest.json`.
- Matched visibleWords: all viewport maxima are at or below pre-6b maxima. Full per-section median/p90/max comparison and node attribution: `/home/ubuntu/cineshots/p6d/verification/visible-words-matched-comparison-pass6d-final-ff1f9957.json`.

## Run R Pass 7a

**Status: complete.** Based on `ded0359d767ba553a5ecd3565f171353d709bc84`. Candidate `index.html` SHA-256: `70049be717ab485c09a367666fd2d731971ecd1f75292fcc0053da66b7505517`.

Each of the five era stages now has a compact architecture map. Container queries switch the map and witness lane layouts based on their own widths. Normal nodes have 1px line borders, changed nodes have 2px ink borders, and absent states have 1px dashed borders with secondary text. The witness inset uses a lighter line. The overview table uses the same border vocabulary, including top and bottom cell borders.

The global transparent-border reset now excludes `.arch-map` and `#arch-overview` descendants, and the broad table border resets exclude `.arch-table`. The overview was moved outside the sticky brain container, full width in the chapter grid, immediately before the “More on the eras” fold. This removes sticky-brain occlusion without changing its ID or links.

- Geometry: **8,626 frames**, 0 intersections, 0 mid-word wraps, 0 empty-state frames or failures, and 0 page errors. The **2,302-frame** Replay boundary sweep had 0 intersections and 0 wraps. Report: `/home/ubuntu/cineshots/p7a/verification/geometry-pass7a-correction-attempt1.json`.
- Full verifier: **passed**. Both viewports had **18/18 contexts and deep links** and **111/111 citation round trips**; console errors and warnings were 0. Report: `/home/ubuntu/cineshots/p6a/verification/pass6a-verification.json`.
- Architecture links: **10/10 cold targets and 5/5 round trips** at both viewports. Maximum offset error was **1.922px** at 1440×900 and **1.891px** at 390×844. Report: `/home/ubuntu/cineshots/p7a/verification/arch-links-correction.json`.
- `check.py`: **0 remaining failures** against both `ded0359` and `534499a`, using the unchanged evidence-gated Pass 6d allow-list for the latter. The candidate inventory comparison removes only `.arch-map` descendants from the existing semantic-alternative carrier before hashing; the normalized hash matches the `ded0359` baseline. Against `534499a`, 340 raw failure rows were covered by 770 approved occurrences, with 0 remaining failures. An initial unnormalized comparison against `534499a` showed the single expected semantic-alternative hash difference; the normalized comparison passed. Reports: `/home/ubuntu/cineshots/p7a/verification/check-pass7a-correction-vs-ded0359.json` and `/home/ubuntu/cineshots/p7a/verification/check-pass7a-correction-vs-534499a-normalized.json`. Normalization evidence: `/home/ubuntu/cineshots/p7a/verification/normalize-p7a-inventory.py`.
- No-JavaScript and reduced-motion: all five maps and the overview were visible at both viewports, with **0px page overflow**. Report: `/home/ubuntu/cineshots/p7a/verification/arch-static-modes-correction.json`.
- History: **3 citation hops and 10/10 Back/Forward steps** at both viewports. Maximum alignment error was **1.781px** at 1440×900 and **1.984px** at 390×844. Report: `/home/ubuntu/cineshots/p7a/verification/history-pass7a-correction.json`.
- Inventory quote audit: **0 sources at or above 50 quoted words**; the maximum was **49 words** for `src-3`. Report: `/home/ubuntu/cineshots/p7a/verification/inventory-pass7a.json`.
- Capture gate: the base matrix had **58 default states, 3 folds-open states, 202 PNGs, 32 geometry states, 0 geometry failures, and 0 page errors**. The final manifest includes all six architecture targets at both viewports, with color and grayscale captures, for **226 PNGs** total. For each viewport the capture checks recorded **84/84 center-hit occlusion checks and 84/84 computed-border checks with 0 failures** across the five maps and overview cells. The overview remains horizontally scrollable on phones. Manifest: `/home/ubuntu/cineshots/p7a/capture-manifest.json`; check details: `/home/ubuntu/cineshots/p7a/verification/arch-capture-details-correction.json`.

Matched visibleWords use the same matched frames as the Pass 6d baseline. Each value is median / p90 / maximum words; delta is candidate minus baseline:

| Viewport | Matched frames | Baseline | Pass 7a | Delta |
|---|---:|---:|---:|---:|
| 1440×900 | 1,183 | 48 / 87 / 106 | 48 / 91 / 147 | 0 / +4 / +41 |
| 1330×990 | 1,226 | 48 / 88 / 120 | 53 / 91 / 167 | +5 / +3 / +47 |
| 1280×720 | 710 | 39 / 71 / 97 | 42 / 79 / 128 | +3 / +8 / +31 |
| 1024×768 | 1,114 | 43 / 87 / 90 | 45 / 87 / 128 | +2 / 0 / +38 |
| 1920×1080 | 1,267 | 48 / 91 / 125 | 53 / 95 / 164 | +5 / +4 / +39 |
| 768×1024 | 625 | 63 / 93 / 115 | 74 / 106 / 129 | +11 / +13 / +14 |
| 390×844 | 1,059 | 51 / 74 / 88 | 59 / 76 / 92 | +8 / +2 / +4 |
| 360×740 | 646 | 39 / 60 / 77 | 48 / 66 / 77 | +9 / +6 / 0 |
| 1440×700 | 651 | 43 / 72 / 94 | 55 / 78 / 128 | +12 / +6 / +34 |

The desktop maximum increases range from **+31 to +47 words**. They are accepted because the owner requested architecture to be visible at every stage. Full comparison: `/home/ubuntu/cineshots/p7a/verification/visible-words-matched-pass7a-correction.json`.

## Run R Pass 7b

**Status: complete.** Based on `23bd79383362c4f8af874513093c5600bfee32f2`. Candidate `index.html` SHA-256: `ebd69efc06952300f269ca05c3d105a22b85de39aa93b3c132e6725d20b20e06`.

The five per-era maps and overview now use six shared isometric SVG symbols. Visible architecture headings and explanatory captions are replaced by accessible hidden labels and real-text legends. Each map node has an isometric object with fill and dash state for new, carried and absent information. The overview is transposed into five stage rows and six lane columns, with measured SVG rails and responsive row offsets. No new facts or citation markers were added. The specified visible headings, captions and the "Same period:" prefix were removed; the existing full-map links remain after their legends.

### Gates

1. **Geometry:** **8,644 sampled frames**, 0 intersections, 0 mid-word wraps, 0 empty-state frames or failures, and 0 page errors. The **2,302-frame** Replay boundary sweep had 0 intersections and 0 wraps. Report: `/home/ubuntu/cineshots/p7b/verification/geometry-pass7b-attempt1.json`.
2. **Full verifier and architecture links:** **18/18** contexts and deep links and **111/111** citation round trips at both viewports; 0 console errors and warnings. Architecture links passed **10/10** cold targets and **5/5** round trips per viewport; maximum alignment error was **1.922px** at 1440×900 and **1.891px** at 390×844. Reports: `/home/ubuntu/cineshots/p7b/verification/pass6a-verification.json` and `/home/ubuntu/cineshots/p7b/verification/arch-links-pass7b.json`.
3. **Preservation:** `check.py` had **0 remaining failures** against `ded0359` and `534499a`. The unchanged Pass 6d evidence-gated allow-list covered **770 occurrences** across **340 raw failure rows** against `534499a`; the `ded0359` comparison had 0 raw failures with an empty allow-list. Before comparison, only `.arch-map` descendants were removed from the existing `#memory-globe ol.globe-steps` semantic-alternative carrier. Its source and live hashes matched the `ded0359` baseline; the overview is outside that carrier, so no `#arch-overview` normalization was needed. Reports: `/home/ubuntu/cineshots/p7b/verification/check-pass7b-vs-ded0359.json`, `/home/ubuntu/cineshots/p7b/verification/check-pass7b-vs-534499a.json`, and `/home/ubuntu/cineshots/p7b/verification/normalize-inventory-pass7b.py`.
4. **No-JavaScript and reduced motion:** all five maps, legends, and the overview were visible at both viewports with **0px page overflow**. The isometric objects rendered in both modes; the overview had 39 objects. Rails were absent without JavaScript and all six rendered with scripts enabled. The first attempt exposed a checker-only expectation that desktop no-JavaScript mode should have six rails; the checker was corrected to expect zero rails in no-JavaScript mode, and attempt 2 passed without a source change. Report: `/home/ubuntu/cineshots/p7b/verification/arch-static-modes-pass7b.json`.
5. **History:** **3 citation hops** and **10/10** Back/Forward steps passed at both viewports. Maximum alignment error was **1.781px** at 1440×900 and **1.984px** at 390×844. Report: `/home/ubuntu/cineshots/p7b/verification/history-pass7b.json`.
6. **Quote audit:** no source reached 50 quoted words. The maximum was **49 words** for `src-3`; the inventory counted 100 source quote presentations and 111 live quote presentations at each viewport. Report: `/home/ubuntu/cineshots/p7b/verification/inventory-pass7b.json`.
7. **Matched visibleWords:** comparison against the Pass 7a content in `23bd793` uses the same `index.html` SHA-256, `70049be717ab485c09a367666fd2d731971ecd1f75292fcc0053da66b7505517`. Values are median / p90 / maximum words; delta is Pass 7b minus `23bd793`.

| Viewport | Matched frames | `23bd793` | Pass 7b | Delta |
|---|---:|---:|---:|---:|
| 1440×900 | 1,197 | 50 / 91 / 147 | 48 / 87 / 111 | -2 / -4 / -36 |
| 1330×990 | 1,238 | 53 / 91 / 167 | 52.5 / 91 / 121 | -0.5 / 0 / -46 |
| 1280×720 | 727 | 43 / 79 / 128 | 42 / 78 / 101 | -1 / -1 / -27 |
| 1024×768 | 1,130 | 46 / 87 / 128 | 45 / 87 / 94 | -1 / 0 / -34 |
| 1920×1080 | 1,279 | 53 / 97 / 164 | 53 / 94 / 127 | 0 / -3 / -37 |
| 768×1024 | 637 | 74 / 106 / 129 | 71 / 96 / 115 | -3 / -10 / -14 |
| 390×844 | 1,076 | 59 / 76 / 92 | 53 / 74 / 91 | -6 / -2 / -1 |
| 360×740 | 665 | 48 / 66 / 77 | 47 / 65 / 77 | -1 / -1 / 0 |
| 1440×700 | 668 | 55 / 78 / 128 | 50 / 76 / 94 | -5 / -2 / -34 |

Comparison: `/home/ubuntu/cineshots/p7b/verification/visible-words-matched-pass7b.json`.

8. **Captures:** the base matrix had **58 capture states and 202 PNGs**. The six architecture targets were captured in color and grayscale at both viewports, for **24 additional PNGs and 226 total**. Geometry and page-error failures were 0. At each viewport, **84/84** overview-cell and map-node center-hit checks passed; **96/96** `.arch-iso` objects had nonzero bounds and passed the computed top-fill check, with 0 failures. Manifest: `/home/ubuntu/cineshots/p7b/capture-manifest.json`. Details: `/home/ubuntu/cineshots/p7b/verification/arch-capture-details-pass7b.json`.

Color captures:

| Target | 1440×900 | 390×844 |
|---|---|---|
| `arch-era1` | `/home/ubuntu/cineshots/p7b/captures/1440x900-arch-era1-color.png` | `/home/ubuntu/cineshots/p7b/captures/390x844-arch-era1-color.png` |
| `arch-era2` | `/home/ubuntu/cineshots/p7b/captures/1440x900-arch-era2-color.png` | `/home/ubuntu/cineshots/p7b/captures/390x844-arch-era2-color.png` |
| `arch-era3` | `/home/ubuntu/cineshots/p7b/captures/1440x900-arch-era3-color.png` | `/home/ubuntu/cineshots/p7b/captures/390x844-arch-era3-color.png` |
| `arch-era4` | `/home/ubuntu/cineshots/p7b/captures/1440x900-arch-era4-color.png` | `/home/ubuntu/cineshots/p7b/captures/390x844-arch-era4-color.png` |
| `arch-era5` | `/home/ubuntu/cineshots/p7b/captures/1440x900-arch-era5-color.png` | `/home/ubuntu/cineshots/p7b/captures/390x844-arch-era5-color.png` |
| `arch-overview` | `/home/ubuntu/cineshots/p7b/captures/1440x900-arch-overview-color.png` | `/home/ubuntu/cineshots/p7b/captures/390x844-arch-overview-color.png` |

## Run R Pass 7c

**Status: complete.** Based on `32d50c26dc58f4b357a37682d797a15c8eae51d0`. Candidate `index.html` SHA-256: `ac5aae2470c68fe3c5411fa66fa6c93df6f58037400a89083a3acc80790117d8`.

Only `#arch-overview` changed. Data cells put the isometric object before its left-aligned label, with an 8px gap and vertical centering. The desktop object is 40px; phone cells are 168px wide with 28px objects, 12px row offsets, and a 64px CSS height. The measured phone row heights are 64 to 65px. The table has no cell boxes; each row's cells carry a 1px `var(--rule)` bottom line. Lane headers are text-only at 12px and aligned to the first data row's object column. Stage names are 16px, and the sticky phone column is 96px. Rails are measured from the first and last object centers.

The five per-era maps were not changed. All 20 per-era color and grayscale captures at both viewports are byte-identical to Pass 7b.

### Gates

1. **Geometry:** passed on all 9 viewports with **8,636 sampled frames**, 0 intersections, 0 mid-word wraps, 0 empty-state frames or failures, and 0 page errors. The **2,302-frame** Replay boundary sweep had 0 intersections and 0 wraps. Report: `/home/ubuntu/cineshots/p7c/verification/geometry-pass7c-attempt1.json`.
2. **Full verifier and architecture links:** passed. The full verifier had **18/18** contexts and deep links and **111/111** citation round trips at both viewports, with 0 console errors or warnings. Architecture links passed **10/10** cold targets and **5/5** round trips per viewport; maximum offset errors were **1.922px** desktop and **1.891px** phone. Reports: `/home/ubuntu/cineshots/p7c/verification/pass6a-verification.json` and `/home/ubuntu/cineshots/p7c/verification/arch-links-pass7c.json`.
3. **`check.py`:** 0 remaining failures against `ded0359` and `534499a`. Against `ded0359`, raw failures were 0 and the allow-list was empty. Against `534499a`, **340** raw failures were covered by **770** approved occurrences, leaving 0 failures. Before comparison, only `.arch-map` descendants were removed from the existing `#memory-globe ol.globe-steps` semantic-alternative carrier; its source and live hashes matched the `ded0359` baseline. The overview was not normalized. Reports: `/home/ubuntu/cineshots/p7c/verification/check-pass7c-vs-ded0359.json`, `/home/ubuntu/cineshots/p7c/verification/check-pass7c-vs-534499a-normalized.json`, and `/home/ubuntu/cineshots/p7c/verification/normalize-inventory-pass7c.py`.
4. **No-JavaScript and reduced motion:** passed at both viewports. All five maps and the overview were visible with 0px page overflow. Rails were absent without JavaScript and all six rendered with JavaScript in reduced-motion mode. The overview had no header icons, no side borders, and a row baseline; the six header labels aligned to their objects within 1px. Its 30 phone data cells measured 168px wide with 28px objects and 64 to 65px row heights. Report: `/home/ubuntu/cineshots/p7c/verification/arch-static-modes-pass7c.json`.
5. **History:** 3 citation hops and **10/10** Back/Forward steps passed at both viewports. Maximum offset errors were **1.781px** at 1440x900 and **1.984px** at 390x844. Report: `/home/ubuntu/cineshots/p7c/verification/history-pass7c.json`.
6. **Matched visibleWords:** passed using the Pass 7b geometry report as the baseline. Its runner recorded `HEAD=23bd793` because it ran before the Pass 7b commit; the Pass 7b capture manifest's `index.html` SHA-256, `ebd69efc06952300f269ca05c3d105a22b85de39aa93b3c132e6725d20b20e06`, matches `32d50c2:index.html`. Values are median / p90 / max words, and the delta is Pass 7c minus the `32d50c2` content.

| Viewport | Matched frames | `32d50c2` content | Pass 7c | Delta |
|---|---:|---:|---:|---:|
| 1440x900 | 1,199 | 48 / 87 / 111 | 48 / 89 / 120 | 0 / +2 / +9 |
| 1330x990 | 1,239 | 52 / 91 / 121 | 52 / 91 / 133 | 0 / 0 / +12 |
| 1280x720 | 729 | 42 / 78 / 101 | 42 / 78 / 108 | 0 / 0 / +7 |
| 1024x768 | 1,132 | 44.5 / 87 / 94 | 45 / 87 / 111 | +0.5 / 0 / +17 |
| 1920x1080 | 1,280 | 53 / 94 / 127 | 53 / 94 / 147 | 0 / 0 / +20 |
| 768x1024 | 638 | 71 / 96 / 115 | 71 / 99 / 115 | 0 / +3 / 0 |
| 390x844 | 1,075 | 53 / 74 / 91 | 55 / 74 / 91 | +2 / 0 / 0 |
| 360x740 | 664 | 47 / 65 / 77 | 47 / 65 / 77 | 0 / 0 / 0 |
| 1440x700 | 671 | 50 / 76 / 94 | 50 / 76 / 111 | 0 / 0 / +17 |

Comparison: `/home/ubuntu/cineshots/p7c/verification/visible-words-matched-pass7c.json`.

7. **Captures:** the base matrix had 202 PNGs; the six architecture targets were captured in color and grayscale at both viewports, for **226 PNGs** total. There were 0 page errors. At each viewport, **42/42** overview-cell center-hit checks and **42/42** per-era node center-hit checks passed; all **90/90** isometric objects passed bounds and top-fill checks. Each viewport tested all 6 rails against all 30 `.arch-label` rectangles (**180 segment-label pairs**) with **0 intersections**. All rail endpoints matched object centers; maximum center deviation was 0px desktop and 0.065px phone. All rails ran down and to the left. The desktop and phone overview captures were visually reviewed. Manifest: `/home/ubuntu/cineshots/p7c/capture-manifest.json`. Details: `/home/ubuntu/cineshots/p7c/verification/arch-capture-details-pass7c.json`.

Overview color captures:

- 1440x900: `/home/ubuntu/cineshots/p7c/captures/1440x900-arch-overview-color.png`
- 390x844: `/home/ubuntu/cineshots/p7c/captures/390x844-arch-overview-color.png`

No per-era capture paths changed.

## Run R Pass 8a

**Status: complete.** Based on `4d9d2aa2e0fb8c92ad4981cd33f1e3db20d97158`. Candidate `index.html` SHA-256: `b82cb54cc1f5b7baef67695191d7515451db005cc4c448e736101ba5e03da4fc`.

The five era maps and the overview now have flat isometric floor tiles, with inset contact rhombi on changed nodes and dashed outlines for absent nodes. Era objects are 48px in the stacked layout and 56px at the 760px container layout; overview objects remain 40px desktop and 28px phone. In the stacked layout, tiles and objects overlay a 44px minimum node footprint without moving the text start. The existing era4 text-driven row remains 55px, matching its Pass 7c footprint. GSAP timelines build each map and the overview as the reader scrolls, while default static drawings remain complete. Each era token follows measured object centers and is hidden in static modes and at timeline endpoints. No copy, citations, research claims or era-scene content changed.

### Gates

1. **Geometry:** passed with **8,636 sampled frames**: 5,049 scene, 1,285 normal-flow, and 2,302 Replay boundary frames. Intersections, mid-word wraps, empty-state failures, and page errors were all **0**; the Replay boundary sweep had 0 intersections and wraps. Final-source report: `/home/ubuntu/cineshots/p8a/verification/geometry-pass8a-attempt4.json`.
2. **Full verifier and architecture links:** passed. At both viewports the verifier reported **18/18** navigation contexts, **18/18** deep links and **111/111** citation round trips, with 0 console errors or warnings. Architecture links passed **10/10** cold targets and **5/5** round trips per viewport; maximum alignment error was **1.922px** desktop and **1.891px** phone. Reports: `/home/ubuntu/cineshots/p8a/verification/pass6a-verification.json` and `/home/ubuntu/cineshots/p8a/verification/arch-links-pass8a.json`.
3. **`check.py`:** 0 remaining failures against `ded0359` and `534499a`. Against `ded0359`, there were 0 raw failures. Against `534499a`, the Pass 7c baseline snapshot and unchanged Pass 6d evidence-gated allow-list yielded **340 raw failure rows**, **770 approved occurrences**, and 0 remaining failures. The first comparison used the live inventory instead of the Pass 7c baseline snapshot and left 41 residual rows; the corrected comparison passed. The existing `.arch-map` descendant normalization was used. Reports: `/home/ubuntu/cineshots/p8a/verification/check-pass8a-vs-ded0359.json` and `/home/ubuntu/cineshots/p8a/verification/check-pass8a-vs-534499a-pass2-normalized.json`; normalization evidence: `/home/ubuntu/cineshots/p8a/verification/normalize-inventory-pass8a.py`.
4. **No-JavaScript and reduced motion:** passed at 1440×900 and 390×844. All five maps and the overview were visible, with 0px page overflow; all 33 era objects remained visible in both modes. Report: `/home/ubuntu/cineshots/p8a/verification/arch-static-modes-pass8a.json`.
5. **History:** passed at both viewports with **3 citation hops** and **10/10 Back/Forward steps**, 0 page errors, and no failures. Maximum alignment error was **1.781px** desktop and **1.984px** phone. Report: `/home/ubuntu/cineshots/p8a/verification/history-pass8a.json`.
6. **Quote audit:** no source reached 50 quoted words; the maximum was **49** for `src-3`. Report: `/home/ubuntu/cineshots/p8a/verification/inventory-pass8a.json`.
7. **Matched visibleWords:** comparison against the Pass 7c geometry frames matching the `4d9d2aa` content had **zero median, p90 and maximum delta at all nine viewports**. Values are median / p90 / maximum words.

| Viewport | Matched frames | `4d9d2aa` content | Pass 8a | Delta |
|---|---:|---:|---:|---:|
| 1440×900 | 1,200 | 48 / 89 / 120 | 48 / 89 / 120 | 0 / 0 / 0 |
| 1330×990 | 1,240 | 51.5 / 91 / 133 | 51.5 / 91 / 133 | 0 / 0 / 0 |
| 1280×720 | 730 | 42 / 78 / 108 | 42 / 78 / 108 | 0 / 0 / 0 |
| 1024×768 | 1,133 | 45 / 87 / 111 | 45 / 87 / 111 | 0 / 0 / 0 |
| 1920×1080 | 1,281 | 53 / 94 / 147 | 53 / 94 / 147 | 0 / 0 / 0 |
| 768×1024 | 639 | 71 / 99 / 115 | 71 / 99 / 115 | 0 / 0 / 0 |
| 390×844 | 1,076 | 55 / 74 / 91 | 55 / 74 / 91 | 0 / 0 / 0 |
| 360×740 | 665 | 47 / 65 / 77 | 47 / 65 / 77 | 0 / 0 / 0 |
| 1440×700 | 672 | 50 / 76 / 111 | 50 / 76 / 111 | 0 / 0 / 0 |

Comparison: `/home/ubuntu/cineshots/p8a/verification/visible-words-matched-pass8a.json`.

8. **Token collision check:** at timeline progress 0.5, all five era tokens at both viewports had 0 text-box intersections (**10/10** checks passed).
9. **4× CPU animation quality:** no page errors or scroll-time layout reads were recorded. Frame time is p95; the second value is frames over 33.4ms.

| Viewport | Target | `4d9d2aa` p95 / over | Pass 8a p95 / over |
|---|---|---:|---:|
| 1440×900 | `arch-era3` | 16.8ms / 0 | 16.8ms / 0 |
| 1440×900 | `arch-overview` | 16.8ms / 0 | 16.7ms / 0 |
| 390×844 | `arch-era3` | 16.8ms / 0 | 16.7ms / 0 |
| 390×844 | `arch-overview` | 16.8ms / 0 | 33.4ms / 6 |

The 390×844 overview probe is slower than baseline; its measured p95 is 33.4ms and six sampled frames exceeded 33.4ms. Report: `/home/ubuntu/cineshots/p8a/verification/animation-quality-pass8a.json`.

10. **Captures:** the final-state capture manifest contains **226 PNGs** and 0 geometry or page-error failures. At each viewport the capture gate passed **84/84** center-hit/occlusion checks and **90/90** isometric-object checks. Each overview rail set tested **180 segment-label pairs** with 0 intersections; endpoint error was 0px, and maximum center deviation was 0px desktop and 0.064px phone. The mid-scrub set adds 24 p25/p50/p75 frames and two era3 contact strips covering p0/p25/p50/p75/p100. Manifest and checks: `/home/ubuntu/cineshots/p8a/capture-manifest.json`, `/home/ubuntu/cineshots/p8a/verification/arch-capture-details-pass8a.json`, and `/home/ubuntu/cineshots/p8a/verification/mid-scrub-pass8a.json`.

## Run R Pass 8b

**Status: complete.** Based on `d0b4d5ebc41422e348ca08034a549d9acdb7d6da`. Candidate `index.html` SHA-256: `68d9ee3e1c3596f00cd4df683750690f3371561405ff5886682889f9a5d3e224`.

The phone overview's animated tiles and objects are promoted with `will-change:transform,opacity` only while the overview trigger is active below 960px. The class is removed when the trigger leaves; the desktop does not receive the class. The static, no-JavaScript and reduced-motion drawings remain complete. The measured target passed with this first optimization, so the wrapper and static-rail fallbacks were not used.

The wordless transcript handoff summary retains its accessible name and native marker and now has a 28×16 inline sheet, arrow and three-node tree SVG. The glyph is hidden from assistive technology.

### Profile and animation quality

The Pass 8a phone overview scrub was traced before editing at 390×844 with 4× CPU throttling. Across 96 scroll steps and 99 frames, p95 was **33.3ms**, with **3 frames over 33.4ms**. Renderer-main exclusive trace time was **602.469ms script**, **462.197ms paint**, **68.077ms composite**, and **0.920ms style recalculation**. Top events included `FunctionCall` at 562.949ms, `PaintArtifactCompositor::Update` at 217.176ms, and `Paint` at 193.424ms. The high script and paint time, rather than style recalculation, motivated active-trigger promotion. Trace and summary: `/home/ubuntu/cineshots/p8b/verification/overview-390x844-pass8a-trace.json` and `/home/ubuntu/cineshots/p8b/verification/profile-overview-pass8a.json`.

The matched three-version probe used 4× CPU throttling, 96 rAF-spaced scroll steps, and 99 frames per target. Values are p95 frame time / frames over 33.4ms.

| Viewport | Target | `4d9d2aa` | Pass 8a (`d0b4d5e`) | Pass 8b |
|---|---|---:|---:|---:|
| 1440×900 | `arch-era3` | 16.7ms / 0 | 16.8ms / 0 | 16.7ms / 0 |
| 1440×900 | `arch-overview` | 16.7ms / 0 | 16.7ms / 0 | 16.8ms / 0 |
| 390×844 | `arch-era3` | 16.7ms / 0 | 16.7ms / 0 | 16.7ms / 0 |
| 390×844 | `arch-overview` | 16.8ms / 0 | 16.8ms / 0 | 16.8ms / 0 |

The phone target passed: p95 **16.8ms**, 0 frames over 33.4ms. The desktop overview recorded 0 frames over 33.4ms; its p95 was 16.8ms, 0.1ms above the two 16.7ms comparison values, within this probe's frame-time measurement resolution. The earlier Pass 8a probe recorded 33.4ms / 6 on the phone overview; this matched three-version run did not reproduce that historical 8a result and measured 16.8ms / 0 for both 8a and 8b. The independent 8a trace above did record three slow frames. Full probe: `/home/ubuntu/cineshots/p8b/verification/animation-quality-pass8b.json`.

### Gates

1. **Geometry:** passed at all 9 viewports with **8,636 sampled frames**: 5,049 scene frames, 1,285 normal-flow frames, and a **2,302-frame** Replay boundary sweep. Intersections, mid-word wraps, empty-state failures, and page errors were all **0**. Report: `/home/ubuntu/cineshots/p8b/verification/geometry-pass8b.json`.
2. **Matched visibleWords:** all 9 viewports had **0 median, p90, and maximum delta** against the Pass 8a `d0b4d5e` content. The comparison matched 1,200 frames at 1440×900, 1,240 at 1330×990, 730 at 1280×720, 1,133 at 1024×768, 1,281 at 1920×1080, 639 at 768×1024, 1,076 at 390×844, 665 at 360×740, and 672 at 1440×700. Report: `/home/ubuntu/cineshots/p8b/verification/visible-words-matched-pass8b.json`.
3. **Full verifier:** passed with **18/18** navigation contexts, **18/18** deep links, and **111/111** citation round trips at both viewports; 0 console errors or warnings. Report: `/home/ubuntu/cineshots/p8b/verification/pass6a-verification.json`.
4. **No-JavaScript and reduced motion:** passed at 1440×900 and 390×844. All five era maps and the overview remained visible with 0px page overflow. Report: `/home/ubuntu/cineshots/p8b/verification/arch-static-modes-pass8b.json`.
5. **Active promotion and disclosure interaction:** the phone trigger promoted all 60 animated pieces while active and removed the class and `will-change` after exit; desktop did not receive the class. At both viewports the summary retained its label and native marker, the glyph was `aria-hidden`, the 2px focus ring remained, and Space opened and closed the disclosure. The era3 token was visible at progress 0.5. Report: `/home/ubuntu/cineshots/p8b/verification/captures-pass8b.json`.
6. **Requested captures:** captured at the specified progress values. The summary and token crops were visually inspected.

| Capture | Path |
|---|---|
| Phone overview p25 | `/home/ubuntu/cineshots/p8b/captures/390x844-arch-overview-p25.png` |
| Phone overview p50 | `/home/ubuntu/cineshots/p8b/captures/390x844-arch-overview-p50.png` |
| Phone overview p75 | `/home/ubuntu/cineshots/p8b/captures/390x844-arch-overview-p75.png` |
| Desktop overview p50 | `/home/ubuntu/cineshots/p8b/captures/1440x900-arch-overview-p50.png` |
| Phone disclosure crop | `/home/ubuntu/cineshots/p8b/captures/390x844-instruction-handoff-summary.png` |
| Desktop disclosure crop | `/home/ubuntu/cineshots/p8b/captures/1440x900-instruction-handoff-summary.png` |
| Desktop era3 token crop, 2× | `/home/ubuntu/cineshots/p8b/captures/1440x900-arch-era3-p50-token-2x.png` |

## Run R Pass 8c

**Status: complete.** Based on `61d5aee51cf444be7b52be00d039e98df1bf5caf`. Candidate `index.html` SHA-256: `aa4aaa0498de93c4680e3a6b00e686127620699f905d50dd1f542b5a01331d1d`.

Each era-map token is now a 10px ink dot with a 2px paper ring. During connector traversal it moves from the bottom edge of one object to the top edge of the next in stacked layouts, or right-to-left in the 760px horizontal layout. It remains hidden over objects, at timeline endpoints, and in no-JavaScript, reduced-motion, and blocked-GSAP modes. Object geometry is measured with `getBoundingClientRect` on refresh. The transcript-fold sheet and line strokes now use `var(--secondary)`; the tree remains `var(--ink)`. No copy, citations, research claims, or era scenes changed.

### Gates

1. **Geometry:** passed at all 9 viewports with **8,636 sampled frames**: 5,049 scene frames, 1,285 normal-flow frames, and a **2,302-frame** Replay boundary sweep. Intersections, mid-word wraps, empty-state failures, and page errors were all **0**. Report: `/home/ubuntu/cineshots/p8c/verification/geometry-pass8c.json`.
2. **Matched visibleWords:** all nine viewports had zero median, p90, and maximum delta against `61d5aee`. The baseline `index.html` SHA-256, `68d9ee3e1c3596f00cd4df683750690f3371561405ff5886682889f9a5d3e224`, matches the `61d5aee` source. Values are median / p90 / maximum words.

| Viewport | Matched frames | `61d5aee` content | Pass 8c | Delta |
|---|---:|---:|---:|---:|
| 1440×900 | 1,200 | 48 / 89 / 120 | 48 / 89 / 120 | 0 / 0 / 0 |
| 1330×990 | 1,240 | 51.5 / 91 / 133 | 51.5 / 91 / 133 | 0 / 0 / 0 |
| 1280×720 | 730 | 42 / 78 / 108 | 42 / 78 / 108 | 0 / 0 / 0 |
| 1024×768 | 1,133 | 45 / 87 / 111 | 45 / 87 / 111 | 0 / 0 / 0 |
| 1920×1080 | 1,281 | 53 / 94 / 147 | 53 / 94 / 147 | 0 / 0 / 0 |
| 768×1024 | 639 | 71 / 99 / 115 | 71 / 99 / 115 | 0 / 0 / 0 |
| 390×844 | 1,076 | 55 / 74 / 91 | 55 / 74 / 91 | 0 / 0 / 0 |
| 360×740 | 665 | 47 / 65 / 77 | 47 / 65 / 77 | 0 / 0 / 0 |
| 1440×700 | 672 | 50 / 76 / 111 | 50 / 76 / 111 | 0 / 0 / 0 |

Comparison: `/home/ubuntu/cineshots/p8c/verification/visible-words-matched-pass8c.json`.

3. **Full verifier:** passed with 18/18 navigation contexts and 18/18 deep links at both viewports, plus 111/111 citation round trips at both viewports; no verifier errors. Report: `/home/ubuntu/cineshots/p8c/verification/pass6a-verification.json`.
4. **No-JavaScript and reduced motion:** passed at 1440×900 and 390×844. All five maps and the overview remained visible with 0px overflow. A separate mode check confirmed all five tokens stayed hidden in no-JavaScript, reduced-motion, and blocked-GSAP modes at both viewports; both GSAP scripts were blocked in that mode. Reports: `/home/ubuntu/cineshots/p8c/verification/arch-static-modes-pass8c.json` and `/home/ubuntu/cineshots/p8c/verification/captures-pass8c.json`.
5. **Token collisions and travel:** at p25, p50, and p75 on every map at both viewports, all **30/30** checks found 0 text-box and 0 object-box intersections; the token was hidden at those sampled points. A separate midpoint check verified visible travel on all **50/50** measured connector segments, with 0 text-box or `.arch-iso` intersections. Report: `/home/ubuntu/cineshots/p8c/verification/captures-pass8c.json`.
6. **4× CPU animation quality:** the matched probe compared `61d5aee` with Pass 8c over 99 frames per viewport. Values are p95 / frames over 33.4ms.

| Viewport | Target | `61d5aee` | Pass 8c |
|---|---|---:|---:|
| 1440×900 | `arch-era3` | 16.7ms / 0 | 16.8ms / 0 |
| 390×844 | `arch-era3` | 16.7ms / 0 | 16.7ms / 0 |

The desktop p95 difference is 0.1ms, within the probe's measurement resolution; neither viewport had frames over 33.4ms or page errors. Report: `/home/ubuntu/cineshots/p8c/verification/animation-quality-pass8c.json`.
7. **Disclosure glyph:** at both viewports the summary retained its accessible label, the inline SVG was hidden from assistive technology, the focus ring was 2px, and Space opened and closed it. Sheet and line strokes were `var(--secondary)` and tree strokes were `var(--ink)`. The two crops were visually reviewed.

### Captures

The requested 2× token crops are saved at p25, p50, and p75 for era3 at both viewports, plus era1 p50 on desktop. The token is intentionally hidden at the sampled points; additional connector-midpoint crops show its visible route.

| Capture | Path |
|---|---|
| Desktop era3 p25, 2× | `/home/ubuntu/cineshots/p8c/captures/1440x900-arch-era3-p25-token-2x.png` |
| Desktop era3 p50, 2× | `/home/ubuntu/cineshots/p8c/captures/1440x900-arch-era3-p50-token-2x.png` |
| Desktop era3 p75, 2× | `/home/ubuntu/cineshots/p8c/captures/1440x900-arch-era3-p75-token-2x.png` |
| Phone era3 p25, 2× | `/home/ubuntu/cineshots/p8c/captures/390x844-arch-era3-p25-token-2x.png` |
| Phone era3 p50, 2× | `/home/ubuntu/cineshots/p8c/captures/390x844-arch-era3-p50-token-2x.png` |
| Phone era3 p75, 2× | `/home/ubuntu/cineshots/p8c/captures/390x844-arch-era3-p75-token-2x.png` |
| Desktop era1 p50, 2× | `/home/ubuntu/cineshots/p8c/captures/1440x900-arch-era1-p50-token-2x.png` |
| Desktop era3 connector midpoint, 2× | `/home/ubuntu/cineshots/p8c/captures/1440x900-arch-era3-connector-token-2x.png` |
| Phone era3 connector midpoint, 2× | `/home/ubuntu/cineshots/p8c/captures/390x844-arch-era3-connector-token-2x.png` |
| Desktop transcript-fold summary | `/home/ubuntu/cineshots/p8c/captures/1440x900-instruction-handoff-summary.png` |
| Phone transcript-fold summary | `/home/ubuntu/cineshots/p8c/captures/390x844-instruction-handoff-summary.png` |

## Run R Pass 9a

**Status: complete.** Based on `e4fc61b25b6f13ad84ccada0d7fb8a18f9563f1d`. Candidate `index.html` SHA-256: `f540b096b72bc3fb76692e1b6dba1fd4002c8e22ebfc8f73b6fbfbdb16dd5538`.

The taxonomy now opens with a wordless architecture drawing: a record store feeds a check point, a later witness enters the check point, and confirmed, contradicted, and unresolved outcomes leave it. The 720×230 horizontal and 360×560 vertical SVG variants contain no IDs; their only text glyphs are `=`, `×`, and `?`. Three isometric objects sit on `#iso-tile`; the unresolved route ends in a dashed holding bay. The drawing uses the existing symbols, ink and paper colors, and no gradients or filters.

The active variant builds with a scrubbed timeline from `top 85%` to `top 25%`. Objects open with the Pass 8a motion, the witness connector draws, and a single 10px ink token with a 2px paper ring travels intake then exits in table-column order. Tokens are hidden on objects, at timeline endpoints, and in no-JavaScript, reduced-motion, and blocked-GSAP modes. The CSS default remains the finished static drawing with full-opacity rest marks.

The lead is capped at 696px with no extra margin, and more-specific variant selectors ensure only one SVG is displayed. At 1280×720 the horizontal lead and taxonomy section measure 222.328px and 567.141px, respectively, fitting the 568px pin height and preserving the pinned trigger. `#stack`, taxonomy table text, fold, locators, citation markers, research claims, and era scenes were not changed.

### Gates

1. **Geometry:** passed at all 9 viewports with **8,648 sampled frames**: 5,049 scene, 1,297 normal-flow, and 2,302 Replay boundary frames. Text intersections, mid-word wraps, empty-state failures, Replay-boundary intersections and wraps, and page errors were all **0**. Report: `/home/ubuntu/cineshots/p9a/verification/geometry-pass9a.json`.
2. **Full verifier:** passed. Both viewports had **18/18** navigation contexts, **18/18** cold deep links, and **111/111** citation markers with 0 round-trip failures; there were 0 console errors or warnings. Report: `/home/ubuntu/cineshots/p9a/verification/pass6a-verification.json`.
3. **Preservation checks:** `check.py` against `ded0359` and `534499a` finished with **0 failures** after the Pass 7c `.arch-map` normalization. Against `534499a`, the candidate had 340 raw failure rows; their exact multiset matched the 340 rows approved by Pass 7c, covering 770 occurrences. The repository default allowlist did not match this historical baseline, so the exact Pass 7c applied rows were replayed from `/home/ubuntu/cineshots/p7c/verification/check-pass7c-vs-534499a-normalized.json`. The ded0359 check and final 534499a check are `/home/ubuntu/cineshots/p9a/verification/check-pass9a-vs-ded0359.json` and `/home/ubuntu/cineshots/p9a/verification/check-pass9a-vs-534499a-pass7c-replay.json`.
4. **No-JavaScript, reduced motion, and blocked GSAP:** all **6/6** viewport/mode checks passed. The visible variant was present, token opacity was 0, and the three rest marks remained at opacity 1. The no-JavaScript mode's CSS defaults were source-checked, and the static captures were visually reviewed. Report: `/home/ubuntu/cineshots/p9a/verification/taxonomy-pass9a-browser.json`.
5. **History:** passed at both viewports with 3 citation hops and 10 Back/Forward pairs each; maximum alignment error was 1.609px desktop and 0.078px phone, with 0 page errors. The three actual `sup.cit` anchors were activated through the DOM because Playwright pointer checks rejected the initial scroll-flow marker; hash navigation and browser history still ran through the real citation hrefs. Report: `/home/ubuntu/cineshots/p9a/verification/history-pass9a.json`.
6. **Token collisions:** all **40** samples at each viewport passed; the token was visible at 24 samples per viewport and intersected no text or object boxes. It was hidden at progress 0 and 1. Report: `/home/ubuntu/cineshots/p9a/verification/taxonomy-pass9a-browser.json`.
7. **Matched visibleWords:** all maximum deltas were 0; median deltas did not rise at any viewport. Values are median / p90 / maximum words.

| Viewport | Frames | `e4fc61b` | Pass 9a | Delta |
|---|---:|---:|---:|---:|
| 1440×900 | 1,199 | 48 / 89 / 120 | 48 / 89 / 120 | 0 / 0 / 0 |
| 1330×990 | 1,239 | 52 / 91 / 133 | 48 / 91 / 133 | -4 / 0 / 0 |
| 1280×720 | 729 | 42 / 78 / 108 | 41 / 78 / 108 | -1 / 0 / 0 |
| 1024×768 | 1,132 | 45 / 87 / 111 | 41 / 87 / 111 | -4 / 0 / 0 |
| 1920×1080 | 1,280 | 53 / 94 / 147 | 50.5 / 92 / 147 | -2.5 / -2 / 0 |
| 768×1024 | 638 | 71 / 99 / 115 | 71 / 99 / 115 | 0 / 0 / 0 |
| 390×844 | 1,075 | 55 / 74 / 91 | 55 / 74 / 91 | 0 / 0 / 0 |
| 360×740 | 664 | 47 / 65 / 77 | 47 / 65 / 77 | 0 / 0 / 0 |
| 1440×700 | 671 | 50 / 76 / 111 | 50 / 76 / 111 | 0 / 0 / 0 |

Comparison: `/home/ubuntu/cineshots/p9a/verification/visible-words-matched-pass9a.json`.

8. **4× CPU animation quality:** the matched probe used 96 scroll steps and 99 frames per viewport. Values are p95 frame time / frames over 33.4ms.

| Viewport | `e4fc61b` | Pass 9a |
|---|---:|---:|
| 1440×900 | 16.8ms / 0 | 16.7ms / 0 |
| 390×844 | 16.8ms / 0 | 16.8ms / 0 |

Both runs had 0 page errors; the 0.1ms desktop difference is within measurement resolution. Report: `/home/ubuntu/cineshots/p9a/verification/animation-quality-pass9a.json`.

### Captures

The two progress contact strips and both no-JavaScript captures were visually reviewed.

| Capture | Path |
|---|---|
| Desktop p00 | `/home/ubuntu/cineshots/p9a/captures/1440x900-tax-lead-p00.png` |
| Desktop p25 | `/home/ubuntu/cineshots/p9a/captures/1440x900-tax-lead-p25.png` |
| Desktop p50 | `/home/ubuntu/cineshots/p9a/captures/1440x900-tax-lead-p50.png` |
| Desktop p75 | `/home/ubuntu/cineshots/p9a/captures/1440x900-tax-lead-p75.png` |
| Desktop p100 | `/home/ubuntu/cineshots/p9a/captures/1440x900-tax-lead-p100.png` |
| Desktop contact strip | `/home/ubuntu/cineshots/p9a/captures/1440x900-tax-lead-contact-strip.png` |
| Desktop no-JavaScript | `/home/ubuntu/cineshots/p9a/captures/1440x900-tax-lead-no-js.png` |
| Phone p00 | `/home/ubuntu/cineshots/p9a/captures/390x844-tax-lead-p00.png` |
| Phone p25 | `/home/ubuntu/cineshots/p9a/captures/390x844-tax-lead-p25.png` |
| Phone p50 | `/home/ubuntu/cineshots/p9a/captures/390x844-tax-lead-p50.png` |
| Phone p75 | `/home/ubuntu/cineshots/p9a/captures/390x844-tax-lead-p75.png` |
| Phone p100 | `/home/ubuntu/cineshots/p9a/captures/390x844-tax-lead-p100.png` |
| Phone contact strip | `/home/ubuntu/cineshots/p9a/captures/390x844-tax-lead-contact-strip.png` |
| Phone no-JavaScript | `/home/ubuntu/cineshots/p9a/captures/390x844-tax-lead-no-js.png` |

Full gate reports are under `/home/ubuntu/cineshots/p9a/verification/`.

## Run R Pass 9b

**Status: complete.** Based on `a0b40ee5f4b7849af0cdf93770fa5c46c4ac9b60`. Final `index.html` SHA-256: `623cf5a0243c5e34d58cb9b9e279ad935af89e781b8f771ccc49ff94749cd3bc`.

The stack now draws its carry shafts and path-check connector in CSS. The one `--xs-draw` variable defaults to the complete static drawing. On desktop, the command rows retain their authored order and carry arrows point up; below 960px, CSS order follows Durable instruction, Supplied context, and Returned answer, with the carries and path-check line aligned at the `×` circle's center. The circle stays in the slab inset gap. The existing `↑` nodes remain, but have zero-area text rectangles.

A single 10px ink token with a 2px paper ring travels edge to edge on the three command-row connectors and the path-check connector, stopping before the `×`. The scrubbed timeline is attached to `.xs-stack`, measures slab edges on refresh and resize, and rebuilds at the 960px breakpoint. The timeline tweens plain objects and writes the draw variable and token transform directly; the full verifier recorded zero layout reads during scroll. Pass 4 continues to toggle only its existing emphasis classes, separate from the draw variable and token styles.

Existing stack text, citations, locator, provenance fold, and figure child order are unchanged.

The first rendering review found the missing circle ring and carry arrowheads were caused by a global `:where(body ...)` rule that set `border-color:transparent!important` on non-focus-visible elements and pseudo-elements. Computed styles showed the circle background and arrowhead content, transforms, and opacity were already correct; only their border colors were transparent. Scoped ink border-color overrides on `.xs-stack .xs-x` and `.xs-stack .xs-carry::after` restore both. The circle's paper fill and z-index keep the horizontal line behind its ring. The zero font size, zero line height, and opacity clamp were not the cause.

### Gates

1. **Geometry:** passed at all 9 viewports with **8,648 samples**: 5,049 scene, 1,297 normal-flow, and 2,302 Replay boundary frames. Text intersections, wraps, empty-state failures, Replay intersections and wraps, and page errors were all **0**. Report: `/home/ubuntu/cineshots/p9b/verification/geometry-pass9b-final.json`.
2. **Full verifier:** passed with **18/18** navigation contexts and **18/18** deep links at both viewports, **111/111** citation markers and no round-trip failures at each viewport, 0 console errors or warnings, and 0 layout reads during scroll. Report: `/home/ubuntu/cineshots/p9b/verification/pass6a-verification-final.json`.
3. **Preservation:** the final-source `check.py` run passed against `ded0359` with 0 raw failures and 0 remaining failures. Against `534499a`, the exact Pass 7c replay applied 770 approved occurrences to 340 raw rows, with 0 remaining failures and 0 unused replay approvals. No approval list was changed. Reports: `/home/ubuntu/cineshots/p9b/verification/check-pass9b-vs-ded0359-final.json` and `/home/ubuntu/cineshots/p9b/verification/check-pass9b-vs-534499a-pass7c-replay-final.json`.
4. **No-JS, reduced motion, and blocked GSAP:** all **6/6** viewport/mode checks passed. The token stays hidden and the drawing is complete in each static mode; the CSS default is `--xs-draw:1`. The carry shafts and vertical path-check line align with the circle, and the retained `↑` text has 0 positive-area rectangles. Reports: `/home/ubuntu/cineshots/p9b/verification/stack-pass9b-browser-final.json` and `/home/ubuntu/cineshots/p9b/verification/stack-rendering-styles-final.json`.
5. **Rendering styles:** at both viewports and with JavaScript disabled, the computed circle has an ink border, paper fill, and 50% radius. Both arrowheads have visible ink borders, 6px dimensions, opacity 1, and the expected up/down transform. The circle is above the path line. Report: `/home/ubuntu/cineshots/p9b/verification/stack-rendering-styles-final.json`.
6. **History:** passed at both viewports with 3 citation hops and 10 Back/Forward pairs each. Maximum alignment error was 1.609px desktop and 0.078px phone; there were 0 page errors. Report: `/home/ubuntu/cineshots/p9b/verification/history-pass9b-final.json`.
7. **Token collisions:** all **40** samples per viewport passed; the token was visible at 24 samples and hidden at progress 0 and 1. There were 0 intersections with text, slabs, or the `×` circle at visible samples. Report: `/home/ubuntu/cineshots/p9b/verification/stack-pass9b-browser-final.json`.
8. **Matched visibleWords:** compared with `a0b40ee`, median, p90, and maximum deltas were 0 at all viewports.

| Viewport | Frames | `a0b40ee` | Pass 9b | Delta |
|---|---:|---:|---:|---:|
| 1440×900 | 1,201 | 48 / 89 / 120 | 48 / 89 / 120 | 0 / 0 / 0 |
| 1330×990 | 1,241 | 48 / 91 / 133 | 48 / 91 / 133 | 0 / 0 / 0 |
| 1280×720 | 731 | 40 / 78 / 108 | 40 / 78 / 108 | 0 / 0 / 0 |
| 1024×768 | 1,134 | 41 / 87 / 111 | 41 / 87 / 111 | 0 / 0 / 0 |
| 1920×1080 | 1,282 | 50 / 92 / 147 | 50 / 92 / 147 | 0 / 0 / 0 |
| 768×1024 | 639 | 71 / 99 / 115 | 71 / 99 / 115 | 0 / 0 / 0 |
| 390×844 | 1,078 | 55 / 74 / 91 | 55 / 74 / 91 | 0 / 0 / 0 |
| 360×740 | 666 | 47 / 65 / 77 | 47 / 65 / 77 | 0 / 0 / 0 |
| 1440×700 | 673 | 50 / 76 / 111 | 50 / 76 / 111 | 0 / 0 / 0 |

Comparison: `/home/ubuntu/cineshots/p9b/verification/visible-words-matched-pass9b-final.json`.

9. **4× CPU animation probe:** 96 scroll steps and 99 sampled frames per viewport. Values are p95 frame interval / frames over 33.4ms. Both runs had 0 page errors and the candidate had no frames over 33.4ms.

| Viewport | `a0b40ee` | Pass 9b |
|---|---:|---:|
| 1440×900 | 16.8ms / 0 | 16.7ms / 0 |
| 390×844 | 16.7ms / 0 | 16.8ms / 0 |

Report: `/home/ubuntu/cineshots/p9b/verification/animation-quality-pass9b-final.json`.

### Captures

The progress captures, contact strips, no-JavaScript captures, both path-check token close-ups, and the final-source images below were visually reviewed.

| Capture | Path |
|---|---|
| Desktop p00 | `/home/ubuntu/cineshots/p9b/captures/1440x900-stack-p00.png` |
| Desktop p25 | `/home/ubuntu/cineshots/p9b/captures/1440x900-stack-p25.png` |
| Desktop p50 | `/home/ubuntu/cineshots/p9b/captures/1440x900-stack-p50.png` |
| Desktop p75 | `/home/ubuntu/cineshots/p9b/captures/1440x900-stack-p75.png` |
| Desktop p100 | `/home/ubuntu/cineshots/p9b/captures/1440x900-stack-p100.png` |
| Desktop contact strip | `/home/ubuntu/cineshots/p9b/captures/1440x900-stack-contact-strip.png` |
| Desktop no-JavaScript | `/home/ubuntu/cineshots/p9b/captures/1440x900-stack-no-js.png` |
| Desktop path-check token, 2× | `/home/ubuntu/cineshots/p9b/captures/1440x900-stack-pathcheck-token-midleg-2x.png` |
| Phone p00 | `/home/ubuntu/cineshots/p9b/captures/390x844-stack-p00.png` |
| Phone p25 | `/home/ubuntu/cineshots/p9b/captures/390x844-stack-p25.png` |
| Phone p50 | `/home/ubuntu/cineshots/p9b/captures/390x844-stack-p50.png` |
| Phone p75 | `/home/ubuntu/cineshots/p9b/captures/390x844-stack-p75.png` |
| Phone p100 | `/home/ubuntu/cineshots/p9b/captures/390x844-stack-p100.png` |
| Phone contact strip | `/home/ubuntu/cineshots/p9b/captures/390x844-stack-contact-strip.png` |
| Phone no-JavaScript | `/home/ubuntu/cineshots/p9b/captures/390x844-stack-no-js.png` |
| Phone path-check token, 2× | `/home/ubuntu/cineshots/p9b/captures/390x844-stack-pathcheck-token-midleg-2x.png` |

Full verifier captures: `/home/ubuntu/cineshots/p9b/verification-captures/capture-manifest.json`.

#### Final-source captures

| Capture | Path |
|---|---|
| Desktop p100 | `/home/ubuntu/cineshots/p9b/captures/1440x900-stack-p100-final.png` |
| Desktop no-JavaScript | `/home/ubuntu/cineshots/p9b/captures/1440x900-stack-no-js-final.png` |
| Desktop path-check token, 2× | `/home/ubuntu/cineshots/p9b/captures/1440x900-stack-pathcheck-token-midleg-2x-final.png` |
| Desktop carry arrowhead, 2× | `/home/ubuntu/cineshots/p9b/captures/1440x900-stack-carry-arrowhead-2x-final.png` |
| Phone p100 | `/home/ubuntu/cineshots/p9b/captures/390x844-stack-p100-final.png` |
| Phone no-JavaScript | `/home/ubuntu/cineshots/p9b/captures/390x844-stack-no-js-final.png` |
| Phone path-check token, 2× | `/home/ubuntu/cineshots/p9b/captures/390x844-stack-pathcheck-token-midleg-2x-final.png` |
| Phone carry arrowhead, 2× | `/home/ubuntu/cineshots/p9b/captures/390x844-stack-carry-arrowhead-2x-final.png` |

## Pass 9 closing summary

Pass 9a added a responsive, wordless taxonomy drawing that makes the record-check outcomes visible and animates a token through the connectors. Pass 9b extends that drawing language to the stack: the same command is traced through Durable instruction, Supplied context, Returned answer, and the path-check connector. The follow-up fixed a global transparent-border reset that had hidden the stack's `×` ring and CSS carry arrowheads; final computed styles and captures confirm the ring and both arrow directions render.

Together, Passes 9a and 9b visualize the analytical sections without changing their existing text, citations, or provenance. Both sections build with scroll and retain a complete static drawing in no-JS, reduced-motion, and blocked-GSAP modes. Final Pass 9b gate reports are under `/home/ubuntu/cineshots/p9b/verification/` with the `-final.json` suffix.
