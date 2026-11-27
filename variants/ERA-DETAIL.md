# Era detail bench: the five eras, expanded and verified

Bench file for the AI memory website (repo ~/workspace/ai-memory-site-v2/, branch design/overhaul). Built November 26, 2026, at Mert's direction to deepen the era sections of index.html, which he rejected as not enough detail and effort. This file is the bench the design work draws from. It is not site copy.

Method: candidate lists were generated with paid models (OpenAI gpt-5.5 and Anthropic claude-opus-5, plus one claude-haiku-4-5 cross-check) across multiple passes per era, including cross-provider critique passes. Model output was treated as candidates only. Every item in the era sections below was then verified against the primary source itself: the arXiv record, the project repository record, or the vendor's own announcement or documentation page. Anything that could not be verified that way is in the consolidated UNVERIFIED section at the end, with the reason. The spend log for all model calls is the last section.

Editor notes on placement and overlaps:

- MemGPT (October 2023) appears in both Era 3 and Era 4. It is the boundary item between the two eras: written in Era 3's year, and the founding document of Era 4's framework turn. The site currently places it in Era 4.
- Zep, Mem0, Sleep-time Compute, LangMem, Graphiti, and Claude app memory appear in both Era 4 and Era 5. Era 4 holds their launch records; Era 5 cites them again where the maintenance and validity argument runs through them (validity windows, offline correction, the updater as a component). The design pass should pick one primary placement per item and cross-reference from the other era rather than running two full entries.
- One date discrepancy is flagged rather than resolved: the Jev vs helper Phase 1 primary record file is headed "Run Nov 25, 2026 (evening PT)", while the experiment brief records Nov 26, 2026. Era 5 uses Nov 26, 2026, as briefed, and cites the record file as the source for the numbers.
- ChatGPT's 1 million users figure sits in UNVERIFIED (Era 2), not Key numbers: the Altman post stating it was confirmed only through its exact wording in contemporaneous secondary reports, not opened directly.

Counts across the bench: Era 1, 11 papers, 6 projects, 5 products. Era 2, 10 papers, 4 projects, 5 products. Era 3, 10 papers, 6 projects, 6 products. Era 4, 10 papers, 6 projects, 6 products. Era 5, 9 papers plus this page's own work block, 6 projects, 5 products. Every era also carries key numbers tied to primary sources and 3 unlock moments.


---

## Era 1: Knowledge written by people (to 2019)

Thesis for the era: memory lives outside the model, in stores that people write and maintain. Retention is automatic once a fact is entered. Validity is not: nothing in the store checks whether a stored fact is still true, so correctness is a maintenance job, not a property of the system.

### Defining papers


1. **WordNet: A Lexical Database for English**: George A. Miller, 1995, Communications of the ACM 38(11), pages 39 to 41.
   Claim: English words can be stored as a machine readable network of synonym sets linked by semantic relations, written and curated by lexicographers.
   Primary source: https://doi.org/10.1145/219717.219748

2. **CYC: A Large-Scale Investment in Knowledge Infrastructure**: Douglas B. Lenat, 1995, Communications of the ACM 38(11), pages 33 to 38.
   Claim: Commonsense knowledge can be hand authored into a formal logic store at large scale and reused as infrastructure across applications.
   Primary source: https://doi.org/10.1145/219717.219745

3. **Freebase: A Collaboratively Created Graph Database for Structuring Human Knowledge**: Kurt Bollacker, Colin Evans, Praveen Paritosh, Tim Sturge, Jamie Taylor, 2008, ACM SIGMOD 2008, pages 1247 to 1250.
   Claim: A collaboratively edited graph database can structure human knowledge at web scale, with community editing replacing the single expert team.
   Primary source: https://doi.org/10.1145/1376616.1376746

4. **Wikidata: A Free Collaborative Knowledgebase**: Denny Vrandečić, Markus Krötzsch, 2014, Communications of the ACM 57(10), pages 78 to 85.
   Claim: One open, collaboratively edited structured store can serve as the common source of factual data for all Wikipedia language editions and for outside reusers.
   Primary source: https://doi.org/10.1145/2629489

5. **Memory Networks**: Jason Weston, Sumit Chopra, Antoine Bordes, 2014, arXiv preprint (later ICLR 2015). Already on the site.
   Claim: A model can read and write an explicit external memory store and reason over what it stored, instead of keeping everything in its weights.
   Primary source: https://arxiv.org/abs/1410.3916

6. **Neural Turing Machines**: Alex Graves, Greg Wayne, Ivo Danihelka, 2014, arXiv preprint. Already on the site.
   Claim: A neural controller with differentiable read and write heads over an external memory matrix can learn algorithms such as copying and sorting from examples.
   Primary source: https://arxiv.org/abs/1410.5401

7. **End-To-End Memory Networks**: Sainbayar Sukhbaatar, Arthur Szlam, Jason Weston, Rob Fergus, 2015, NIPS 2015 (arXiv March 2015).
   Claim: The memory network read process can be made continuous and trained end to end with far less supervision, using repeated attention hops over the store.
   Primary source: https://arxiv.org/abs/1503.08895 (proceedings record: https://proceedings.neurips.cc/paper/2015/hash/8fb21ee7a2207526da55a679f0332de2-Abstract.html)

8. **Ask Me Anything: Dynamic Memory Networks for Natural Language Processing**: Ankit Kumar, Ozan Irsoy, Peter Ondruska, Mohit Iyyer, James Bradbury, Ishaan Gulrajani, Victor Zhong, Romain Paulus, Richard Socher, 2016, ICML 2016 (arXiv June 2015).
   Claim: An episodic memory module that updates over the input in several passes improves question answering across tasks with one architecture.
   Primary source: https://arxiv.org/abs/1506.07285 (proceedings record: https://proceedings.mlr.press/v48/kumar16.html)

9. **Key-Value Memory Networks for Directly Reading Documents**: Alexander Miller, Adam Fisch, Jesse Dodge, Amir-Hossein Karimi, Antoine Bordes, Jason Weston, 2016, EMNLP 2016.
   Claim: Splitting the store into keys used for addressing and values used for reading lets a learned memory read documents and knowledge base entries directly.
   Primary source: https://arxiv.org/abs/1606.03126 (proceedings record: https://aclanthology.org/D16-1147/)

10. **Hybrid computing using a neural network with dynamic external memory**: Alex Graves, Greg Wayne, Malcolm Reynolds, Tim Harley, Ivo Danihelka, Agnieszka Grabska-Barwińska, Sergio Gómez Colmenarejo, Edward Grefenstette, Tiago Ramalho, John Agapiou, Adrià Puigdomènech Badia, Karl Moritz Hermann, Yori Zwols, Georg Ostrovski, Adam Cain, Helen King, Christopher Summerfield, Phil Blunsom, Koray Kavukcuoglu, Demis Hassabis, 2016, Nature 538, pages 471 to 476. The system is the Differentiable Neural Computer.
    Claim: A neural network with a learned, content addressable external memory with dynamic allocation can solve reasoning tasks, such as graph traversal and question answering, that fixed memory architectures could not.
    Primary source: https://doi.org/10.1038/nature20101
    Note: this paper has no arXiv version. The arXiv ID 1605.06265 sometimes attached to it belongs to a different paper (Julien Mairal, End-to-End Kernel Learning, 2016), verified against the arXiv API in this pass.

11. **Neural Episodic Control**: Alexander Pritzel, Benigno Uria, Sriram Srinivasan, Adrià Puigdomènech, Oriol Vinyals, Demis Hassabis, Daan Wierstra, Charles Blundell, 2017, ICML 2017.
    Claim: A differentiable dictionary of past states and their values lets a reinforcement learning agent reuse single experiences quickly, sharply improving data efficiency.
    Primary source: https://arxiv.org/abs/1703.01988 (proceedings record: https://proceedings.mlr.press/v70/pritzel17a.html)

### Defining projects


1. **Cyc**: MCC, later Cycorp; led by Douglas Lenat. Reference description: Lenat, Communications of the ACM, 1995.
   What it did: the largest hand built commonsense knowledge base of the era: concepts and assertions authored by people in a formal representation language (CycL), served by an inference engine, and licensed as reusable knowledge infrastructure.
   Primary source: https://doi.org/10.1145/219717.219745

2. **WordNet**: Princeton University, George A. Miller and the Cognitive Science Laboratory. Reference description: Miller, Communications of the ACM, 1995.
   What it did: a lexical database of English in which nouns, verbs, adjectives and adverbs are grouped into synonym sets (synsets) linked by conceptual and lexical relations, built for use under program control.
   Primary source: https://wordnet.princeton.edu/

3. **ConceptNet**: MIT Media Lab; Hugo Liu, Push Singh, later Robyn Speer and Catherine Havasi. Reference description: Liu and Singh, BT Technology Journal, 2004 (DOI 10.1023/B:BTTJ.0000047600.45421.6d).
   What it did: a commonsense knowledge graph grown from the Open Mind Common Sense crowdsourcing project, which the project site states was launched in 1999 at the MIT Media Lab, later merged with other open knowledge sources.
   Primary sources: https://conceptnet.io/ and https://github.com/commonsense/conceptnet5

4. **DBpedia**: started 2007 by Sören Auer and Jens Lehmann (University of Leipzig) and Christian Bizer (FU Berlin), with OpenLink Software; stated on the project's own about page.
   What it did: extracted the structured content of Wikipedia infoboxes into RDF and published it as queryable linked open data, turning an encyclopedia written for readers into a knowledge base for machines.
   Primary sources: https://www.dbpedia.org/about/ and https://doi.org/10.1007/978-3-540-76298-0_52

5. **Wikidata**: Wikimedia Deutschland, launched October 29, 2012 (launch date stated by Wikimedia Deutschland on its own blog).
   What it did: a free, collaboratively edited structured knowledge base that centralised the factual data behind Wikipedia, with statements carrying references and qualifiers, editable by anyone.
   Primary sources: https://blog.wikimedia.de/en/2022/10/27/wikidata-birthday-interview/ and https://doi.org/10.1145/2629489

6. **Soar**: John E. Laird, Allen Newell, Paul S. Rosenbloom; Carnegie Mellon University and later the University of Michigan. Reference description: Artificial Intelligence 33, 1987, pages 1 to 64.
   What it did: a cognitive architecture in which long term knowledge is held as production rules in procedural memory, plus semantic and episodic stores in later versions, and new rules are learned by chunking. It is the era's clearest case of an architecture that keeps what it learns and never re checks it.
   Primary sources: https://github.com/SoarGroup/Soar and https://doi.org/10.1016/0004-3702(87)90050-6

### Defining products


1. **Wolfram Alpha**: Wolfram Research. Officially launched May 18, 2009 (Wolfram announcements archive; launch history in Stephen Wolfram's own account).
   Memory behavior shipped: answers computed from a curated internal knowledge base of structured data and algorithms, maintained by the vendor, instead of a list of retrieved documents. If the stored data is stale, the computed answer is wrong with full confidence.
   Primary sources: https://announcements.wolfram.com/older/ and https://writings.stephenwolfram.com/2019/05/wolframalpha-at-10/

2. **IBM Watson, Jeopardy! configuration**: IBM. Televised matches February 2011; IBM's own history page records the outcome.
   Memory behavior shipped: a question answering system that played from knowledge ingested and stored before the match, scored candidate answers by confidence, and still produced a stored, confident looking error: it answered "Toronto" to a US Cities Final Jeopardy clue, with its low confidence visible on air.
   Primary source: https://www.ibm.com/history/watson-jeopardy

3. **Siri**: Apple. Announced October 4, 2011 in the iPhone 4S press release; shipped on iPhone 4S that month.
   Memory behavior shipped: the first mass market assistant that stored and reused facts about the user: it resolved "Mom" through the address book, kept reminders and notes, and used current location as standing context. The stored personal facts persist until the user edits them; the assistant does not re verify them.
   Primary source: https://www.apple.com/newsroom/2011/10/04Apple-Launches-iPhone-4S-iOS-5-iCloud/

4. **Google Knowledge Graph**: Google. Launched May 16, 2012 (Google's own announcement post, Amit Singhal).
   Memory behavior shipped: search results began to be answered from an entity store rather than matched documents: a stored object with stored facts about it, surfaced in knowledge panels. Google stated the graph was rooted in public sources including Freebase, Wikipedia and the CIA World Factbook.
   Primary source: https://blog.google/products-and-platforms/products/search/introducing-knowledge-graph-things-not/

5. **Amazon Echo and Alexa**: Amazon. Introduced November 2014 on an invitation only basis; general availability announced June 23, 2015, shipping July 14, 2015 at $179.99 (Amazon press release).
   Memory behavior shipped: a household assistant whose state lives in the cloud under the customer's account: it answers from stored knowledge and connected services, keeps the household's lists, alarms and preferences, and gains new stored capabilities server side over time. What it retains is whatever the account holds; it does not flag stored items that have gone stale.
   Primary source: https://press.aboutamazon.com/2015/6/amazon-echo-now-available-to-all-customers

### Key numbers


1. Knowledge Graph at launch, May 16, 2012: more than 500 million objects and more than 3.5 billion facts about and relationships between those objects. Source: Google's launch post. https://blog.google/products-and-platforms/products/search/introducing-knowledge-graph-things-not/

2. Watson's Jeopardy! result, February 2011: Watson $77,147, Ken Jennings $24,000, Brad Rutter $21,600, over two matches. Source: IBM's own history page. https://www.ibm.com/history/watson-jeopardy

3. WordNet size: 117,000 synsets, per Princeton's WordNet site (current published figure for the database). Source: https://wordnet.princeton.edu/

4. Wolfram Alpha at launch, May 2009: nearly 6 million lines of Mathematica code, running on about 10,000 processor cores. Source: Stephen Wolfram's launch post, May 15, 2009. https://writings.stephenwolfram.com/2009/05/wolframalpha-is-launching-made-possible-by-mathematica/

### Unlocks


1. **The knowledge base becomes a separate artifact (1995).** WordNet and Cyc, described side by side in the same issue of Communications of the ACM, treat knowledge as a durable store that lives outside any single program: written once by people, versioned, licensed and reused. Once knowledge is an artifact, keeping it is free and keeping it true is a permanent editorial cost. That split is the era.

2. **Things, not strings (2008 to 2012).** Freebase showed a collaboratively edited graph of entities could be built at web scale; Google's Knowledge Graph then made entity resolution the default front door to search. Memory stopped being a file a program consulted and became infrastructure every answer was drawn from, which multiplied the reach of every stored error by the same factor.

3. **Memory becomes differentiable (October 2014).** Memory Networks and Neural Turing Machines, posted to arXiv within days of each other, kept the store outside the model but made reading and writing to it learnable. The hand written store did not disappear; what changed is who writes to memory. From here on, the writer is increasingly the system itself, which is where the next era starts. Note the scale gap at the time: the 2014 learned stores held toy amounts of data next to the hand built bases above, which is why this belongs to Era 1 as pre history, not as its replacement.

---

## Era 2: Memory is the context window (2020-2022)

Thesis tie: in this era the model keeps nothing between calls. Whatever is in the prompt is retained perfectly for that call and gone after it. Retrieval adds an external index the prompt can pull from, but nothing in the pattern checks whether what was retrieved, or what the user asserted in context, is still valid. Retention is automatic. Validity is not.

### Defining papers


1. Language Models are Few-Shot Learners (GPT-3). Tom B. Brown, Benjamin Mann, Nick Ryder, Melanie Subbiah, Jared Kaplan, et al. 2020. NeurIPS 2020, arXiv May 28, 2020. Claim: a 175 billion parameter model performs new tasks from a few examples placed in the prompt, with no gradient updates, so the context window itself becomes the task memory. Source: https://arxiv.org/abs/2005.14165
2. REALM: Retrieval-Augmented Language Model Pre-Training. Kelvin Guu, Kenton Lee, Zora Tung, Panupong Pasupat, Ming-Wei Chang. 2020. ICML 2020 (PMLR 119), arXiv February 10, 2020. Claim: pre-training can include a learned retriever over a corpus such as Wikipedia, so knowledge lives in a modular external store instead of only in parameters. Source: https://arxiv.org/abs/2002.08909 and https://proceedings.mlr.press/v119/guu20a.html
3. Dense Passage Retrieval for Open-Domain Question Answering (DPR). Vladimir Karpukhin, Barlas Oguz, Sewon Min, Patrick Lewis, Ledell Wu, Sergey Edunov, Danqi Chen, Wen-tau Yih. 2020. EMNLP 2020, arXiv April 10, 2020. Claim: dense dual encoder retrieval alone beats a strong Lucene BM25 system by 9 to 19 points absolute in top 20 passage retrieval accuracy, making learned embeddings the default way to fetch memory into context. Source: https://arxiv.org/abs/2004.04906
4. Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks (RAG). Patrick Lewis, Ethan Perez, Aleksandra Piktus, Fabio Petroni, Vladimir Karpukhin, et al. 2020. NeurIPS 2020, arXiv May 22, 2020. Claim: combining parametric memory in weights with non-parametric memory in an external index gives generation models access to knowledge they can update and cite, which pure parametric models lack. Source: https://arxiv.org/abs/2005.11401
5. ColBERT: Efficient and Effective Passage Search via Contextualized Late Interaction over BERT. Omar Khattab, Matei Zaharia. 2020. SIGIR 2020, arXiv April 27, 2020. Claim: late interaction between separately encoded query and document tokens keeps fine grained matching quality while making large scale passage search fast enough to serve as a memory layer. Source: https://arxiv.org/abs/2004.12832
6. Leveraging Passage Retrieval with Generative Models for Open Domain Question Answering (Fusion-in-Decoder). Gautier Izacard, Edouard Grave. 2020. arXiv preprint, July 2, 2020. Claim: a generative reader that fuses many retrieved passages in the decoder reaches state of the art on Natural Questions and TriviaQA, and improves as more passages are stuffed into context. Source: https://arxiv.org/abs/2007.01282
7. Improving Language Models by Retrieving from Trillions of Tokens (RETRO). Sebastian Borgeaud, Arthur Mensch, Jordan Hoffmann, Trevor Cai, et al. 2021 (arXiv December 8, 2021). ICML 2022. Claim: with a 2 trillion token retrieval database, RETRO matches GPT-3 and Jurassic-1 on the Pile with 25 times fewer parameters, so an external index can substitute for parameter memory at scale. Source: https://arxiv.org/abs/2112.04426
8. Training Language Models to Follow Instructions with Human Feedback (InstructGPT). Long Ouyang, Jeff Wu, Xu Jiang, Diogo Almeida, et al. 2022. arXiv preprint, March 4, 2022. Claim: fine-tuning with human feedback makes models actually follow what the user puts in the prompt; the 1.3 billion parameter InstructGPT was preferred over the 175 billion parameter GPT-3 in human evaluations. Source: https://arxiv.org/abs/2203.02155
9. Memorizing Transformers. Yuhuai Wu, Markus N. Rabe, DeLesley Hutchins, Christian Szegedy. 2022. ICLR 2022 (spotlight), arXiv March 16, 2022. Claim: an approximate kNN lookup into a non-differentiable memory of past key value pairs lets a model memorize new data at inference time, with gains holding as memory grows to 262K tokens. Source: https://arxiv.org/abs/2203.08913
10. Atlas: Few-shot Learning with Retrieval Augmented Language Models. Gautier Izacard, Patrick Lewis, Maria Lomeli, Lucas Hosseini, Fabio Petroni, et al. 2022. arXiv preprint, August 5, 2022. Claim: a retrieval augmented model pre-trained for few-shot use reaches over 42 percent accuracy on Natural Questions with only 64 examples, and its document index can be updated without retraining the model. Source: https://arxiv.org/abs/2208.03299

### Defining projects


1. LangChain. Harrison Chase and contributors. 2022. Repo created October 17, 2022 per GitHub API. What it did: gave developers composable chains, prompts, indexes, and memory components for building LLM applications, and became the default scaffolding for retrieval into context. Source: https://github.com/langchain-ai/langchain
2. GPT Index, later renamed LlamaIndex. Jerry Liu and contributors, run-llama. 2022. Repo created November 2, 2022 per GitHub API. What it did: built data structures and indexes specifically so private documents could be loaded, indexed, and fed into an LLM context window. Note: the November 2022 project name was GPT Index; the LlamaIndex name came later. Source: https://github.com/run-llama/llama_index
3. Qdrant. Qdrant team. 2020. Repo created May 30, 2020 per GitHub API. What it did: an open source vector database and search engine, giving retrieval pipelines a purpose built store for embeddings instead of a flat index file. Source: https://github.com/qdrant/qdrant
4. pgvector. Andrew Kane. 2021. Repo created April 20, 2021 per GitHub API. What it did: added open source vector similarity search to Postgres, making the existing database the memory store for embeddings rather than a new dedicated system. Source: https://github.com/pgvector/pgvector

### Defining products


1. OpenAI API (GPT-3 API). OpenAI. Launched June 11, 2020, private beta. Memory behavior shipped: a general purpose text in, text out interface where the caller programs the model by showing it a few examples in the prompt; the prompt is the only state, and nothing persists between calls. Source: https://openai.com/index/openai-api/ (page dated June 11, 2020, verified on the OpenAI site)
2. GitHub Copilot. GitHub with OpenAI. Technical preview launched June 29, 2021. Memory behavior shipped: an editor assistant powered by OpenAI Codex that draws context from the code the user is working on and suggests whole lines or entire functions; the open file and surrounding code act as its memory. Source: https://github.blog/news-insights/product-news/introducing-github-copilot-ai-pair-programmer/ (published June 29, 2021)
3. OpenAI Embeddings endpoint (text and code embeddings). OpenAI. January 2022. Memory behavior shipped: a single API call turns text or code into a vector that other systems can store, compare, and retrieve, which made the embed, store, retrieve, stuff into prompt workflow a standard product pattern. The announcement reports a 20 percent relative improvement in code search over prior models. Source: https://openai.com/index/introducing-text-and-code-embeddings/
4. Notion AI. Notion (Notion Labs). Private alpha announced November 16, 2022. Memory behavior shipped: a writing assistant inside the user workspace that drafts, brainstorms, edits, and summarizes the content already in Notion pages, two weeks before ChatGPT launched. Source: https://www.notion.com/blog/introducing-notion-ai (published November 16, 2022)
5. ChatGPT. OpenAI. Launched November 30, 2022. Memory behavior shipped: a conversational interface on an instruction tuned model where the running conversation is the memory; context carries within a session and nothing carries across sessions. Source: https://openai.com/index/chatgpt/ (page dated November 30, 2022, verified on the OpenAI site)

### Key numbers


- 175 billion parameters: GPT-3 size, stated in the paper abstract as 10 times more than any previous non-sparse language model. Source: https://arxiv.org/abs/2005.14165
- 9 to 19 points: DPR improvement over a strong Lucene BM25 system in top 20 passage retrieval accuracy, absolute, across open domain QA datasets. Source: https://arxiv.org/abs/2004.04906
- 4 to 16 points: REALM improvement in absolute accuracy over all previous methods on three open domain QA benchmarks, per the ICML 2020 proceedings abstract. Source: https://proceedings.mlr.press/v119/guu20a.html
- 2 trillion tokens: size of the RETRO retrieval database; RETRO matched GPT-3 and Jurassic-1 on the Pile with 25 times fewer parameters. Source: https://arxiv.org/abs/2112.04426
- 262K tokens: largest memory size tested in Memorizing Transformers, with performance still improving as memory grew. Source: https://arxiv.org/abs/2203.08913
- 1.3B preferred over 175B: outputs from the 1.3 billion parameter InstructGPT model were preferred to outputs from the 175 billion parameter GPT-3 in human evaluations, despite 100 times fewer parameters. Source: https://arxiv.org/abs/2203.02155
- Over 42 percent on Natural Questions with 64 examples: Atlas result, outperforming a 540 billion parameter model by 3 points with 50 times fewer parameters. Source: https://arxiv.org/abs/2208.03299
- 20 percent relative improvement in code search: OpenAI claim for its January 2022 embeddings over top prior models, from the vendor announcement. Source: https://openai.com/index/introducing-text-and-code-embeddings/

### Unlocks


1. The prompt is the program (2020). GPT-3 showed a task could be specified entirely by examples and instructions inside the context window, with no weight update. Memory and programming became the same act, and both lasted exactly as long as the context did.
2. Memory splits from parameters (2020 to 2021). REALM, DPR, and RAG showed knowledge could live in an external index that is searched at inference time and updated without retraining. That is the era bridge to every later memory system, and it carries the thesis problem with it: the index returns what is similar, not what is currently true, and nothing in the pattern checks validity or provenance before the retrieved text is treated as fact inside the prompt.
3. Instruction tuning plus a chat surface made context memory a mass product (2022). InstructGPT made models reliably follow the instructions held in context, and ChatGPT put that behavior in a free consumer chat interface on November 30, 2022. After that, the context window was no longer a research abstraction; it was where hundreds of millions of people experienced machine memory, including its failure mode of confidently retaining whatever was said earlier in the conversation.

---

## Era 3: Agents start keeping their own notes (2023)

Scope note: 2023 is the year the agent becomes the writer of its own memory. The research systems store experience records, written reflections, episodic buffers, and executable skill libraries, and they learn from those stores without weight updates. Consumer products lagged. The only user controlled persistent text in a mainstream product was a hand written instruction block. Everything below was checked against the primary source named in each entry: the arXiv record, the project repository, or the vendor announcement.

### Defining papers


1. **ReAct: Synergizing Reasoning and Acting in Language Models**. Shunyu Yao, Jeffrey Zhao, Dian Yu, Nan Du, Izhak Shafran, Karthik Narasimhan, Yuan Cao. 2023, ICLR (arXiv version first posted October 2022). Claim: interleaved reasoning traces, actions, and observations create the trajectory format that later agents store and reread as episodic records. Source: https://arxiv.org/abs/2210.03629
2. **Generative Agents: Interactive Simulacra of Human Behavior**. Joon Sung Park, Joseph C. O'Brien, Carrie J. Cai, Meredith Ringel Morris, Percy Liang, Michael S. Bernstein. 2023, UIST 2023. Claim: a natural language memory stream plus periodic reflection and retrieval by relevance, recency, and importance produces believable behavior over days. Source: https://arxiv.org/abs/2304.03442
3. **Reflexion: Language Agents with Verbal Reinforcement Learning**. Noah Shinn, Federico Cassano, Edward Berman, Ashwin Gopinath, Karthik Narasimhan, Shunyu Yao. 2023, NeurIPS 2023. Claim: an agent that writes a verbal reflection on its failure and keeps that text in an episodic memory buffer improves on the next trial with no weight update. Source: https://arxiv.org/abs/2303.11366
4. **Voyager: An Open-Ended Embodied Agent with Large Language Models**. Guanzhi Wang, Yuqi Xie, Yunfan Jiang, Ajay Mandlekar, Chaowei Xiao, Yuke Zhu, Linxi Fan, Anima Anandkumar. 2023, arXiv preprint. Claim: an ever growing library of executable code skills, written by the agent itself, is a reusable procedural memory that transfers to new worlds. Source: https://arxiv.org/abs/2305.16291
5. **MemoryBank: Enhancing Large Language Models with Long-Term Memory**. Wanjun Zhong, Lianghong Guo, Qiqi Gao, He Ye, Yanlin Wang. 2023, arXiv; proceedings of AAAI 2024, volume 38. Claim: a long term memory store that updates continuously, synthesizes a user portrait, and forgets on an Ebbinghaus forgetting curve gives a companion chatbot durable recall of past interactions. Source: https://arxiv.org/abs/2305.10250
6. **Ghost in the Minecraft: Generally Capable Agents for Open-World Environments via Large Language Models with Text-based Knowledge and Memory (GITM)**. Xizhou Zhu, Yuntao Chen, Hao Tian, Chenxin Tao, Weijie Su, Chenyu Yang, Gao Huang, Bin Li, Lewei Lu, Xiaogang Wang, Yu Qiao, Zhaoxiang Zhang, Jifeng Dai. 2023, arXiv preprint. Claim: text based knowledge and memory of successful plans, rather than trained controllers, is enough to complete the full Minecraft technology tree. Source: https://arxiv.org/abs/2305.17144
7. **ChatDB: Augmenting LLMs with Databases as Their Symbolic Memory**. Chenxu Hu, Jie Fu, Chenzhuang Du, Simian Luo, Junbo Zhao, Hang Zhao. 2023, arXiv preprint. Claim: a database the model reads and writes through SQL is a symbolic memory that avoids the error accumulation of purely neural recall. Source: https://arxiv.org/abs/2306.03901
8. **ExpeL: LLM Agents Are Experiential Learners**. Andrew Zhao, Daniel Huang, Quentin Xu, Matthieu Lin, Yong-Jin Liu, Gao Huang. 2023, arXiv; AAAI 2024. Claim: an agent that autonomously collects its own trajectories and distills them into natural language insights, then recalls those insights at test time, learns from experience with no parameter updates. Source: https://arxiv.org/abs/2308.10144
9. **Cognitive Architectures for Language Agents (CoALA)**. Theodore R. Sumers, Shunyu Yao, Karthik Narasimhan, Thomas L. Griffiths. 2023, arXiv; TMLR camera ready version recorded on the arXiv entry. Claim: language agents should be described as a working memory, an episodic memory, a semantic memory, and a procedural memory, with explicit actions that read and write each store. Source: https://arxiv.org/abs/2309.02427
10. **MemGPT: Towards LLMs as Operating Systems**. Charles Packer, Sarah Wooders, Kevin Lin, Vivian Fang, Shishir G. Patil, Ion Stoica, Joseph E. Gonzalez. 2023, arXiv preprint. Claim: virtual context management, where the model pages text between a small working context and larger external tiers, makes a fixed context window behave like a much larger memory. Source: https://arxiv.org/abs/2310.08560

### Defining projects


1. **Generative Agents code release**. Joon Sung Park and coauthors. Repository created July 23, 2023. What it did: published the Smallville simulation and the memory stream, reflection, and planning architecture from the paper, so anyone could run agents that keep their own records. Repo: https://github.com/joonspk-research/generative_agents
2. **AutoGPT**. Significant Gravitas. Repository created March 16, 2023. What it did: the first widely run autonomous GPT-4 agent loop; its 2023 documentation lists long term and short term memory management as a headline feature, with pluggable memory backends (local files, Redis, Pinecone) and memory pre seeding. Repo: https://github.com/Significant-Gravitas/AutoGPT
3. **BabyAGI**. Yohei Nakajima. Repository created April 3, 2023; the original task driven agent script was shared March 28, 2023, per the project archive. What it did: a minimal task loop that creates, prioritizes, and executes tasks, storing each task result in a vector database (Chroma or Weaviate in the archived version) and retrieving those results as context for the next tasks. Repo: https://github.com/yoheinakajima/babyagi
4. **Voyager code release**. MineDojo team. Repository created May 25, 2023. What it did: open sourced the Minecraft agent and its self written skill library, making the skill library pattern inspectable and reusable. Repo: https://github.com/MineDojo/Voyager
5. **Microsoft Semantic Kernel**. Microsoft. Repository created February 27, 2023. What it did: an SDK for adding LLM capabilities to applications, built around plugins, planners, and memory connectors, which carried agent memory patterns into enterprise software development. Repo: https://github.com/microsoft/semantic-kernel
6. **MemGPT, later renamed Letta**. Charles Packer and coauthors. Repository created October 11, 2023. What it did: the implementation of the MemGPT paper; the repository now describes itself as a platform for stateful agents with advanced memory that can learn and self improve over time, with the agent itself issuing memory reads, writes, and edits. Repo: https://github.com/letta-ai/letta

### Defining products


1. **New Bing and Bing Chat**. Microsoft. Launched in limited preview February 7, 2023. Memory behavior shipped: none that persisted across sessions at launch; answers were grounded in live search results inside a single session. Microsoft added chat history and persistent chats inside Edge in its May 4, 2023 update. Source: https://blogs.microsoft.com/blog/2023/02/07/reinventing-search-with-a-new-ai-powered-microsoft-bing-and-edge-your-copilot-for-the-web/
2. **Microsoft 365 Copilot**. Microsoft. Announced March 16, 2023, in testing with 20 customers at announcement. Memory behavior shipped: grounding in the Microsoft Graph, meaning retrieval over the organization data a user already had (calendar, emails, chats, documents, meetings, contacts). It read existing records; it did not write an agent memory of its own. Source: http://blogs.microsoft.com/blog/2023/03/16/introducing-microsoft-365-copilot-your-copilot-for-work/?ref=emergentmind
3. **ChatGPT plugins, including the retrieval plugin**. OpenAI. Announced March 23, 2023. Memory behavior shipped: plugins let ChatGPT call external services; the open source retrieval plugin let it search a self hosted vector database of personal or organizational documents and add the best matching snippets into the current session. Retrieval into a session, not a persistent memory the agent maintains. Source: https://openai.com/index/chatgpt-plugins/
4. **Claude 2**. Anthropic. Released July 11, 2023. Memory behavior shipped: no cross session memory; the offer was context size instead, up to 100K tokens in a single prompt, so a user could hand the model a book length document inside one conversation. Source: https://www.anthropic.com/news/claude-2
5. **Custom instructions for ChatGPT**. OpenAI. Released July 20, 2023. Memory behavior shipped: two hand written text fields, one for what ChatGPT should know about the user and one for how it should respond, applied to every new conversation. This was the only user controlled persistent text in a mainstream consumer product in 2023, and the user, not the agent, wrote it. Source: https://openai.com/index/custom-instructions-for-chatgpt/
6. **Assistants API**. OpenAI. Announced at DevDay, November 6, 2023. Memory behavior shipped: persistent and, in OpenAI wording, infinitely long threads, so developers could hand thread state management to OpenAI and work around context window limits, plus a managed Retrieval tool over uploaded documents. The first productized persistent conversation state from a major vendor, aimed at developers rather than consumers. Source: https://openai.com/index/new-models-and-developer-products-announced-at-devday/

### Key numbers


- Reflexion reached 91 percent pass@1 on the HumanEval coding benchmark, against 80 percent for the GPT-4 baseline named in the same abstract. Source: NeurIPS 2023 proceedings abstract, https://proceedings.neurips.cc/paper_files/paper/2023/hash/1b44b878bb782e6954cd888628510e90-Abstract.html
- Voyager obtained 3.3 times more unique items, traveled 2.3 times longer distances, and unlocked tech tree milestones up to 15.3 times faster than the prior state of the art in Minecraft. Source: paper abstract, https://arxiv.org/abs/2305.16291
- Generative Agents populated its sandbox town with 25 agents, each keeping a complete natural language record of its own experiences. Source: paper abstract, https://arxiv.org/abs/2304.03442
- GITM improved success rate by 47.5 percent over previous methods on its Minecraft task set and was the first agent to procure all items in the Minecraft Overworld technology tree, with no GPU training. Source: paper abstract, https://arxiv.org/abs/2305.17144
- Claude 2 accepted up to 100K tokens per prompt at launch, which Anthropic framed as hundreds of pages of documentation or a whole book inside one prompt. Source: https://www.anthropic.com/news/claude-2
- Custom instructions gave each of its two fields a 1,500 character limit in the 2023 version, which is the entire size of the persistent memory a ChatGPT user controlled that year. Source: OpenAI help center, https://help.openai.com/en/articles/8096356-chatgpt-custom-instructions
- Microsoft reported that in the first 90 days of the new Bing, customers had engaged in over half a billion chats. Source: Microsoft blog, May 4, 2023, https://blogs.microsoft.com/blog/2023/05/04/announcing-the-next-wave-of-ai-innovation-with-microsoft-bing-and-edge/
- Microsoft 365 Copilot was being tested with 20 customers at its March 16, 2023 announcement, so enterprise grounding in existing company data reached production users before any consumer agent memory did. Source: Microsoft blog, March 16, 2023, http://blogs.microsoft.com/blog/2023/03/16/introducing-microsoft-365-copilot-your-copilot-for-work/?ref=emergentmind

### Unlocks


1. **A reflection is a policy written in plain text.** Reflexion and Generative Agents showed in the same season that a short self written note about what went wrong, stored and reread, changes later behavior as reliably as a training signal, with no gradient step. Retention of the note is automatic once it is written. Whether the note is true, or still true, is not checked by anything. That gap is the era problem the rest of the site tracks.
2. **Experience becomes an asset the agent accumulates.** Voyager skill libraries and the ExpeL experience pool turned past episodes into reusable code and reusable lessons that transfer to new tasks and new worlds. Learning stopped meaning a new model version and started meaning a bigger, older notebook, which also means a notebook that can quietly contain stale or wrong entries.
3. **Memory becomes a managed system, not a bigger window.** CoALA named the separate stores, and MemGPT built the pager: the model itself decides what to keep in context, what to page out, and what to recall. In the same year, products answered the memory problem with context size (Claude 2 at 100K tokens) and with retrieval over data written for other purposes (Microsoft Graph, the retrieval plugin). The research line and the product line split here, and the split is visible in the dates above.

---

## Era 4: Memory becomes a framework, then a feature (2023-2025)

Thesis for the era: after an update, retention is automatic and validity is not. Memory stops being only a longer context window and becomes a managed store with writes, updates, deletes, validity windows, benchmarks, and finally a consumer setting.

### Defining papers


1. MemGPT: Towards LLMs as Operating Systems. Charles Packer, Sarah Wooders, Kevin Lin, Vivian Fang, Shishir G. Patil, Ion Stoica, Joseph E. Gonzalez. 2023. arXiv. Claim: virtual context management, modeled on operating system memory tiers, gives an LLM the appearance of context larger than its window. Primary source: https://arxiv.org/abs/2310.08560
2. Evaluating Very Long-Term Conversational Memory of LLM Agents (LoCoMo). Adyasha Maharana, Dong-Ho Lee, Sergey Tulyakov, Mohit Bansal, Francesco Barbieri, Yuwei Fang. 2024. arXiv. Claim: a benchmark of very long-term conversations shows LLMs struggle with long-range temporal and causal dynamics, and long context or RAG still lag human performance. Primary source: https://arxiv.org/abs/2402.17753
3. A Human-Inspired Reading Agent with Gist Memory of Very Long Contexts (ReadAgent). Kuang-Huei Lee, Xinyun Chen, Hiroki Furuta, John Canny, Ian Fischer. 2024. arXiv. Claim: grouping, compressing into gist memories, and looking passages back up raises effective context length up to 20x in the reported experiments. Primary source: https://arxiv.org/abs/2402.09727
4. HippoRAG: Neurobiologically Inspired Long-Term Memory for Large Language Models. Bernal Jimenez Gutierrez, Yiheng Shu, Yu Gu, Michihiro Yasunaga, Yu Su. 2024. NeurIPS 2024 (per arXiv comment). Claim: a hippocampal indexing inspired retrieval framework, using a knowledge graph and Personalized PageRank, integrates new knowledge better than plain RAG. Primary source: https://arxiv.org/abs/2405.14831 . Follow-on verified in the same pass: From RAG to Memory: Non-Parametric Continual Learning for Large Language Models (HippoRAG 2), same lead authors, 2025, ICML 2025 (per arXiv comment), https://arxiv.org/abs/2502.14802
5. LongMemEval: Benchmarking Chat Assistants on Long-Term Interactive Memory. Di Wu, Hongwei Wang, Wenhao Yu, Yuwei Zhang, Kai-Wei Chang, Dong Yu. 2024. ICLR 2025. Claim: 500 questions across five abilities (information extraction, multi-session reasoning, temporal reasoning, knowledge updates, abstention) expose a 30 percent accuracy drop in commercial and long-context systems over sustained interactions. Primary source: https://arxiv.org/abs/2410.10813
6. Zep: A Temporal Knowledge Graph Architecture for Agent Memory. Preston Rasmussen, Pavlo Paliychuk, Travis Beauvais, Jack Ryan, Daniel Chalef. 2025. arXiv (vendor paper, Zep). Claim: Graphiti, a temporally aware knowledge graph engine, keeps historical relationships while new facts arrive, so a fact can be superseded without erasing its past validity. Primary source: https://arxiv.org/abs/2501.13956
7. A-MEM: Agentic Memory for LLM Agents. Wujiang Xu, Zujie Liang, Kai Mei, Hang Gao, Juntao Tan, Yongfeng Zhang. 2025. NeurIPS 2025 (per arXiv comment). Claim: a Zettelkasten style agentic memory dynamically creates notes, links, and structure instead of using fixed store operations. Primary source: https://arxiv.org/abs/2502.12110
8. Sleep-time Compute: Beyond Inference Scaling at Test-time. Kevin Lin, Charlie Snell, Yu Wang, Charles Packer, Sarah Wooders, Ion Stoica, Joseph E. Gonzalez. 2025. arXiv (Letta and UC Berkeley authors). Claim: letting a model think offline about a context before queries arrive cuts the test-time compute needed for the same accuracy by about 5x on the modified tasks reported. Primary source: https://arxiv.org/abs/2504.13171
9. Mem0: Building Production-Ready AI Agents with Scalable Long-Term Memory. Prateek Chhikara, Dev Khant, Saket Aryan, Taranjeet Singh, Deshraj Yadav. 2025. arXiv (vendor paper, Mem0). Claim: dynamically extracting, consolidating, and retrieving salient facts at write time, with add, update, and delete decisions, beats full-context and RAG baselines on LoCoMo in the vendor-reported results. Primary source: https://arxiv.org/abs/2504.19413
10. Evaluating Memory in LLM Agents via Incremental Multi-Turn Interactions (MemoryAgentBench). Yuanzhe Hu, Yu Wang, Julian McAuley. 2025. arXiv. Claim: memory agents need four competencies, accurate retrieval, test-time learning, long-range understanding, and selective forgetting, and current methods fall short on all four together. Primary source: https://arxiv.org/abs/2507.05257

Also verified in this pass, not counted in the ten: Larimar: Large Language Models with Episodic Memory Control, Payel Das et al, 2024, ICML 2024 (per arXiv comment), one-shot episodic updates without retraining, with 8 to 10x speedups reported in the abstract. Primary source: https://arxiv.org/abs/2403.11901

### Defining projects


1. Letta (originally MemGPT). Letta AI and UC Berkeley authors of MemGPT. Repo created 2023-10-11 (GitHub API). What it did: turned MemGPT tiered memory into a platform for stateful agents with persistent memory blocks. Repo: https://github.com/letta-ai/letta
2. Mem0. Mem0 AI. Repo created 2023-06-20 (GitHub API). What it did: a drop-in memory layer for agents and apps that extracts and stores salient facts from conversations for later retrieval. Repo: https://github.com/mem0ai/mem0
3. Graphiti. Zep (getzep). Repo created 2024-08-08 (GitHub API). What it did: builds real-time, temporally aware knowledge graphs for agent memory, the open engine under Zep. Repo: https://github.com/getzep/graphiti
4. Cognee. Topoteretes. Repo created 2023-08-16 (GitHub API; note this corrects the 2024 date in the candidate seed). What it did: an open source AI memory platform that gives agents persistent long-term memory built from their data. Repo: https://github.com/topoteretes/cognee
5. LangMem. LangChain AI. Repo created 2025-01-21 (GitHub API). What it did: an SDK layer for adding long-term memory to LangGraph agents, sitting on the LangGraph store. Repo: https://github.com/langchain-ai/langmem
6. A-Mem. AGI Research (agiresearch). Repo created 2025-02-25 (GitHub API). What it did: reference implementation of the A-MEM agentic memory paper, with Zettelkasten style linked memory notes. Repo: https://github.com/agiresearch/A-mem

### Defining products


1. Memory for ChatGPT. OpenAI. Announced as a test on Feb 13, 2024; made available to Free, Plus, Team, and Enterprise users on Sep 5, 2024 (dates on the OpenAI page). What it shipped: ChatGPT could remember things discussed across chats, users could tell it to remember or forget, and manage memories in settings. Primary source: https://openai.com/index/memory-and-new-controls-for-chatgpt/
2. ChatGPT memory expansion, referencing all past chats. OpenAI. Apr 10, 2025 update (on the same OpenAI page). What it shipped: in addition to saved memories, ChatGPT references all past conversations, split on the page into saved memories and chat history, first for Plus and Pro users. Primary source: https://openai.com/index/memory-and-new-controls-for-chatgpt/
3. Claude Projects. Anthropic. Jun 25, 2024 (publication date on the Anthropic page). What it shipped: Pro and Team users organize chats into Projects with curated knowledge, custom instructions, and a 200K context window per project; this is curated project memory, not automatic recall. Primary source: https://www.anthropic.com/news/projects
4. Claude memory. Anthropic. Sep 11, 2025 for Team and Enterprise, expanded to Pro and Max on Oct 23, 2025 (both dates on the Anthropic page). What it shipped: Claude remembers team processes, client needs, project details, and priorities; each Project gets a separate memory; memory is optional and editable via a memory summary; Incognito chats do not save to memory. Primary source: https://claude.com/resources/articles/memory
5. Gemini personal context. Google. Aug 13, 2025 (date on the Google blog post). What it shipped: a Personal context setting, on by default, lets Gemini learn from past chats and remember key details and preferences; Temporary Chats are excluded, are not used to personalize or train, and are kept for up to 72 hours. First rolled out on the 2.5 Pro model in select countries. Primary source: https://blog.google/products-and-platforms/products/gemini/temporary-chats-privacy-controls/
6. Meta AI memory boost. Meta. Jan 27, 2025 (publication date on the Meta page). What it shipped: Meta AI remembers certain details shared in 1 to 1 chats on WhatsApp and Messenger, rolling out on Facebook, Messenger, and WhatsApp in the US and Canada; memories come only from 1 to 1 chats, not group chats, and can be deleted at any time. Primary source: https://about.fb.com/news/2025/01/building-toward-a-smarter-more-personalized-assistant/

### Key numbers


- LoCoMo design (paper abstract): each conversation averages 300 turns and 9K tokens, over up to 35 sessions.
- LongMemEval design (paper abstract): 500 curated questions across five memory abilities. The abstract reports a 30 percent accuracy drop for commercial chat assistants and long-context LLMs on memorizing information across sustained interactions. Knowledge update slice, as already verified for the site: 72 answerable plus 6 abstention questions, 78 in total by question type.
- Mem0 results (vendor-reported, from the Mem0 vendor paper abstract): 26 percent relative improvement in the LLM-as-a-Judge metric over OpenAI on LoCoMo, graph memory about 2 percent higher overall than the base configuration, 91 percent lower p95 latency than full context, and more than 90 percent token cost saved.
- Zep results (vendor-reported, from the Zep vendor paper abstract): Deep Memory Retrieval benchmark 94.8 percent versus 93.4 percent for MemGPT; on LongMemEval, accuracy improvements of up to 18.5 percent and response latency reduced by 90 percent versus baseline implementations.
- ReadAgent result (paper abstract): effective context length increased up to 20x in the reported experiments.
- Sleep-time Compute result (paper abstract): about 5x less test-time compute needed to reach the same accuracy on the modified Stateful GSM-Symbolic and Stateful AIME tasks.
- MemoryAgentBench design (paper abstract): four core competencies tested, accurate retrieval, test-time learning, long-range understanding, and selective forgetting; no prior benchmark covered all four.
- Claude Projects capacity (Anthropic announcement): 200K token context window per project, described by Anthropic as the equivalent of a 500-page book.
- Gemini Temporary Chats retention (Google announcement): kept for up to 72 hours, and not used to personalize the Gemini experience or train Google AI models.

### Unlocks


1. Memory as paging, not as a bigger window. MemGPT reframed context limits as an operating system problem: tier the store, page information in and out, and let the model manage its own memory with function calls. Letta turned that paper move into the framework form the rest of the era copied.
2. The write decision becomes the product. Mem0 and Zep/Graphiti moved the hard problem to write time: extract a fact, decide add, update, or delete, and stamp when a fact was true and when it stopped being true. That is where the era thesis comes from: systems retain automatically, but nothing in the write path guarantees the retained fact is still valid.
3. Memory becomes a shipped setting with a control surface. Between Feb 2024 and Oct 2025 every major consumer assistant shipped memory, and each launch paired retention with a control: manage memories and Temporary Chat at OpenAI, project-scoped memory and Incognito at Anthropic, Personal context off switch and Temporary Chats at Google, delete at any time at Meta. Benchmarks (LoCoMo, LongMemEval, MemoryAgentBench) arrived in the same window, so retention, updating, and forgetting became measurable at the moment they became default behavior.

---

## Era 5: Maintenance and validity (2025-now)

Thesis of the era: after an update, retention is automatic and validity is not. The defining question stops being how an agent stores and retrieves memory and becomes how it checks memory: validity windows, offline correction passes, benchmark audits, gates in front of action, and updaters treated as trainable, fallible components.

### Defining papers


1. **Zep: A Temporal Knowledge Graph Architecture for Agent Memory**. Preston Rasmussen, Pavlo Paliychuk, Travis Beauvais, Jack Ryan, Daniel Chalef. 2025. arXiv preprint (arXiv:2501.13956, submitted Jan 20, 2025). Claim: a memory layer built on a temporally aware knowledge graph (Graphiti) that synthesizes conversational and structured business data while maintaining historical relationships, so facts carry validity over time instead of being overwritten flat. Source: https://arxiv.org/abs/2501.13956

2. **Mem0: Building Production-Ready AI Agents with Scalable Long-Term Memory**. Prateek Chhikara, Dev Khant, Saket Aryan, Taranjeet Singh, Deshraj Yadav. 2025. arXiv preprint (arXiv:2504.19413, submitted Apr 28, 2025). Claim: production memory is an active pipeline that dynamically extracts, consolidates, and retrieves salient information from ongoing conversations, which makes the extraction and consolidation step, not the store, the thing that can go wrong. Era note: this sits on the Era 4 boundary; it is included because its update and consolidation operations are the maintenance surface later work audits. Source: https://arxiv.org/abs/2504.19413

3. **Sleep-time Compute: Beyond Inference Scaling at Test-time**. Kevin Lin, Charlie Snell, Yu Wang, Charles Packer, Sarah Wooders, Ion Stoica, Joseph E. Gonzalez. 2025. arXiv preprint (arXiv:2504.13171, submitted Apr 17, 2025). Claim: models can think offline about stored context before queries arrive, precomputing and reorganizing what they hold; this is the research basis for offline memory maintenance passes in agents. Source: https://arxiv.org/abs/2504.13171

4. **MemOS: An Operating System for Memory-Augmented Generation (MAG) in Large Language Models**. Zhiyu Li, Shichao Song, Hanyu Wang, and 23 further authors. 2025. arXiv preprint (arXiv:2505.22101, submitted May 28, 2025). Claim: memory should be a first class operational resource with unified representation, organization, and governance, because plaintext retrieval approaches lack lifecycle management. Era note: mostly an architecture paper; its governance and lifecycle framing is the Era 5 part. Source: https://arxiv.org/abs/2505.22101

5. **Memory Injection Attacks on LLM Agents via Query-Only Interaction (MINJA)**. Shen Dong, Shaochen Xu, Pengfei He, Yige Li, Jiliang Tang, Tianming Liu, Hui Liu, Zhen Xiang. 2025. arXiv preprint (arXiv:2503.03704, submitted Mar 5, 2025). Claim: an attacker with no direct access to the memory bank can inject malicious records through ordinary queries alone, so anything written to memory without a validity check becomes a stored instruction the agent will later trust. Source: https://arxiv.org/abs/2503.03704

6. **Memory-R1: Enhancing Large Language Model Agents to Manage and Utilize Memories via Reinforcement Learning**. Sikuan Yan, Xiufeng Yang, Zuchao Huang, Ercong Nie, Zifeng Ding, Zonggen Li, Xiaowen Ma, Jinhe Bi, Kristian Kersting, Jeff Z. Pan, Hinrich Schütze, Volker Tresp, Yunpu Ma. 2025. arXiv preprint (arXiv:2508.19828, submitted Aug 27, 2025). Claim: the memory manager itself can be trained, with a reinforcement learned agent choosing ADD, UPDATE, DELETE, and NOOP operations, which recasts the updater as a fallible learned component rather than a fixed heuristic. Source: https://arxiv.org/abs/2508.19828

7. **Jev-Mem: System-One-Controlled Agentic Memory for Efficient AI Agents**. Dongming Jiang, Yi Li, Bingzhe Li. 2026. arXiv preprint (arXiv:2609.23986, Sep 21, 2026). Already on the site; verified against the arXiv record in this pass. Source: https://arxiv.org/abs/2609.23986

8. **Scaling Discovery Requires Forgetting**. Shangyin Tan, Ben Zhou, Lakshya A. Agrawal, Jialin Zhang, Yilin Chen, Qiuyang Mang, Donghyun Lee, Dennis Jacob, Koushik Sen, Alex Dimakis, Matei Zaharia. 2026. arXiv preprint (arXiv:2610.20563, Oct 14, 2026). Already on the site; verified against the arXiv record in this pass. Claim, per the title and the site entry: at scale, deliberate forgetting is a requirement, not a cleanup step. Source: https://arxiv.org/abs/2610.20563

9. **The components of agent memory**. Anthropic (Engineering). Nov 6, 2026. Vendor research report, not a peer reviewed paper. Already on the site; rechecked against the primary page in this pass. It describes dreaming as an offline pass that reflects on logs to correct mistakes, build notes and wikis, and prune, and reports the CL-Bench and Stainless wiki results listed under Key numbers. Source: https://www.anthropic.com/research/components-of-agent-memory

Verified, but placed in Era 4 rather than forced into Era 5:

- **MIRIX: Multi-Agent Memory System for LLM-Based Agents**. Yu Wang, Xi Chen. 2025. arXiv:2507.07957 (Jul 10, 2025). A modular multi type memory architecture (core, episodic, semantic, procedural, resource, knowledge vault) with multi agent update coordination. Storage and organization design; no validity mechanism is its claim. Era 4. Source: https://arxiv.org/abs/2507.07957
- **Memory OS of AI Agent (MemoryOS)**. Jiazheng Kang, Mingming Ji, Zhe Zhao, Ting Bai. 2025. arXiv:2506.06326 (submitted May 30, 2025). Hierarchical short term, mid term, and long term storage with update chains between levels. An operating system style storage design. Era 4. Source: https://arxiv.org/abs/2506.06326
- **LongMemEval: Benchmarking Chat Assistants on Long-Term Interactive Memory**. Di Wu, Hongwei Wang, Wenhao Yu, Yuwei Zhang, Kai-Wei Chang, Dong Yu. arXiv:2410.10813, submitted Oct 14, 2024. A 2024 benchmark, so it predates the era even though Era 5 work evaluates against it. Source: https://arxiv.org/abs/2410.10813
- **A-MEM: Agentic Memory for LLM Agents** (arXiv:2502.12110, Feb 2025) stays in Era 4 per the site structure and is not duplicated here.

This page's own work (labels as recorded on the site):

- **Paper 2, "Where Should an Agent Reconstruct Operational State?"** An unpublished revised manuscript. No arXiv ID exists. TMLR is a target only. Its numbers are exploratory: 0.81 vs 0.44 on 24 exposed templates.
- **CORVUS**. A bounded null.
- **Post-training Run 1**. Failed its predeclared gate.
- **Jev vs helper, Phase 1**. Ran Nov 26, 2026 against jev-1.14.0 on 18,000 events for $1.24: revoke_any accuracy 0.998, revoke_active precision, recall, and F1 all 0, land accuracy 0.825, supersede recall 0.082 overall and 0.993 on queried-entity events. Primary record: ~/workspace/technical-bear/post-training/jev-vs-helper/phase1-results-v1.md

### Defining projects


1. **Graphiti**. getzep (the Zep team). Repo created Aug 8, 2024; the Era 5 anchor is the Jan 2025 Zep paper built on it. What it did: a real time, temporally aware knowledge graph engine for agent memory, the open source implementation of bi-temporal fact tracking and invalidation behind Zep. Repo: https://github.com/getzep/graphiti

2. **LangMem**. LangChain. Repo created Jan 21, 2025. What it did: an SDK for giving agents long term memory, with memory management treated as an explicit programming surface (semantic, episodic, and procedural memory, updated in the hot path or in the background) rather than a side effect of chat. Repo: https://github.com/langchain-ai/langmem

3. **sleep-time-compute**. Letta and UC Berkeley authors of the Sleep-time Compute paper. Repo created Mar 31, 2025. What it did: code and data for offline compute over stored context, the artifact that Letta then productized as sleep-time agents (see Products). Repo: https://github.com/letta-ai/sleep-time-compute

4. **MemOS (open source)**. MemTensor. Repo created Jul 6, 2025. What it did: open source implementation of the MemOS paper, a self evolving memory operating system for LLM agents with persistent memory and cross task skill reuse. Repo: https://github.com/MemTensor/MemOS

5. **Mnemos**. Riley Coyote. Repo created Oct 27, 2026. Already on the site. An MCP server that gives an agent a persistent memory of its own, written in its own words and kept on the user's machine. Repo: https://github.com/Riley-Coyote/mnemos-mcp

6. **Spaceship**. Chuanqi Sun (MIT Media Lab). Repo created Nov 16, 2026. Already on the site. An interaction layer for steering ideas. It is not a validity mechanism and is listed as an interface project only. Repo: https://github.com/chuanqisun/spaceship

### Defining products


1. **ChatGPT memory with dreaming, through Dreaming V3**. OpenAI. Dreaming V0 shipped Apr 2025 as a background process that curates memory from chat history; the rebuilt architecture (Dreaming V3) launched Jun 2026 to Plus and Pro users in the US, with Free and Go rollout following. Memory behavior shipped: memory is synthesized in the background from many conversations, is automatically updated as time passes so stale facts are revised (a planned trip becomes a past trip), and is reviewable and correctable on a memory summary page. OpenAI frames the update explicitly as a response to staleness and correctness failures of the saved memories list. Source: https://openai.com/index/chatgpt-memory-dreaming/

2. **Claude memory (Claude app)**. Anthropic. Launched Sep 11, 2025 for Team and Enterprise; expanded to Pro and Max on Oct 23, 2025. Memory behavior shipped: automatic, project scoped memory summaries that users can view and edit, with incognito chat for conversations that do not save to memory. Scoping and user editing are the validity controls: each project has a separate memory, and the user can correct what Claude holds. Source: https://claude.com/resources/articles/memory

3. **Claude Code MEMORY.md practice**. Anthropic. Documented in "The components of agent memory" (Nov 6, 2026). Already on the site. Memory behavior shipped: file based auto memory where only the first 200 lines or 25 KB of MEMORY.md load into context as an index, and dreaming passes reorganize, correct, and prune the memory folder offline, including moving detail down the hierarchy to keep the loaded layer small. Source: https://www.anthropic.com/research/components-of-agent-memory

4. **Gemini Personal Intelligence**. Google. Launched Jan 14, 2026 as a US beta for Google AI Pro and AI Ultra subscribers. Memory behavior shipped: with opt in, Gemini connects Gmail, Photos, YouTube, and Search and reasons across those sources at answer time, with per app connection controls and the ability to disconnect. Era relevance: it is retrieval over live personal data rather than a maintained memory store, and Google's own post concedes the beta still makes mistakes and has been tested to minimize, not eliminate, them. It marks the point where the validity problem moves to data the system did not write itself. Source: https://blog.google/innovation-and-ai/products/gemini-app/personal-intelligence/

5. **Letta sleep-time agents**. Letta. Released Apr 2025 alongside the Sleep-time Compute paper and blog post. Memory behavior shipped: creating an agent with sleep-time enabled creates a second agent whose job is memory management; the primary agent loses its core memory editing tools, and the sleep-time agent reorganizes and edits the primary agent's in context memory blocks asynchronously, between conversations. This is the first productized split between acting and maintaining. Source: https://www.letta.com/blog/sleep-time-compute/

### Key numbers


- CL-Bench: adding memory moved Claude Opus 5.5 from 0.655 to 0.838. Source: Anthropic, "The components of agent memory" (already verified on the site). https://www.anthropic.com/research/components-of-agent-memory
- Stainless wiki task: as dreaming scaled from 2 sessions to 128, performance on 25 questions grew from 13% to 48% of graded criteria; with search plus the wiki, aggregate score rose from 54% to 61%, and the wiki alone saved about 20,000 tokens per question. Source: Anthropic, "The components of agent memory", rechecked on the primary page in this pass.
- Claude Code auto memory loads only the first 200 lines or 25 KB of MEMORY.md into context. Source: Anthropic, "The components of agent memory", rechecked on the primary page in this pass.
- ChatGPT memory, OpenAI internal evaluations reported in the Dreaming announcement: factual recall 41.5% for 2024 saved memories, 67.9% for 2025 saved memories plus Dreaming V0, 82.8% for 2026 Dreaming V3; preference adherence 71.3% and time sensitive accuracy 75.1% for Dreaming V3. Source: OpenAI, "Dreaming: Better memory for a more helpful ChatGPT". https://openai.com/index/chatgpt-memory-dreaming/
- Dreaming serving cost: recent improvements reduced the compute required to serve dreaming to Free users by approximately 5x. Source: OpenAI, same announcement, text of the primary page.
- Sleep-time compute: offline compute reduced the test time compute needed for the same accuracy by about 5x on Stateful GSM-Symbolic and Stateful AIME, and scaling sleep-time compute raised accuracy by up to 13% and 18% on those tasks respectively. Source: Lin et al, arXiv:2504.13171, abstract.
- MINJA: average injection success rate 98.2% and average attack success rate 76.8% across the agents evaluated. Source: Dong et al, arXiv:2503.03704, paper text.
- Memory-R1: the reinforcement learned memory manager was trained with only 152 question answer pairs; with a Llama-3.1-8B-Instruct backbone, Memory-R1 with GRPO improved overall F1 on LoCoMo by 48% relative over the strongest baseline reported (Mem0). Source: Yan et al, arXiv:2508.19828, abstract and introduction.
- Jev vs helper Phase 1 (this page's own work): 18,000 events, $1.24 total cost, revoke_any accuracy 0.998, revoke_active precision, recall, and F1 all 0, land accuracy 0.825, supersede recall 0.082 overall and 0.993 on queried-entity events. Primary record: ~/workspace/technical-bear/post-training/jev-vs-helper/phase1-results-v1.md
- Paper 2 (this page's own work, exploratory): 0.81 vs 0.44 on 24 exposed templates. Unpublished revised manuscript; no arXiv ID exists.

### Unlocks


1. **Facts get validity windows (Jan 2025).** Zep and Graphiti made fact invalidation and historical relationship tracking the core of a memory layer: a superseded fact is marked invalid for the period after the change rather than deleted or silently overwritten. After this, "what does the agent hold" and "what is currently true" are different questions with different data structures.

2. **Correction moves offline (Apr 2025, then at consumer scale in 2026).** Sleep-time compute (Letta and UC Berkeley, Apr 2025) and OpenAI's first dreaming version (Apr 2025) both moved memory work out of the live conversation into a background pass. By 2026 this was the shipped architecture at the two largest consumer assistants (OpenAI Dreaming V3, Jun 2026) and the documented practice inside Anthropic's own agent stack (Nov 2026), where dreaming corrects wrong notes against transcripts, merges duplicates, and prunes. The insight: the moment of writing is the worst moment to judge a memory, because the agent does not yet know what it got wrong.

3. **The updater itself becomes the suspect component (2025 to 2026).** Memory-R1 showed the updater can be trained, which means it can be trained badly. MINJA showed it can be written to by an attacker through ordinary conversation. This page's own Phase 1 result showed a dedicated decision model scoring 0 on revoke_active while scoring 0.998 on revoke_any: detecting that a revocation happened and judging what it closes are different abilities. The unlock is procedural: memory writes and revocations need a gate in front of action, and the gate needs its own evaluation.

---

## UNVERIFIED (all eras, with reasons)

Nothing below passed primary-source verification in this pass. Items are grouped by era. They are bench notes, not site material, until the stated gap is closed.

### Era 1: Knowledge written by people (to 2019)

1. **Cyc start year (1984) and all Cyc size figures.** The Cyc paper citation itself is now verified through the Crossref and Semantic Scholar records for Lenat 1995 (DOI 10.1145/219717.219745). But the project's 1984 start at MCC and the widely repeated size figures (assertion counts in the tens of millions, 1,000 plus person years) could not be tied to a readable primary source in this pass: dl.acm.org returned 403 for the article page, the publisher elides the abstract in the Semantic Scholar record, and cyc.com carries no citable date or figures page. The size figures in circulation are Cycorp self reports with no independent audit.

2. **XCON / R1 scale and churn numbers.** The candidate figures (growth from about 750 rules to about 10,000 rules, roughly half the rule base changing per year, $25M per year saved at DEC) trace to Barker and O'Connor, Communications of the ACM, 1989, and to DEC's own claims. The primary article was not accessed in this pass, so neither the system nor the numbers are listed as verified, despite XCON being the strongest candidate anecdote for the era's thesis.

3. **WordNet development start year (1985).** Princeton's current WordNet pages, read in this pass, describe the database and give the 117,000 synset figure but do not state a start year. The 1985 date is standard in secondary sources; it is not asserted above.

4. **Watson's corpus size (200 million pages, about 4 TB).** Repeated in IBM marketing material and secondary coverage of the 2011 match. IBM's history page, read in this pass, confirms the scores and the Toronto answer but not the corpus figures, and the abstract of Ferrucci et al., Building Watson, AI Magazine 2010 (DOI 10.1609/aimag.v31i3.2303) is elided in the index record checked. Not asserted above.

5. **OpenCog.** Seed candidate. The opencog/atomspace GitHub repository is verified to exist (created April 27, 2015; described by its owners as the OpenCog graph database and rewriting system), but the project's founding date (2008) and original scope could not be tied to a primary source in this pass, so no project entry is asserted.

6. **ACT-R as a standalone entry.** Seed candidate. Anderson et al., An Integrated Theory of the Mind, Psychological Review 2004, was proposed by a candidate model but was not independently verified against its publisher record in this pass. Soar carries the cognitive architecture slot instead; ACT-R can be promoted once its citation is checked.

### Era 2: Memory is the context window (2020-2022)

- Fusion-in-Decoder seed arXiv ID 2101.00484 is wrong. Checked on the arXiv API in this pass: 2101.00484 is a biostatistics paper on stepped wedge designs (Fan Li et al.), not a retrieval paper. The verified Fusion-in-Decoder paper is arXiv:2007.01282 and is listed above under that ID.
- ChatGPT 100 million monthly users by January 2023. Reason: the figure comes from a UBS estimate built on Similarweb data and reported by Reuters in February 2023. It is secondary, it is an estimate rather than an OpenAI published number, and it falls outside the era window. Not used in Key numbers.
- FAISS as an era project (seed candidate). Reason: the GitHub API shows the facebookresearch/faiss repo was created on February 7, 2017, three years before the era. It was load bearing infrastructure during the era, but it is not a 2020 to 2022 project, so it is excluded from Defining projects.
- Haystack as an era project (seed candidate). Reason: the GitHub API shows the deepset-ai/haystack repo was created on November 14, 2019, before the era start. Its production RAG role was real, but on primary repo evidence it predates the era, so it is excluded from Defining projects.
- Sentence Transformers as an era project (model candidate). Reason: the current huggingface/sentence-transformers repo was created on July 24, 2019 per the GitHub API, before the era. Excluded on the same basis as Haystack.
- Perplexity AI launch in December 2022 (model candidate). Reason: only secondary reporting of the launch date was found in this pass; no primary Perplexity announcement was opened and checked. Excluded from Defining products.
- Pinecone general availability in October 2021 (model candidate). Reason: both paid models flagged the date as ambiguous and no primary Pinecone announcement with that date was verified in this pass. Excluded.
- text-embedding-ada-002, December 2022 (model candidate). Reason: plausible and widely reported, but the OpenAI announcement page for that specific model was not opened and checked in this pass. Excluded rather than asserted.
- GPT-3 context window of 2048 tokens. Reason: commonly cited and stated in the full paper, but the arXiv abstract and metadata checked in this pass do not state it, and the full text table was not pulled. Left out of Key numbers rather than asserted from memory.

- 1 million users in 5 days: ChatGPT crossed 1 million users by December 5, 2022, per a December 5, 2022 post by OpenAI CEO Sam Altman stating ChatGPT launched on Wednesday and had crossed 1 million users that day. The post itself was not opened directly in this pass; the exact wording is reproduced in multiple contemporaneous secondary reports. It is recorded here rather than in Key numbers because the primary post itself was not opened in this pass. Source: Sam Altman post, December 5, 2022, as quoted in secondary coverage.

### Era 3: Agents start keeping their own notes (2023)

- **MetaGPT (project)**. Repository creation on June 30, 2023 was verified through the GitHub API, and the multi agent software company framing is documented in its paper (arXiv:2308.00352). Held out of the verified projects because the repository primary documentation checked in this pass does not establish an agent written persistent memory mechanism; its shared artifacts are workflow outputs, and calling them memory could not be verified from the primary source.
- **CAMEL (arXiv:2303.17760)**. Bibliographic record verified on arXiv (March 31, 2023, NeurIPS 2023). Held out because the abstract establishes multi agent role playing, not a persistent memory the agent writes and reuses, so the era fit could not be verified.
- **Toolformer (arXiv:2302.04761)**. Bibliographic record verified on arXiv (February 9, 2023). Held out because the learning it demonstrates is stored in model weights through self supervised training, not in an external record the agent keeps; fit to this era could not be verified.
- **HuggingGPT (arXiv:2303.17580)**. Bibliographic record verified on arXiv (March 30, 2023). Held out because the paper establishes task planning and model selection, and no memory mechanism could be verified from the primary abstract.
- **REMEMBERER, from the paper titled Large Language Models Are Semi-Parametric Reinforcement Learning Agents (arXiv:2306.07929)**. A candidate model dated this June 13, 2023; the arXiv record shows June 9, 2023. The corrected date is noted here, and the item is held out of the main list pending a full text read of its experience memory update rule, which was not completed in this pass.
- **JARVIS-1 (arXiv:2311.05997)**. Bibliographic record and memory augmented framing verified on arXiv (November 10, 2023). Not unverified as a paper; it is listed here only to record that it was cut for space, because the era list was capped at 10 papers and the Minecraft cluster already contains Voyager and GITM.
- **Consumer companion products suggested by the candidate models (Personal.ai, Replika memory features, Inflection Pi)**. No launch date or 2023 memory behavior for these could be verified from a primary vendor announcement in this pass, so none of them appear in the verified products list.
- **GPT-4 Turbo context size as an era number**. The 128K figure circulated in secondary coverage of DevDay. The OpenAI DevDay page text fetched in this pass confirms the Assistants API and its persistent threads but the fetched portion did not state the 128K figure, so the number was not used in Key numbers.

### Era 4: Memory becomes a framework, then a feature (2023-2025)

- Gemini Saved info, claimed launch Nov 19, 2024 (candidate from the OpenAI generation call). Not included as a separate product. Reason: no primary Google announcement with that exact date and feature name was found in this pass; only secondary coverage from November 2024. The verified Gemini entry above uses the Aug 13, 2025 Google blog post instead.
- CrewAI as a defining memory project (candidate seed). Not included. Reason: the GitHub API verifies the repo (crewAIInc/crewAI, created 2023-10-27), but its primary description is a framework for orchestrating role-playing autonomous agents, not a memory system; no memory-specific primary claim was verified.
- LangGraph as a standalone defining memory project (candidate seed). Not included as a project entry. Reason: the GitHub API gives a repo creation date of 2023-08-09, before this era, and a general agent framework description; the date and primary source for its long-term memory store as a separate launch were not verified in this pass. LangMem, its memory SDK, is included instead with a verified 2025 repo date.
- Claude search and reference past chats, Aug 2025 step (candidate seed). Not listed as a separate product date. Reason: secondary sources date an on-demand recall step to August 2025, but the Anthropic primary page verified in this pass starts at Sep 11, 2025 and its Oct 23, 2025 update; the August step was not confirmed on an Anthropic primary page in this pass.
- Microsoft Copilot memory, claimed Oct 1, 2024 (candidate from the OpenAI generation call, marked plausible in the Anthropic cross-check). Not included. Reason: no Microsoft primary announcement page was opened and verified in this pass.
- MemoRAG (arXiv:2409.05591) and Titans (arXiv:2501.00663). Both arXiv records were verified in this pass (MemoRAG: Qian et al, Sep 2024, theWebConf 2025 per arXiv comment; Titans: Behrouz, Zhong, Mirrokni, Dec 31, 2024). They were left out of the ten because they target long-context retrieval augmentation and in-weights test-time memorization rather than a managed external memory store, which is the era definition used here. This is an editorial exclusion, not a verification failure.

### Era 5: Maintenance and validity (2025-now)

- **Zep Cloud as a dated product launch.** The current platform was verified at getzep.com in this pass (temporal context graph, data expiry on a user set schedule, legal hold, audit trail of requests and access decisions). No primary source for an original Zep Cloud launch date was located, so Zep appears above as a paper and a project (Graphiti), not as a dated product entry.
- **Mem0 product updates in 2026.** The Mem0 paper (arXiv:2504.19413) and repo are verified. No 2026 Mem0 product announcement was checked against a primary Mem0 page in this pass, so no 2026 Mem0 product entry is claimed.
- **Anthropic Managed Agents memory stores (Apr 2026).** A secondary wiki summary claims persistent, versioned memory stores with audit trails were added to Anthropic Managed Agents in Apr 2026. No Anthropic primary page was located in this pass. Not included above.
- **Exact launch day of OpenAI Dreaming V3.** The OpenAI announcement page itself carries no visible date in the fetched text. Jun 2026 is used above; the specific day (Jun 4, 2026) is corroborated by multiple secondary outlets but was not confirmed on the primary page in this pass.
- **Claude memory free tier expansion (Mar 2, 2026) and the Sep 29, 2025 developer memory tool.** Both are attested in secondary sources and a wiki timeline; the Anthropic primary page verified in this pass (claude.com/resources/articles/memory) confirms the Sep 11, 2025 launch and the Oct 23, 2025 expansion only, so the later dates are not claimed above.
- **Model generated candidates not used.** The paid model passes proposed several items that failed verification or did not exist as stated (generic "memory lifecycle management" and "temporal memory benchmark" titles, an "AgentMemBench", and a claim that Sleep-time Compute is not a real paper, which is false; it is arXiv:2504.13171). None of these appear above.

---

## Spend log (paid model calls)

All calls ran through the custom.openai and custom.anthropic connectors on Mert's vault keys, under his November 26, 2026 authorization. Per-era logs follow, as recorded by the era researchers.

### Era 1: Knowledge written by people (to 2019)

Candidate generation and cross-check calls made under the task's authorization. Model output was treated as candidates only; every verified item above was checked against the primary source named.

1. OpenAI, gpt-5.5, candidate generation, papers and projects angle. Prompt tokens 262, completion tokens 4,200, total 4,462.
2. Anthropic, claude-opus-5, candidate generation, products, numbers and unlocks angle, first attempt. Input tokens 449, output tokens 4,096, all spent on thinking; the call returned no usable text and was retried.
3. Anthropic, claude-opus-5, candidate generation, products, numbers and unlocks angle, retry with a larger token limit. Input tokens 462, output tokens 3,640.
4. Anthropic, claude-opus-5, cross-check: the OpenAI candidate list was fed to it with a request to flag errors, omissions and misdates. Input tokens 873, output tokens 5,822. It caught two real errors that verification then confirmed: the conflated Cyc citation (fixed to Lenat 1995, CACM) and the wrong arXiv ID attached to the Differentiable Neural Computer paper (1605.06265 is a different paper; the DNC paper has no arXiv version).

Totals: OpenAI 4,462 tokens (1 call). Anthropic 1,784 input tokens and 13,558 output tokens (3 calls).

### Era 2: Memory is the context window (2020-2022)

- OpenAI, gpt-5.5, candidate generation, retrieval and in-context learning angle. Input 207 tokens, output 6362 tokens, total 6569 tokens.
- Anthropic, claude-opus-5, candidate generation, products and infrastructure angle, first attempt. Input 255 tokens, output 4096 tokens. The output budget was consumed by thinking tokens and no usable text was returned, so the call was repeated with a larger budget.
- Anthropic, claude-opus-5, candidate generation, products and infrastructure angle, second attempt. Input 175 tokens, output 7649 tokens.
- OpenAI, gpt-5.5, cross-check of the Anthropic candidate list (errors, missing items, misdating). Input 353 tokens, output 4611 tokens, total 4964 tokens. Note: the cross-check itself contained an error, claiming arXiv:2101.00484 was an alternate Fusion-in-Decoder citation; arXiv API verification showed that ID is an unrelated biostatistics paper. This is recorded in UNVERIFIED.
- Totals: OpenAI 11533 tokens across 2 calls. Anthropic 195 tokens input and 11745 tokens output across 2 calls.

### Era 3: Agents start keeping their own notes (2023)

Candidate generation and cross checking used the paid model helpers authorized for this task. Model output was treated as candidates only; every verified item above was checked against its primary source.

- OpenAI, gpt-5.5, candidate generation (papers, projects, products, key numbers, unlocks). Prompt tokens 212, completion tokens 7,871, total tokens 8,083.
- Anthropic, claude-opus-5, candidate generation, first call (products and projects angle). Input tokens 350, output tokens 4,096. No usable text returned; the full output budget was consumed by thinking tokens, so the call was repeated with a larger budget.
- Anthropic, claude-opus-5, candidate generation, second call (products, projects, overlooked architectures angle). Input tokens 274, output tokens 8,192, of which 7,110 were thinking tokens. Returned a usable candidate list.
- OpenAI, gpt-5.5, cross check call (the Anthropic candidate list was fed to OpenAI with a request to flag errors, missing items, and misdating). Prompt tokens 362, completion tokens 5,107, total tokens 5,469. Findings applied: CoALA treated as framing rather than a memory method, ReAct dated to its 2022 arXiv posting with a 2023 venue, products that ship retrieval or context size only described as such rather than as agent memory, and the REMEMBERER date discrepancy recorded in UNVERIFIED.

### Era 4: Memory becomes a framework, then a feature (2023-2025)

- OpenAI, gpt-5.5, candidate generation (framework and product angle). Prompt tokens 203, completion tokens 8311, total tokens 8514. Note: most completion tokens were reasoning tokens (6654 reported).
- Anthropic, claude-opus-5, candidate generation (benchmarks and consumer angle), first call. Input tokens 346, output tokens 4096, all reported as thinking tokens; no usable candidate text returned, so the call was repeated with a shorter prompt and a larger token budget.
- Anthropic, claude-opus-5, candidate generation, second call. Input tokens 58, output tokens 2024 (1113 thinking tokens reported). Returned usable candidates including MemoRAG, Titans, MemOS, MIRIX, and LangMem.
- Anthropic, claude-opus-5, cross-check call (OpenAI candidate list fed to Anthropic for errors, missing items, and misdating). Input tokens 357, output tokens 5836 (3552 thinking tokens reported). It correctly flagged the Cognee 2024 date, the pre-era dates of Generative Agents, MemoryBank, LongMem, Reflexion, and Voyager, and the need to split the Claude memory dates, all of which were then checked against primary sources.

### Era 5: Maintenance and validity (2025-now)

Paid model calls made for this file. Model output was treated as candidates only; every item above was verified against a primary source separately.

1. OpenAI, gpt-5.5, candidate generation, papers and benchmarks angle. Input tokens: 222. Output tokens: 5,681. Total tokens: 5,903.
2. Anthropic, claude-opus-5, candidate generation, products and projects angle. Input tokens: 390. Output tokens: 4,096 (hit the max tokens cap; output truncated).
3. Anthropic, claude-opus-5, cross-check attempt on the OpenAI candidate list. Input tokens: 332. Output tokens: 2,048. No usable text returned; the token budget was consumed by thinking output.
4. Anthropic, claude-haiku-4-5-20251001, cross-check of the OpenAI candidate list (what is wrong, missing, or misdated). Input tokens: 207. Output tokens: 305. Its claims were also treated as unverified candidates; two of them (Mem0 dated 2023 to 2024, Sleep-time Compute not real) were contradicted by the arXiv record.

### Totals

Sums of the per-era logs above. OpenAI (gpt-5.5): about 43,964 tokens total across 7 calls (candidate generation and cross-checks). Anthropic family (claude-opus-5, plus one claude-haiku-4-5-20251001 cross-check): about 4,528 input tokens and 55,996 output tokens across 13 calls. Combined paid usage: roughly 104,500 tokens. A recurring cost worth noting: several claude-opus-5 calls at a 4,096 output cap returned no usable text because the budget was consumed by thinking tokens; those calls are in the logs and their tokens bought nothing, which is why later calls raised the cap or switched the cross-check to Haiku.
