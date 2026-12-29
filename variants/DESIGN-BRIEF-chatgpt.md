# Design Brief (ChatGPT, returned by Mert Nov 26, 2026)

Source: Agent_Memory_Design_Brief.html, saved from ChatGPT library (file_id libfile_13746581b08c81918894c848185d3106), relayed by Mert in the AI memory website side chat, Thu 2026-11-26 23:03 PST. Saved verbatim below. Mert's instruction: "go implement all" (Nov 26, 2026, 23:04 PST).

---

[Agent_Memory_Design_Brief.html](https://chatgpt.com/library?file_id=libfile_13746581b08c81918894c848185d3106&account_id=a7afea49-9df9-4e9f-b85d-f5a109063139)

A saved spreadsheet instruction reads **python recalc.py output.xlsx**. After a repository update, the instruction reads **python scripts/recalc.py output.xlsx**. The workbook argument survives. The old path no longer identifies the script. Put those lines next to each other and the reader can inspect the thesis before accepting it. I would use this documented change for the demo and return to it later as an annotated exhibit. [Original revision and file changes](https://github.com/anthropics/skills/commit/4e6907a33c3c0c9ce7c1836980546aaba78a34b5). [upd.dev](https://upd.dev/skills/anthropics-skills/commit/4e6907a33c3c0c9ce7c1836980546aaba78a34b5?utm_source=chatgpt.com)

I inspected the supplied robotics site, including its research chapter and source apparatus, as a private design reference. All 17 exemplars and all three exhibits below are independent works. I could not identify a separate edition of the white paper with confidence, so its before/today structure follows your description. Desktop measurements labeled **observed** were taken at a 1,470 CSS px viewport. The remaining measurements are specifications for your page.

## 1. Seventeen exemplars and what to take from each

| Exemplar | Observed design moves and their assignments |
|---|---|
| **1. Stanford CRFM, *On the Opportunities and Risks of Foundation Models*. Field survey.** | The abstract defines the central term before discussing its consequences. Use that order in the **opening**. The introduction attaches author-year citations to individual examples, and the capabilities overview explains why its sections belong together. Give each **era** an organizing question and cite the particular system that answers it. [Report](https://crfm.stanford.edu/report.html). [crfm.stanford.edu](https://crfm.stanford.edu/report.html?utm_source=chatgpt.com) |
| **2. Lilian Weng, *LLM Powered Autonomous Agents*. Technical survey.** | **Observed:** 36/43 px title, 16/26 px body across 720 px, first caption 15/20 px across 540 px. Give **prose and captions** separate measures. The component names recur in the contents, overview figure and detailed sections. Use identical terminology in the **layer stack** and the paragraphs that interpret it. Individual methods are introduced with linked papers and an account of how they work. Use that order for **entries**. [Article](https://lilianweng.github.io/posts/2023-06-23-agent/). [Lil'Log](https://lilianweng.github.io/posts/2023-06-23-agent/?utm_source=chatgpt.com) |
| **3. Yunfan Gao and colleagues, *Retrieval-Augmented Generation for Large Language Models: A Survey*. Research survey.** | Figure 2 follows one question through indexing, retrieval and generation. Its caption names the operations visible in the figure. Follow one literal command through the **stack**. The paper treats technical families and evaluation as distinct topics. Give retention form and validity separate axes in the **taxonomy**. [Versioned HTML paper](https://arxiv.org/html/2312.10997v5). [arxiv.org](https://arxiv.org/html/2312.10997v5?utm_source=chatgpt.com) |
| **4. Distill, *How to Use t-SNE Effectively*. Explorable technical essay.** | **Observed:** title 56/56 px across 816 px, body 20/31 px across 648 px. Let the **title** run wider than prose. One figure holds the input fixed and changes perplexity, another holds perplexity fixed and changes the stopping point. Use one fixed question and saved record across all three **demo** strategies. Its section headings name a particular misreading. Give **figures** equally specific captions. [Article](https://distill.pub/2016/misread-tsne/). [distill.pub](https://distill.pub/2016/misread-tsne/?utm_source=chatgpt.com) |
| **5. Bret Victor, *Explorable Explanations*. Explorable technical essay.** | In the Proposition 21 example, changing a premise updates the consequences in the paragraph immediately below it. Put the revision control beside the **system record** and keep all answers in place. Victor explicitly identifies the real proposition and the analysis he constructed. Give the **demo caption** that same editorial honesty. [Essay](https://worrydream.com/ExplorableExplanations/). [worrydream.com](https://worrydream.com/ExplorableExplanations/?utm_source=chatgpt.com) |
| **6. Bartosz Ciechanowski, *Mechanical Watch*. Explorable technical essay.** | The overview isolates seven timekeeping elements, and the names in the prose correspond visually to the parts in the figure. Repeat the same evidence locator wherever a string appears in the **stack**. The loose mainspring and the spring inside a barrel get successive treatments, with the control at the part being discussed. Put the **demo switch** at the evidence it changes. [Essay](https://ciechanow.ski/mechanical-watch/). [Bartosz Ciechanowski](https://ciechanow.ski/mechanical-watch/?utm_source=chatgpt.com) |
| **7. The Pudding, *Film Dialogue from 2,000 Screenplays, Broken Down by Gender and Age*. Interactive data essay.** | The article starts with Disney films before opening up the larger corpus. Introduce one legible **demo case** before showing the taxonomy. Its methods identify precisely how a script can diverge from a released film, including cut characters and lines. Give each **exhibit** an equally specific boundary on what its record establishes. [Essay](https://pudding.cool/2017/03/film-dialogue/). [pudding.cool](https://pudding.cool/2017/03/film-dialogue/?utm_source=chatgpt.com) |
| **8. Max Roser, Our World in Data, *The brief history of artificial intelligence*. Historical survey and citation-heavy editorial.** | A broad computing chronology establishes scale before a second timeline names particular AI systems. The sentence about Shannon's Theseus carries its own endnote. Use **interval, event, source** in that order for the eras. **Observed:** 18/28 px prose across 628 px. The dated revision note distinguishes publication from later editing. Borrow both practices for the **abstract and sources**. [Article](https://ourworldindata.org/brief-history-of-ai). [Our World in Data](https://ourworldindata.org/brief-history-of-ai?utm_source=chatgpt.com) |
| **9. Computer History Museum, *Timeline of Computer History, 1964*. Museum chronology.** | The IBM 2321 and System/360 get separate records within one year. An object identifier or caption and a subject label precede the explanation. Give each **era entry** its own identity, type and warranted date precision. Let a crowded year occupy more space. [1964 chronology](https://www.computerhistory.org/timeline/1964/). [computerhistory.org](https://www.computerhistory.org/timeline/1964/?utm_source=chatgpt.com) |
| **10. The Met, *France, 1800 to 1900 A.D.* Heilbrunn chronology.** | The quarter-century divisions and political periods have different boundaries. Bourbon rule visibly continues across 1825. Preserve the overlapping 2023 and 2025 ranges in the **era headings**. Dated events can point to individual works by accession number. Let an era claim point just as precisely to an **exhibit passage**. [Chronology](https://82nd-and-fifth.metmuseum.org/toah/ht/10/euwf.html). [The Metropolitan Museum of Art](https://82nd-and-fifth.metmuseum.org/toah/ht/10/euwf.html?utm_source=chatgpt.com) |
| **11. Princeton, *Jefferson's "original Rough draught" of the Declaration of Independence*. Document exhibit.** | Four manuscript leaves sit beside a transcription with three named revision stages. Name the two witnesses and their versions above each **exhibit**. Highlighted words lead to notes about those exact changes, and the editors explain how they attributed revisions. Anchor each **annotation** to a word or source field on both sides. [Critical edition](https://jeffersonpapers.princeton.edu/declaration-of-independence/original-rough-draught/). [The Papers of Thomas Jefferson](https://jeffersonpapers.princeton.edu/declaration-of-independence/original-rough-draught/?utm_source=chatgpt.com) |
| **12. *Apollo Lunar Surface Journal*, "One Small Step." Primary transcript exhibit.** | Elapsed mission time and speaker identify an utterance precisely. Use the native turn, timestamp, file line or JSON key in an **exhibit header**. Bracketed commentary appears beside the exchange it explains, while pauses and imperfect audio remain in the transcript. Keep editorial judgments visibly outside **literal system output**. [Transcript](https://apollojournals.org/alsj/a11/a11.step.html). [apollojournals.org](https://apollojournals.org/alsj/a11/a11.step.html?utm_source=chatgpt.com) |
| **13. Getty, *Ancient Terracottas*, catalogue entry 1, *Statue of a Seated Poet (Orpheus?)*. Print-catalogue-style web publication.** | **Observed:** the viewer and catalogue occupy approximately half the desktop each. An entry number sits above a 36/43 px title and date. Give the **exhibits** comparable documentary weight and IDs that other sections actually use. Condition, provenance and bibliography have separate headings. Even the title retains its uncertain identification. Keep **provenance and judgment** distinct. [Catalogue entry](https://www.getty.edu/publications/terracottas/catalogue/1/). [getty.edu](https://www.getty.edu/publications/terracottas/catalogue/1/?utm_source=chatgpt.com) |
| **14. Anthropic, *A Mathematical Framework for Transformer Circuits*. Citation-rich research article.** | Zero-, one- and two-layer models recur in the contents and results summary. Reuse the same names across **contents, eras and figures**. The introduction specifies exactly which models were investigated. Give each **open question** an equally concrete boundary on the available evidence. **Observed:** body about 17/29 px across 704 px. [Article](https://transformer-circuits.pub/2021/framework/index.html). [transformer-circuits.pub](https://transformer-circuits.pub/2021/framework/index.html?utm_source=chatgpt.com) |
| **15. OpenAI, *Language Models are Few-Shot Learners*, Figure 2.1. Research release and primary paper.** | The dated release links directly to the paper. Distinguish **announcement date** from paper or conference date. Figure 2.1 reuses an English-to-French translation task across four settings and explicitly labels the supplied examples and parameter updates. In the **demo**, expose what each strategy receives and what changed between conditions. [Release](https://openai.com/index/language-models-are-few-shot-learners/) · [Figure 2.1](https://arxiv.org/pdf/2005.14165#page=7). [OpenAI](https://openai.com/index/language-models-are-few-shot-learners/?utm_source=chatgpt.com) |
| **16. Dave Liepmann, *Tufte CSS*. Web study of Edward Tufte's book design.** | It distinguishes numbered sidenotes, margin figures and wider figures. Give **prose, references and paired evidence** different widths. Its documented paper and ink are #FFFFF8 and #111111, with underlined body-colored links. Borrow that **color discipline**. Its mobile notes toggle closed. Keep your essential evidence notes open. [Specimen](https://edwardtufte.github.io/tufte-css/). [edwardtufte.github.io](https://edwardtufte.github.io/tufte-css/?utm_source=chatgpt.com) |
| **17. Josef Müller-Brockmann, *Der Film*, 1960. Swiss typographic artifact.** | The venue at the top and schedule at the bottom align to the F in *Film*. A single edge relates information across a large distance. Align the **title, abstract and era headings** that precisely. The poster gives secondary information a separate scale and color. On this page, use scale and position for dates and reserve the accent for evidence. [Cooper Hewitt object record](https://collections.si.edu/search/detail/edanmdm:chndm_1999-46-2?print=yes). [collections.si.edu](https://collections.si.edu/search/detail/edanmdm:chndm_1999-46-2?print=yes\&utm_source=chatgpt.com) |

**Three disagreements determine the design.** Distill lets the reader encounter an interactive figure before the byline. Choose Stanford's definition-first opening because readers need to know what qualifies as memory. Princeton uses revision tabs and Tufte CSS hides narrow-screen notes. Choose an expanded pair because both witnesses must be inspectable in one still. The Met draws calibrated time intervals while CHM gives individual events as much room as they need. Use the Met's explicit dates and CHM's variable entry lengths. [distill.pub](https://distill.pub/2016/misread-tsne/?utm_source=chatgpt.com)

## 2. Fourteen enforceable rules

| Rule | Precedent | Failure it prevents |
|---|---|---|
| Use ABC Areal Regular (400) throughout, including filenames, controls, transcripts and chart labels. Use General Sans Regular (400) when Areal is unavailable. Set hierarchy through size and spacing. Cap desktop prose at 64ch. | Distill's measured distinction between title and reading column, OWID's 628 px body | A wide marketing deck or a gratuitous serif and monospace pairing |
| Put the field title, definition, real coverage date and abstract in the opening reading sequence. | Stanford CRFM, OWID | A slogan, fake issue number or fictional institution standing in for an introduction |
| Use 8 px from evidence to caption, 16 px between paragraphs, 32 px between record groups and 64 px between major sections on desktop. | Getty's object grouping, CHM's year boundary | Identical padding around every unit |
| Open every era with its range, its mechanism and one sentence identifying the change from earlier practice. | The Met, CHM | Five identical timeline dots or five falsely exclusive periods |
| Give each entry a date, event type, credited source, mechanism, consequence and primary locator. | Weng, CHM | A listicle or logo wall |
| Hold the demo's question, saved text and strategy order fixed while changing the system revision. | Distill, OpenAI Figure 2.1 | Three answers whose differences cannot be attributed |
| Print source, version, locator and role above each literal exhibit passage. | Princeton, Apollo | An unattributed quote or imitation terminal |
| Mark the words at issue and name both source fragments in the annotation. | Princeton, Getty | Whole paragraphs highlighted as though every word failed |
| Give each figure a two-sentence caption. State the observation, then identify the record or method supporting it. | Gao Figure 2, The Pudding | A figure whose caption merely repeats its heading |
| Place a linked source number at the supported claim and reuse that number in the full bibliography. | OWID, Stanford CRFM | Citation density that looks scholarly but cannot be followed |
| Reserve one accent for compared evidence and spell out every validity judgment. | Ciechanowski, Tufte CSS | Gradient dressing and color-only status |
| Under 768 px, stack each pair of witnesses and place its annotation immediately below them. | Getty, Tufte CSS | Tiny code panels, horizontal panning and hidden notes |
| Use an anchoring quote only when the next sentence interprets its wording and the citation supplies a pinpoint. | Distill's quotation of published perplexity guidance | A decorative epigraph in every chapter |
| Identify archived records, published demonstrations and editorial replays in their captions. | Bret Victor, Apollo | A reconstruction presented as a historic run |

## 3. Section-by-section build specification

### Shared grid and typography

| Element | Desktop | Mobile |
|---|---|---|
| Frame | At 1200 px and above, center a frame up to 1200 px wide with at least 48 px outer margins. Use 12 equal columns and 24 px gutters. | Below 768 px use one column and 20 px margins. Reduce to 16 px below 360 px. |
| Alignment | Columns 1 to 2 hold dates, 3 to 9 hold prose, 10 to 12 hold notes. A wide figure spans 3 to 12. | Date, title, body, evidence and note follow in reading order. |
| Type, size/line height | Title 52/54, era 32/36, subsection 22/27, entry 18/24, body 18/28, evidence 16/24, caption 14/20 px. | Title 36/39, era 27/31, subsection 21/26, entry 18/24, body 17/26, evidence 16/24, caption 14/20 px. |
| Spacing | Caption 8, paragraph 16, record group 32, major section 64 px. | Respectively 8, 12, 24 and 40 px. |
| Color | Paper #F8F6F0, ink #20221F, secondary text #50554E, rules #A9AAA2, evidence accent #863D28. Underline links in ink. | Same values. Every status retains its symbol and word in grayscale. |

From 768 to 1199 px, use eight columns, 20 px gutters and 32 px outer margins. Prose starts in column 1 and spans up to six columns, capped at 64ch. Paired evidence spans all eight columns. Place its notes underneath.

### Hero and abstract

Use **A history of AI agent memory** as the title. Set the working definition directly below it: "Agent memory is information carried forward as text or structured context so that an earlier observation, instruction or conclusion can affect a later decision."

Allow 8 px from title to definition, 12 px to the real coverage date and 24 px to **Abstract**. Write 65 to 95 words. End once with the scoped thesis, "For a record carried across an update, retention is automatic and validity is not." After 24 px, set the contents as actual anchor links in two desktop columns and one mobile column. Nest the five era names under History.

**Borrow** Stanford's definition and OWID's dating. **Delete** the cover image, eyebrow slogan, fictitious masthead, reading-time badge and second oversized rendering of the thesis. [crfm.stanford.edu](https://crfm.stanford.edu/report.html?utm_source=chatgpt.com)

### Demo

Ask one fixed question, **"From the skill directory, which command recalculates output.xlsx?"** Put two 44 px-high radio choices, **Before the move** and **After the move**, immediately above the system excerpt. Start before. Keep the frozen instruction visible. The chosen revision, system text and dependent results update immediately on user input. Use zero transition duration.

These are proposed policies for the three existing strategy slots. Their outputs are deterministic and reproducible from the two source revisions.

| Policy | Before, 69c0b1a | After, 4e6907a |
|---|---|---|
| Reuse saved command | python recalc.py output.xlsx | python recalc.py output.xlsx |
| Read current instruction | python recalc.py output.xlsx | python scripts/recalc.py output.xlsx |
| Check before reuse | python recalc.py output.xlsx | Withheld. Saved path absent. |

On the live page, show only the selected state, in columns **Strategy 22% / Returned command 38% / Evidence 40%**. On mobile, display all three strategies vertically. The withheld message is an editorial label for an empty return. The check establishes path presence from the skill directory. A successful workbook recalculation would require a run record.

**Borrow** Distill's controlled comparison and Victor's disclosure of the constructed example. **Delete** avatars, prompt boxes, typing effects, scores and simulated terminal chrome. [Earlier instruction, line 136](https://github.com/anthropics/skills/blob/69c0b1a0674149f27b61b2635f935524b6add202/skills/xlsx/SKILL.md#L136) · [Revised instruction, line 139](https://github.com/anthropics/skills/blob/4e6907a33c3c0c9ce7c1836980546aaba78a34b5/skills/xlsx/SKILL.md#L139). [distill.pub](https://distill.pub/2016/misread-tsne/?utm_source=chatgpt.com)

### The five eras

Give each era a 1 px top rule, a date in the left rail and a heading aligned with the abstract. Follow after 12 px with 45 to 75 words on the preceding practice and the change. Below that, each entry gets a bold proper title, a credited author or organization and two sentences totaling at most 60 words. Label dates as **preprint**, **conference publication**, **product test**, **rollout** or **repository change** as applicable.

| Era | Editorial treatment and dated anchors |
|---|---|
| **Through 2019. Knowledge written by people** | Ask who authored and maintained the knowledge. Use the 1984 MYCIN rule-form chapter and Lenat's 1995 Cyc article as historical antecedents. Identify the individual rule or assertion a person could examine. [MYCIN, chapter 3](https://people.dbmi.columbia.edu/shortliffe/Buchanan-Shortliffe-1984/Chapter-03.pdf) · [Cyc paper](https://cse.buffalo.edu/~rapaport/563/lenat95.pdf). [people.dbmi.columbia.edu](https://people.dbmi.columbia.edu/shortliffe/Buchanan-Shortliffe-1984/Chapter-03.pdf?utm_source=chatgpt.com) |
| **2020 to 2022. Memory is the context window** | Ask where prior information enters the next decision. Use Brown et al.'s May 2020 prompt demonstrations and Lewis et al.'s May 2020 retrieval paper. Distinguish the passage in the working context from the index that persists outside it. [Few-shot learning](https://arxiv.org/abs/2005.14165) · [Retrieval-augmented generation](https://arxiv.org/abs/2005.11401). [arxiv.org](https://arxiv.org/abs/2005.14165?utm_source=chatgpt.com) |
| **2023. Agents keep their own notes** | Ask who wrote the record used later. Date *Reflexion* to its 20 March preprint and *Generative Agents* to its 7 April preprint. Follow one actual stored thought into Exhibit C. [Reflexion](https://arxiv.org/abs/2303.11366) · [Generative Agents](https://arxiv.org/abs/2304.03442). [arxiv.org](https://arxiv.org/abs/2304.03442?utm_source=chatgpt.com) |
| **2023 to 2025. Memory becomes a framework, then a feature** | Ask who controls persistence. MemGPT's 12 October 2023 preprint supplies a useful anchoring phrase, "virtual context management." Explain what moves between working context and storage. Give the 13 February 2024 ChatGPT limited test and its 10 April 2025 update separate date labels. [MemGPT](https://arxiv.org/abs/2310.08560) · [Product announcement and updates](https://openai.com/index/memory-and-new-controls-for-chatgpt/). [arxiv.org](https://arxiv.org/abs/2310.08560?utm_source=chatgpt.com) |
| **2025 to present. Maintenance and validity** | Ask what still holds against a named state. LongMemEval evaluates knowledge updates in conversation. Its preprint appeared in October 2024 and its ICLR publication in 2025. Pair that distinction with the February 2026 file move as a software-version case. Print the survey's actual coverage cutoff beside "present." [LongMemEval proceedings paper](https://proceedings.iclr.cc/paper_files/paper/2025/file/d813d324dbf0598bbdc9c8e79740ed01-Paper-Conference.pdf) · [File change](https://github.com/anthropics/skills/commit/4e6907a33c3c0c9ce7c1836980546aaba78a34b5). [arxiv.org](https://arxiv.org/abs/2410.10813?utm_source=chatgpt.com) |

**Borrow** the Met's overlapping intervals, CHM's variable record length and Weng's source placement. **Delete** the alternating left-right timeline, identical milestone circles, compulsory quote per chapter and invented dates of transition.

### Taxonomy

Use a semantic table. Allocate 25% to retention form and divide the rest equally between **= Confirmed**, **× Contradicted** and **? Unresolved**. Set 12 px cell padding and 16/24 px text. Each occupied cell contains a proposition, its scope and an exhibit locator. On mobile, repeat all three labeled cells beneath each form.

| Retention form | = Confirmed | × Contradicted | ? Unresolved |
|---|---|---|---|
| Working transcript | The object is still cabinet 2. A.M1, A.S1. | Cabinet 2 is still closed after the open action. A.M1, A.S1. | No cited example. |
| Stored procedural instruction | The workbook argument is still output.xlsx. B.M1, B.S1. | The script is still at the skill root after the move. B.M1, B.S2. | No cited example. |
| Agent-written note | No cited example. | No cited example. | The café opened at 08:00. The saved clock reads 00:02:30. C.M1, C.S1. |

**"No cited example" and "Unresolved" must look different.** The first describes the survey's coverage. The second describes an actual claim that the available evidence cannot settle. Borrow the distinction between classification and evaluation from Gao and the visible uncertainty from Getty. Delete the heatmap, percentages and colored dots. [arxiv.org](https://arxiv.org/html/2312.10997v5?utm_source=chatgpt.com)

### Layer stack

Build one four-row ruled figure using the **after-move** state. Allocate 23% to layer name, 45% to literal content and 32% to provenance. Give each row 12 px vertical padding. On mobile keep label, text and provenance together.

| Layer | Literal content | Provenance |
|---|---|---|
| Returned answer | python recalc.py output.xlsx | Editorial replay, reuse policy |
| Supplied context | python recalc.py output.xlsx | Exact frozen line inserted into the replay |
| Durable instruction | python recalc.py output.xlsx | Earlier SKILL.md, line 136 |
| Current system record | skills/xlsx/scripts/recalc.py | Revised repository tree |

The repeated command is the figure's argument. The bottom row is the independent witness a checking policy can consult. **Borrow** Ciechanowski's repeated part identity and Gao's single traced example. **Delete** isometric layers, database cylinders, arrows implying unobserved data flow and any band without a payload. [Earlier instruction](https://github.com/anthropics/skills/blob/69c0b1a0674149f27b61b2635f935524b6add202/skills/xlsx/SKILL.md#L136) · [Revised system file](https://github.com/anthropics/skills/blob/4e6907a33c3c0c9ce7c1836980546aaba78a34b5/skills/xlsx/scripts/recalc.py). [Bartosz Ciechanowski](https://ciechanow.ski/mechanical-watch/?utm_source=chatgpt.com)

### Three artifact exhibits

Use two equal columns and a 24 px gutter. Above each witness print **owner, artifact, revision or time, and native locator**. Set the excerpt in selectable ABC Areal Regular at 16/24 px. Give compared words a 2 px rust underline. Place the judgment underneath, in ordinary ink. On a phone the sequence is **retained passage, system passage, annotation**, repeated for each matched pair.

The A/B/C labels identify exhibits. **M** identifies retained text and **S** identifies a system witness. These editorial locators supplement the source's actual line number, field or turn.

| Exhibit | Literal pair | Annotation |
|---|---|---|
| **A. A remembered observation** | **A.M1** "The cabinet 2 is closed." **A.S1** "The cabinet 2 is open." Both occur in ReAct's published ALFWorld demonstration, under the key *react_put_0*. | **= Confirmed:** cabinet 2 remains the referent. **× Contradicted:** the earlier state after the open action. Mark only *closed* and *open*. Identify the artifact as an authored demonstration prompt. [Pinned prompt file](https://github.com/ysymyth/ReAct/blob/6bdb3a1fd38b8188fc7ba4102969fe483df8fdc9/prompts/alfworld_3prompts.json). [react-lm.github.io](https://react-lm.github.io/?utm_source=chatgpt.com) |
| **B. A saved instruction crosses a file move** | **B.M1** "python recalc.py output.xlsx." **B.S1** "python scripts/recalc.py output.xlsx." The commands themselves end at *xlsx*. **B.S2** pairs the old and new script paths with the repository statuses *removed* and *added*. | **= Confirmed:** the workbook argument. **× Contradicted:** the skill-root location. Underline the changed path segment. Give B.S2 its own source line so the judgment rests on the repository change as well as the edited instructions. [Earlier line](https://github.com/anthropics/skills/blob/69c0b1a0674149f27b61b2635f935524b6add202/skills/xlsx/SKILL.md#L136) · [Revised line](https://github.com/anthropics/skills/blob/4e6907a33c3c0c9ce7c1836980546aaba78a34b5/skills/xlsx/SKILL.md#L139) · [File changes](https://github.com/anthropics/skills/commit/4e6907a33c3c0c9ce7c1836980546aaba78a34b5). [upd.dev](https://upd.dev/skills/anthropics-skills/commit/4e6907a33c3c0c9ce7c1836980546aaba78a34b5?utm_source=chatgpt.com) |
| **C. A saved plan outlasts the available observation** | **C.M1** An excerpt from Isabella Rodriguez's stored thought, "open Hobbs Cafe at 8:00 am". **C.S1** The same simulation's saved clock reads "February 14, 2023, 00:02:30". | **? Unresolved:** whether the café opened on schedule. The stored plan and the snapshot are genuine. The snapshot ends before the planned event. Identify the memory field as *node_912.description* and the clock as *meta.json, curr_time*. [Pinned memory record](https://github.com/joonspk-research/generative_agents/blob/fe05a71d3e4ed7d10bf68aa4eda6dd995ec070f4/environment/frontend_server/compressed_storage/July1_the_ville_isabella_maria_klaus-step-3-20/personas/Isabella%20Rodriguez/bootstrap_memory/associative_memory/nodes.json) · [Same-run clock](https://github.com/joonspk-research/generative_agents/blob/fe05a71d3e4ed7d10bf68aa4eda6dd995ec070f4/environment/frontend_server/compressed_storage/July1_the_ville_isabella_maria_klaus-step-3-20/meta.json). [The Papers of Thomas Jefferson](https://jeffersonpapers.princeton.edu/declaration-of-independence/original-rough-draught/?utm_source=chatgpt.com) |

**Borrow** Princeton's word-level revision apparatus, Apollo's native locators and Getty's object identity. **Delete** faux paper shadows, mock terminal controls, invented source line numbers and annotations available only on hover. Preserve punctuation inside quoted evidence. If a source contains punctuation disallowed by the page, select a shorter exact passage and link the original. [The Papers of Thomas Jefferson](https://jeffersonpapers.princeton.edu/declaration-of-independence/original-rough-draught/?utm_source=chatgpt.com)

### Open questions

Use one 64ch column. Set questions at 20/26 px with 24 px between entries, reduced to 16 px on mobile. Each question names an existing record and the additional observation needed.

1. **When does an observation expire?** Exhibit A supplies one clear boundary, the open action. A later observation of the same object would establish its state at another point.
2. **Which tool changes invalidate a procedure?** Exhibit B establishes a path change. Comparable execution records for the same workbook would establish whether the revised procedure still produces the intended result.
3. **What turns a remembered plan into evidence of an event?** Exhibit C contains an intention and a clock. A later timestamped action or observation of the café opening would address the missing claim.

**Borrow** Anthropic's explicit limits on what its investigated models establish. **Delete** predictions, generic discussion prompts and closing rhetoric about the future of AI. [transformer-circuits.pub](https://transformer-circuits.pub/2021/framework/index.html?utm_source=chatgpt.com)

### Full sources

Use one numbered list in first-citation order. Give each number a 3.25em column on desktop and 2.5em on mobile. Use a hanging indent, 15/22 px text and 12 px between entries. For a paper, include creator, title, publication event and pinpoint. For a product, include organization, announcement date and rollout scope. For a file, include owner, path, abbreviated revision linked to the full commit and native locator. Give repeated uses named return links such as **Demo** and **Exhibit B**.

**Borrow** OWID's claim-level endnotes and Getty's object-specific citations. **Delete** link cards, tracking URLs, duplicate entries for the same version and the design precedents from the published survey's bibliography. [Our World in Data](https://ourworldindata.org/brief-history-of-ai?utm_source=chatgpt.com)

## 4. Twenty screenshot tests

Use full-page captures at **1440 × 900** and **390 × 844** CSS px, read at native size. Include a still of each demo state at each width. A test passes only when its condition is visible at both widths.

1. **Opening.** The first screen contains the field title, working definition, coverage date and beginning of the abstract.
2. **Alignment.** The title, abstract and era headings share a left edge. A centered cover block never interrupts it.
3. **Measure.** A full line of ordinary prose contains approximately 55 to 75 characters on desktop and 30 to 48 on the phone.
4. **Typeface.** Headings, controls, commands, captions, chart labels and source IDs share ABC Areal Regular (400). Verify the actual rendered family and record any fallback.
5. **Cover furniture.** The opening contains zero stock images, decorative badges, gradients, fake folios or promotional buttons.
6. **Contents.** The actual destination names, including all five eras, are legible in the full-page still without opening a menu.
7. **Era boundaries.** Each era shows a range and a change in practice before its first record. The 2023 and 2025 overlaps are visible.
8. **Scholarly entries.** One sampled paper and one sampled product each show a date, event type, credited source and citation beside a factual claim.
9. **Rhythm.** An era break is visibly larger than an entry break. A caption is visibly closer to its figure than either break.
10. **Controlled comparison.** Each demo still shows one selected revision, one fixed question and the same three strategies in the same order.
11. **Retained bytes.** Comparing the two demo stills reveals the identical saved command and an identifiable change in the system path.
12. **Output provenance.** All three responses are readable without a tooltip. The caption identifies the replay or names the recorded run.
13. **Taxonomy.** Every occupied cell names a proposition and exhibit locator. Every unillustrated cell uses the printed empty-cell convention.
14. **Layer stack.** Every level contains literal content. The stored instruction and the current system record can be located separately.
15. **Exhibit provenance.** Each of the three exhibits visibly identifies both witnesses, their version or time, and a file, field, line or turn.
16. **Annotation precision.** Each exhibit has a note naming locators on both sides. The evidence mark covers only the compared words.
17. **Grayscale.** Confirmed, Contradicted and Unresolved remain distinguishable with color removed. A time-limited judgment still shows its cutoff.
18. **Open questions.** Each question visibly names both an existing record and the missing observation that would address it.
19. **Citation tracing.** A reviewer can match one claim's numeric citation to a full source entry by eye and find a figure's source directly under its evidence.
20. **Edges.** The phone capture contains every command, matrix label, locator and note inside the frame. The desktop capture has no cropped annotations or rows of equal-height marketing cards.
