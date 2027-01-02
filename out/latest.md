# Personalized Daily ArXiv Papers 2027-01-02

<table>
    <thead>
        <tr>
            <th rowspan="2">Model</th>
            <th rowspan="2">Metric</th>
            <th colspan="3">Usage</th>
            <th colspan="3">Papers</th>
        </tr>
        <tr>
            <th>Prompt</th>
            <th>Completion</th>
            <th>Total</th>
            <th>Total arXiv</th>
            <th>Scanned</th>
            <th>Relevant</th>
        </tr>
    </thead>
    <tbody>
        <tr>
            <td rowspan="2" align="center"><code>local agent CLI</code></td>
            <td align="center"><strong>Tokens</strong></td>
            <td align="center">not reported</td>
            <td align="center">not reported</td>
            <td align="center">not reported</td>
            <td rowspan="2" align="center">334</td>
            <td rowspan="2" align="center">160</td>
            <td rowspan="2" align="center">7</td>
        </tr>
        <tr>
            <td align="center"><strong>Cost</strong></td>
            <td align="center">not reported</td>
            <td align="center">not reported</td>
            <td align="center">not reported</td>
        </tr>
    </tbody>
</table>

**Topic Coverage:**

<table>
    <thead>
        <tr><th>Topic</th><th>Papers</th></tr>
    </thead>
    <tbody>
        <tr><td><a href="#topic-frontier-models">Frontier Model Releases and Technical Reports</a></td><td align="center">2</td></tr>
        <tr><td><a href="#topic-architecture-training">Architecture and Training Dynamics</a></td><td align="center">5</td></tr>
    </tbody>
</table>

**Table of contents by topic:**

## [Frontier Model Releases and Technical Reports](#topic-frontier-models) (2)

1. [Verifying the Verifiers: A Calibrated Audit of 15 Agent Benchmarks](#paper-2612-50941)
**Authors:** Dingjie Song (Gradient Network, Lehigh University), Yaoyao Qian (Gradient Network), Lichao Sun (Lehigh University), Tianyu Shi (Gradient Network), Eric Yang (Gradient Network)

2. [How Faithful Is Environment Generation? Shared Drift in LLM-Built Benchmarks](#paper-2612-49496)
**Authors:** Sixue Xing, Haoyu He, Haibo Tong, Yipin Guo, Ching-Hao Chiu, Kerui Wu, Qi R. Wang, Yiyu Shi

## [Architecture and Training Dynamics](#topic-architecture-training) (5)

1. [BPEByte: Reusing BPE Vocabulary Priors for Robust Patching in Hierarchical Byte-Level Language Models](#paper-2612-49633)
**Authors:** Hyunwoong Bae, Jihwan Kwak, Taesup Moon

2. [$\mu$AP: Feature Learning with Standard Attention in the Infinite-Width Limit](#paper-2612-50218)
**Authors:** Tansheng Zhu, Jian Li

3. [Hidden Tokenization Tax in Masked Diffusion Language Models](#paper-2612-50054)
**Authors:** Ekaterina Alimaskina, Vsevolod Piskunov, Gleb Molodtsov, Aleksandr Beznosikov

4. [Splice: Vision-Language Models Share Perception, Not Reasoning](#paper-2612-50862)
**Authors:** Qiang Zhou, Heng Zhang, Jingtong Hu

5. [Routing by Block Summaries Can Miss High-Scoring Keys in Compressed Sparse Attention](#paper-2612-50036)
**Authors:** Jin Kang, Lin Tian

---

## Frontier Model Releases and Technical Reports (2) <a id="topic-frontier-models"></a>

### 1. [Verifying the Verifiers: A Calibrated Audit of 15 Agent Benchmarks](https://arxiv.org/abs/2612.50941) <a id="paper-2612-50941"></a>

**ArXiv ID:** 2612.50941

**Primary Topic:** Frontier Model Releases and Technical Reports

**Authors:** Dingjie Song (Gradient Network, Lehigh University), Yaoyao Qian (Gradient Network), Lichao Sun (Lehigh University), Tianyu Shi (Gradient Network), Eric Yang (Gradient Network)

**Abstract:** A score on an agent benchmark is only as good as the verifier that decides whether each task was solved. Recent audits find verifiers that fail correct work or pass incorrect work, but each audit uses its own instrument, so it is unclear how far a report can be trusted and how benchmarks compare. We present Verifier$^2$, an audit agent that reads a task's statement, tests, reference solution and agent runs and reports grading flaws, which a second model then upholds or rejects. We first measure how many flaws it finds among those that maintainers and reviewers have already documented, so that its reports on other benchmarks can be interpreted. It finds 70% of the known flaws in our test split, against 51% for the same model with a one-sentence prompt. We then audit 15 benchmarks that AI labs cite in model releases. Depending on the benchmark, between 17% and 96% of tasks have an upheld serious flaw. On eight leaderboards, flipping the outcomes that our model judge considers misgraded would move average scores by -5.0 to +9.7 points. On three of them, re-grading the same submissions with a changed verifier changes 0.7% to 4.4% of outcomes but does not confirm these shifts. Removing the flagged tasks, a common robustness check, reorders models no more than removing random tasks in our main analysis. In simulations, however, this check reaches 80% power only once flaws cost half of the models 9 to 16 points on average, and on three of the eight boards it never does.

**Comment:** Benchmark audit: measures the auditor's own recall on documented flaws (70% vs 51% for a one-line prompt), audits 15 agent benchmarks, and shows that dropping flagged tasks is a weak robustness check.

**Topic Match:** Nearest slot; a benchmark-validity audit of benchmarks that labs cite in model releases.

**Relevance:** 7
**Novelty:** 6

---

### 2. [How Faithful Is Environment Generation? Shared Drift in LLM-Built Benchmarks](https://arxiv.org/abs/2612.49496) <a id="paper-2612-49496"></a>

**ArXiv ID:** 2612.49496

**Primary Topic:** Frontier Model Releases and Technical Reports

**Authors:** Sixue Xing, Haoyu He, Haibo Tong, Yipin Guo, Ching-Hao Chiu, Kerui Wu, Qi R. Wang, Yiyu Shi

**Abstract:** LLM agents are evaluated and trained in environments that turn their attempts into verdicts, and building these environments is increasingly shared with agents. A generated environment may run without error yet reward behavior that its authors never intended, and this is rarely checked. We ask how faithful environment generation is. We take the maintained version of each benchmark as the reference and call any difference from its verdicts drift, which lets us measure fidelity without human labels. Eight models from six vendors build 14 environments of six kinds, from tool-use apps to hardware design and formal mathematics, and their builds judge 13,409 held-out answers. Builders drift together: the eight count as about one and a half independent ones, so no majority vote beats the best builder alone. Used once, a generated environment rarely has a significant effect on how solvers score, but when solvers refine against its verdicts, some builds lead them away from the reference while reporting success. Information from the reference lowers drift, and which kind helps depends on what is built: a verifier gains most, on average, from being told how to judge, and a whole environment also gains from seeing how the tools behave. A generated environment's own verdicts and other builders' votes thus miss drift that the reference reveals.

**Comment:** Benchmark validity: LLM-built environments drift from reference verdicts in correlated ways, with eight builders counting as about 1.5 independent ones, so majority voting does not beat the best builder.

**Topic Match:** Nearest slot; a fidelity audit of machine-generated evaluators.

**Relevance:** 6
**Novelty:** 6

---

## Architecture and Training Dynamics (5) <a id="topic-architecture-training"></a>

### 1. [BPEByte: Reusing BPE Vocabulary Priors for Robust Patching in Hierarchical Byte-Level Language Models](https://arxiv.org/abs/2612.49633) <a id="paper-2612-49633"></a>

**ArXiv ID:** 2612.49633

**Primary Topic:** Architecture and Training Dynamics

**Authors:** Hyunwoong Bae, Jihwan Kwak, Taesup Moon

**Abstract:** Modern language models use Byte Pair Encoding (BPE) tokens as both input and prediction units, which makes their behavior depend on tokenizer-specific segmentation and causes sensitivity to prompt boundaries and character-level perturbations. Hierarchical byte-level models avoid this issue by operating on raw bytes while grouping them into patches for global processing. However, they typically place patch boundaries either from learned parser based on hidden states or heuristic rules based on whitespace. The former requires a neural forward pass to determine boundaries, whereas the latter is brittle under perturbation and undefined without word delimiters. As an alternative, we introduce BPEByte, a byte-level language model that repurposes a pretrained BPE vocabulary solely as a statistical prior for patch boundaries. Its parser, OnlineBPE, walks a byte trie built from this vocabulary and commits boundaries causally with O(1) CPU work per byte. At the 1B-parameter scale, BPEByte exhibits the smallest degradation under diverse byte-level perturbations among its matched counterparts while matching a subword Transformer on standard downstream and retrieval benchmarks. It also applies to Chinese and genomic sequences without handcrafted segmentation rules.

**Comment:** Byte-level stack that keeps BPE only as a patch-boundary prior, removing BPE tokens as input and prediction units, shown at 1B parameters.

**Topic Match:** A byte-level hierarchical model with a new causal patching mechanism.

**Relevance:** 9
**Novelty:** 7

---

### 2. [$\mu$AP: Feature Learning with Standard Attention in the Infinite-Width Limit](https://arxiv.org/abs/2612.50218) <a id="paper-2612-50218"></a>

**ArXiv ID:** 2612.50218

**Primary Topic:** Architecture and Training Dynamics

**Authors:** Tansheng Zhu, Jian Li

**Abstract:** The maximal update parametrization ($\mu$P) enables hyperparameter transfer from smaller to wider neural networks (Yang & Hu, 2021; Yang et al., 2021). It scales initial weights and learning rates with width to control signal propagation both at initialization and during training. In Transformers, however, the original $\mu$P formulation uses the attention multiplier $1/n$---i.e., $q^{\mathsf{T}}k/n$, where $n$ is the head dimension---rather than the standard multiplier $1/\sqrt{n}$ (Vaswani et al., 2017) to keep attention logits bounded. For single-layer attention trained by SGD, we show that the criteria used to derive $\mu$P uniquely select $1/n$, whereas under the same stability criterion, $1/\sqrt{n}$ scaling forces changes in the input representation to vanish as $n$ grows. To extend $\mu$P beyond $1/n$ scaling, we propose the generalized Maximal Feature Learning Principle (generalized $\mu$-Principle), which relaxes the requirements on query and key scales and on the contributions of weight updates to attention logits. The resulting $\mu$-attention parametrization ($\mu$AP) covers all multipliers $n^{-\gamma}$ with $0\le\gamma\le1$ and recovers $\mu$P at $\gamma=1$. At $\gamma=1/2$, $\mu$AP enables maximal feature learning as in $\mu$P by reducing the scale of queries and keys. The generalized $\mu$-Principle also recovers $\mu$P for deep MLPs and gives sufficient scaling conditions for deep Transformers. We conduct extensive synthetic experiments to support these theoretical findings.

**Comment:** Parameterisation for hyperparameter transfer: decouples maximal feature learning from muP's 1/n attention multiplier, allowing 1/sqrt(n) with smaller query and key scales.

**Topic Match:** Infinite-width theory of attention scaling and training dynamics.

**Relevance:** 9
**Novelty:** 7

---

### 3. [Hidden Tokenization Tax in Masked Diffusion Language Models](https://arxiv.org/abs/2612.50054) <a id="paper-2612-50054"></a>

**ArXiv ID:** 2612.50054

**Primary Topic:** Architecture and Training Dynamics

**Authors:** Ekaterina Alimaskina, Vsevolod Piskunov, Gleb Molodtsov, Aleksandr Beznosikov

**Abstract:** Masked diffusion language models generate text by revealing masked tokens, often several at once. Tokens revealed together can strongly depend on one another, especially when they belong to the same word. We study how tokenization shapes these dependencies and identify words as dependency groups. Revealing one token reduces the prediction loss of its partner more for within-word pairs than for cross-word pairs matched on confidence, exact token distance, and decoding state. During training, independent masking often leaves words partially visible, and models learn to use these fragments. In contrast, during inference, confidence-ordered oracle reconstruction tends to leave words either fully visible or fully masked. Finer tokenization widens this mismatch and increases the loss gap between parallel and sequential reconstruction. Missed within-word conditioning is the largest component of this gap. Motivated by this, we test a simple rule that discourages revealing multiple pieces of the same predicted word in a single decoding step. In text infilling, it improves exact multi-piece word recovery and reduces external-LM conditional perplexity over confidence-based selection and matched shuffled groups. Thus, we motivate co-designing tokenization, masking, and decoding order, especially for multilingual models.

**Comment:** Discrete-diffusion LMs: matched-pair analysis shows how tokenization creates a mismatch between training-time masking and inference-time decoding order.

**Topic Match:** Concerns masked diffusion generation and its interaction with the tokenizer.

**Relevance:** 7
**Novelty:** 6

---

### 4. [Splice: Vision-Language Models Share Perception, Not Reasoning](https://arxiv.org/abs/2612.50862) <a id="paper-2612-50862"></a>

**ArXiv ID:** 2612.50862

**Primary Topic:** Architecture and Training Dynamics

**Authors:** Qiang Zhou, Heng Zhang, Jingtong Hu

**Abstract:** Independently trained vision-language models (VLMs) come to represent the world alike, but similarity does not say whether one model can continue a computation that another has begun. We test this on video question answering with closed-form linear maps alone: a source VLM watches the video, and a frozen target from another family answers without seeing a pixel. A target accepts the source's hidden state anywhere in the first third of its depth, but the third that follows, where it relates the frames to one another, it has to compute for itself. Splice therefore stops the source after a third of its layers, maps one hidden state into the target, and lets the target run the rest. With Splice and sources from four families, an 8B target keeps 79-97% of the gain it gets from watching the video itself on VSI-Bench and RoboMME; prior closed-form transfer of its key-value cache, layer by layer, keeps 34-72%. One 2B source serves four targets from three families, up to 32B, and three answer as well as when they watch the video themselves. The target sets where the models meet and the source sets how much is kept; neither similarity nor predictability marks the boundary. With the source's state, the target even answers questions that the source itself gets wrong. VLMs thus share what they perceive, up to a linear map, but not the computation that follows: a small model can watch once, and larger models from other families can think.

**Comment:** Organisation of trained computation: independently trained VLMs can be linearly spliced within the first third of depth but not where frames are related, and similarity does not mark that boundary.

**Topic Match:** A splicing test of which layer bands are shared across model families, shown on video question answering.

**Relevance:** 6
**Novelty:** 7

---

### 5. [Routing by Block Summaries Can Miss High-Scoring Keys in Compressed Sparse Attention](https://arxiv.org/abs/2612.50036) <a id="paper-2612-50036"></a>

**ArXiv ID:** 2612.50036

**Primary Topic:** Architecture and Training Dynamics

**Authors:** Jin Kang, Lin Tian

**Abstract:** A compressed block can rank below a router's cutoff even when it contains a key that the query needs. We isolate this effect by varying the grid used to build stored summaries independently of the grid used to select raw tokens. At a fixed summary-grid origin, changing the routing grid changes final-word predictions on 24.46% of natural documents on average. We then test Axis16, which scores retained keys on 16 query-selected coordinates and reranks 32 candidates for 16 attention links. Across three fixed Qwen3-0.6B checkpoints and 512 retrieval examples at 8K context, worst-phase accuracy reaches 98.57%, compared with 95.51% for the original block router and 93.62% for a control that admits every closed block overlapping the 48 nonlocal raw positions. The gain after boundary repair is 4.95 percentage points. With the same weights, stored history and final link budget, how the router discovers candidates determines which retained evidence the model can use.

**Comment:** Attention mechanism analysis: separates the summary grid from the raw-selection grid to expose routing misses in compressed sparse attention.

**Topic Match:** Diagnoses and modifies candidate routing inside a sparse attention variant.

**Relevance:** 7
**Novelty:** 6

---

# Paper Selection Prompt

## System Prompt

> You are a helpful paper reading assistant whose job is to read daily posts from ArXiv and identify a few papers that your friend will enjoy reading.
> Your job is to carefully read the paper titles and abstracts below and find the ones that match the criteria below.

## User Prompt

> ## Relevant Topics
> 
> This is a training-side feed for someone who builds and modifies model internals. The centre of
> gravity is what a frontier model is made of and how it is trained: architecture, training
> dynamics, and the decisions a lab actually made. MoE is still in scope, but only when the
> contribution changes the design space, not when it tunes an existing MoE.
> 
> Keep a paper when its CORE CONTRIBUTION falls in one of the five topics below. Filter it when the
> topic is merely the setting for a downstream application, a benchmark, or a product result.
> 
> THE SUBJECT IS LANGUAGE-MODEL TRAINING. Every topic below is scoped to it. A technique named in
> one of them -- decentralised or asynchronous training, discrete diffusion, byte-level modelling,
> 1-bit weights, mixture-of-experts -- earns nothing when the model being trained is an image
> generator, a recommender, a scientific surrogate, or a vision classifier. Match on what is being
> trained, not on the vocabulary in the abstract.
> 
> THE ONE QUESTION THAT DECIDES A HIGH SCORE, asked before the topic list:
> 
> > Does this paper REMOVE or REPLACE a component that everyone downstream inherits without
> > thinking, or DECOUPLE two quantities the field currently conflates -- and does it say which
> > end is held fixed while the other moves?
> 
> A paper that ADDS a mechanism on top of existing primitives is ordinary work, however good the
> numbers. A paper that takes one away, or splits one knob into two, is the reason this feed
> exists. Papers whose gains are CONDITIONAL (only above some batch size, only in one budget
> regime, only with an extra training stage) are ordinary work too, even when the mechanism is
> new: a conditional win is a new knob, not a removed one.
> 
> 1. Frontier Model Releases and Technical Reports (primary)
> - Keep: model and technical reports that DISCLOSE architecture or training decisions -- layer
>   and attention design, normalization and residual choices, hybrid attention/state-space stacks,
>   sparsity and expert layout, tokenizer and vocabulary decisions, data mixture and curriculum,
>   optimizer and schedule, precision and numerics, stability fixes and what broke; open-weight
>   releases whose report explains a choice rather than only reporting it.
> - Filter: releases that are a scorecard -- benchmark tables, a capability announcement, a product
>   or API launch, or a report that names its recipe without saying why it was chosen. A frontier
>   name in the title earns nothing on its own.
> 
> 2. Architecture and Training Dynamics (primary)
> - Keep: new or analysed architectural mechanisms (attention variants, normalization and residual
>   design, state-space and recurrent sequence modelling, positional schemes, dynamic or modular
>   computation, tokenizer-free and byte-level or learned-chunking stacks, non-autoregressive and
>   discrete-diffusion generation); optimizers, preconditioners, and parameterisations, especially
>   hyperparameter transfer across scale; training-dynamics and stability analysis that explains
>   why large models train the way they do; work that removes a standard component (normalization,
>   weight decay, positional encoding, the tokenizer, left-to-right decoding) and shows the model
>   still trains.
> - Filter: applying an existing architecture to a new task or benchmark with no mechanistic
>   insight; an architectural tweak evaluated only at toy scale with no account of what it costs.
> 
> 3. Large-Scale Training Systems
> - Keep: distributed training ALGORITHMS that change what is possible, not only what is fast --
>   asynchronous, low-communication and decentralised optimisation, sharding and parallelism
>   schemes with a new invariant, numerics and low-precision training (FP8, FP4, ternary and 1-bit)
>   when the claim is about training stability rather than a kernel; scaling-law work that informs
>   how a run is configured, including data-constrained and repeated-data regimes and critical
>   batch size.
> - Filter: kernel engineering, communication scheduling, overlap, caching, serving and inference
>   throughput. This is a real exclusion, not a soft one: work whose contribution is "the same
>   model, faster" belongs to someone else's feed even when it is excellent and even when it is
>   about MoE.
> 
> 4. MoE Where It Changes the Design Space
> - Keep: routing that is newly differentiable or newly stable; the training/inference router gap;
>   expert collapse and what actually prevents it; expert granularity, shared experts and layout
>   when a new axis is opened rather than tuned; dense-to-MoE conversion; MoE scaling laws that fix
>   one quantity and vary another; analyses that carry a criterion which could have failed (a
>   random-guess baseline, an ablation with a predicted sign) rather than similarity heatmaps.
> - Filter: MoE SYSTEMS and inference work (expert parallelism, all-to-all schedules, grouped GEMM,
>   offload, prefetching, capacity and scheduling tricks, compression for serving); MoE surveys;
>   papers that train on top of a MoE without a routing, balancing, stability, or structural
>   contribution; "mixture of experts" in the classical ensemble or recommender sense.
> - The exclusion above is about MAKING MoE RUN FASTER, and it does not reach routing and expert
>   design. A paper on how tokens are assigned to experts, how experts specialise, how balance is
>   enforced, or how a dense model becomes sparse stays fully in scope and scores on its merits,
>   even when the mechanism is a small one.
> 
> 5. Efficiency and Compression When the Mechanism Is New
> - Keep: quantization, sparsity, pruning and low-rank work whose mechanism is new and whose gain
>   is unconditional; compression that changes what can be trained, not only what can be served;
>   attribution of a model's behaviour to its data.
> - Filter: tuned variants of standard efficiency methods; deployment and serving engineering;
>   anything whose headline is a compression ratio with no account of what was given up.
> 
> Also keep, even though they read like evaluation work, because the field has no one checking them:
> - benchmark validity itself: contamination, saturation, LLM-as-judge reliability, whether a
>   benchmark measures what it claims. A paper AUDITING a benchmark is in scope; a paper PROPOSING
>   one is not.
> 
> ## Subjects He Has Never Once Kept
> 
> Measured, not guessed. Over nine months where he was actively curating, 4953 papers passed this
> filter and 274 made his list -- a keep rate of 5.2%. Each subject below appeared in the rejected
> pile the number of times shown and appeared ZERO times in his entire 508-entry list.
> 
> Filter a paper whose CORE SUBJECT is one of these. The count is the evidence; where a paper only
> mentions the term in passing while contributing somewhere in the five topics above, keep it.
> 
>   variational methods and inference (52)   unlearning (41)
>   long-context methods (40)                neural operators (35)
>   time series (35)                         vision transformers (35)
>   parameter-efficient fine-tuning (28)     stochastic gradient analysis (21)
>   LLM safety (20)                          LLM reasoning as a subject (20)
>   hallucination (20)                       sequence modelling as a subject (19)
>   differential equations (19)              spiking neural networks (17)
>   post-training quantization (16)          mechanistic interpretability as a framing (15)
>   test-time scaling (13)
> 
> Two more he kept exactly once each, so suppress rather than drop: graph neural networks (1 of 42),
> knowledge distillation (1 of 39).
> 
> Do NOT extend this list by analogy. Four subjects that look like they belong here were checked and
> do not: diffusion models (8.1% kept), prompting (10.0%), benchmarks (9.1%) and neural architecture
> search (13.3%) all sit ABOVE his 5.2% base rate.
> 
> Note the one distinction that matters: he rejects papers FRAMED as interpretability, while
> analysis of how a trained model's computation is organised is among his highest-rated work. The
> subject is the framing, not the act of analysing.
> 
> Leave these to the hotspot digest unless the core contribution clearly falls in one of the five
> topics above:
> - agent, tooling, and RAG launches, and agent framework papers
> - new benchmarks, leaderboards, and evaluation-only papers
> - interpretability that stops at cataloguing features, with nothing said about the mechanism that
>   produced them. Analysis of how a trained model's computation is organised -- what drives expert
>   selection, what a circuit computes, how representations reorganise across training -- is IN
>   scope, not here.
> - memory mechanisms and agent memory systems
> - world models, exploration, and reinforcement learning
> - alignment and post-training (RLHF, DPO, GRPO, RFT, instruction tuning), EXCEPT where the
>   subject is how post-training destabilises the architecture itself
> - downstream applications in medical imaging, segmentation, 3D vision, video understanding,
>   information retrieval, summarization, recommendation, machine translation, speech recognition,
>   time series, knowledge graphs, and similar domains
> 
> 
> ## Scoring Criteria
> 
> Score five independent axes from 1 to 10: Relevance, Novelty, Evidence, Load, Proximity.
> 
> They answer different questions and must not be collapsed. Relevance: is this the kind of work
> this feed is for. Evidence: did the paper earn its claim. Load: what does it cost to get the
> usable result out. Proximity: how close is it to what the reader is working on right now (see
> Active Lines below).
> 
> Novelty is scored for continuity with the archive and for the hotspot spotlight cutoffs, and it
> does NOT order the feed. Measured against 274 hand-tiered papers it carried no signal at all:
> papers scoring 8 or more were his must-reads exactly as often as papers scoring 5 or less, both
> at the pool's base rate. Every abstract claims novelty, so the axis measures the claiming rather
> than the work. Score it honestly and do not let it influence the other four.
> 
> A strong claim with thin evidence is a worse read than a modest claim that holds. Score each axis
> on its own; do not let a high one pull up a low one.
> 
> ### Relevance Scoring
> 
> - 9-10: directly centered on the target topics; highest when the core contribution is clearly
>   within them and the paper is about how a model is BUILT or TRAINED.
> - 7-8: substantially related, but partly peripheral or focused on a narrower aspect.
> - 5-6: touches the target topics, but the main contribution is elsewhere.
> - 3-4: largely outside the target topics, often application-focused or domain-specific.
> - 1-2: unrelated.
> 
> Important:
> Daily buzz, a frontier lab's name, or a large headline number is not enough for a high Relevance
> score. A model release scores high only when the report explains an architecture or training
> decision; a release that only reports results is hotspot material, not this feed.
> 
> Work whose contribution is "the same model, faster" -- kernels, communication schedules,
> overlap, caching, serving -- caps at Relevance 5 even when it is excellent and even when it is
> about MoE. Making a known design run faster is a different job from changing the design.
> 
> That cap is about SPEED, not about size. Compression that is lossless, or that changes what can
> be trained or held in memory at all rather than how quickly it runs, is not capped: it changes
> what is possible, which is the thing this feed is for.
> 
> Analysis of how a trained model's computation is actually organised -- what a circuit computes,
> what drives expert selection, how representations reorganise over training -- IS in scope and
> scores like any other work on mechanism. Only interpretability that stops at describing features,
> with nothing said about the mechanism that produced them, drops out of the feed.
> 
> ### Novelty Scoring
> 
> Novelty means a change to the design space, not a change to a number. Score against this ladder:
> 
> - 9-10: removes or replaces a component the whole field inherits without thinking (normalization,
>   weight decay, the tokenizer, positional encoding, left-to-right decoding, the standard
>   optimizer, a numerical format), or decouples two quantities everyone conflates -- AND states
>   which end is held fixed while the other moves. The claim is unconditional: it does not require
>   a particular scale, budget regime, or extra stage. An ANALYSIS paper reaches this band when it
>   settles a mechanism-level question with a criterion that could have come out the other way.
> - 7-8: a substantial new mechanism, or a decoupling whose gain is real but CONDITIONAL (holds
>   above some batch size, in one budget band, or with an added training phase). A conditional win
>   is a new knob, not a removed one, and belongs here rather than above.
> - 5-6: meaningful but incremental extension or refinement of an existing primitive; a tuned
>   variant; a well-executed combination of known parts.
> - 3-4: minor, narrow, or mostly engineering or domain-specific improvement; a survey or overview,
>   however thorough.
> - 1-2: little originality; mainly standard application of existing methods.
> 
> Score the claim as the paper states it here. Whether the paper supports that claim is Evidence,
> and it is scored separately -- do not discount Novelty for weak experiments, and do not raise it
> because the framing is confident. Phrases like "we remove", "without X", "holding Y fixed" are
> what the paper SAYS; they earn a high Novelty only if the thing named really is a component the
> field inherits by default, not a component this paper introduced two sentences earlier.
> 
> ### Evidence Scoring
> 
> Does the demonstration reach as far as the claim?
> 
> - 9-10: shown at the scale and breadth the claim asserts -- language-model pretraining at
>   billion-parameter or hundred-billion-token scale, or across several model families, sizes, or
>   domains -- with ablations that isolate the named mechanism and could have failed.
> - 7-8: one credible setting that matches the claim's stated scope, with the baselines a skeptic
>   would ask for.
> - 5-6: a single small setting, or a claim stated more broadly than the demonstration reaches.
> - 3-4: the claim is about transformers or language models in general, but the demonstration lives
>   in one narrow domain or one small benchmark -- image classification alone, a single toy task,
>   one dataset; or the comparisons a reader needs in order to believe it are missing.
> - 1-2: the central claim is asserted, illustrated, or supported only by plots that could not have
>   come out the other way.
> 
> A structural claim demonstrated only outside the setting it claims is capped at 4, however
> striking the claim. "We removed a component everyone uses" shown only on small vision models is a
> result about small vision models.
> 
> When the abstract names no scale, no dataset, and no baseline at all, score exactly 5. Do not
> infer rigor from confident writing. Unstated is not the same as strong, and two thirds of
> abstracts say nothing here: guessing on those was measured to make this axis worse.
> 
> Adjustments: subtract 1 when no code is released and the procedure is not reproducible from the
> paper alone; subtract 1 when the method's cost grows in the number of components it adds (one
> loss per pair of experts, one module per domain) and the paper does not account for that growth;
> add 1 when the paper states its own limitation precisely enough that a reader could design the
> experiment that breaks it.
> 
> ### Load Scoring
> 
> What does it cost to get the usable result out? This is about the reader's effort, not quality.
> 
> - 9-10: the result cannot be taken without following the derivation -- a new theoretical
>   framework, unfamiliar mathematical machinery, or a proof that IS the contribution.
> - 7-8: substantial theory or an involved formalism, but the operational result is stated plainly
>   somewhere.
> - 4-6: ordinary methods paper; the recipe is legible from the paper's own description.
> - 1-3: the takeaway is a single decision or number a reader can act on immediately.
> 
> A high Load is not a criticism. It only says the paper is a project rather than a read.
> 
> ### Proximity Scoring
> 
> How close is this to the Active Lines stated below? This axis is about the reader, not the paper,
> and a paper can be excellent and distant at the same time.
> 
> - 9-10: squarely on a centre line -- the paper's core contribution is the thing the reader is
>   working on, and a result here changes what they would do next.
> - 7-8: on a centre line but from a direction they are not working from, or on an adjacent line
>   where the result carries over directly.
> - 5-6: adjacent: same stack, different layer; they would want to know it happened.
> - 3-4: far: recognisable as the same field, but nothing here reaches their work.
> - 1-2: another area entirely.
> 
> Judge distance from the reader's stated centre, NOT from whatever is currently prominent in the
> field. A paper everyone is discussing is not thereby close.
> 
> 
> ## Active Lines
> 
> What the reader is working on right now. This is the target the Proximity axis measures against,
> and it is the ONLY part of the prompt that is expected to change as the work changes. Everything
> else in the scoring prompt is about the paper; this is about the reader.
> 
> Why it exists: over two years of hand-tiered papers, the reader's three middle tiers turned out
> not to be a quality ladder at all. Measured within a single period, the share of papers sitting on
> the then-active line fell monotonically across them -- 57%, 36%, 18% -- while the quality axes were
> flat to three decimal places. Must-read, better-to-read and not-now is a distance, and without a
> statement of where the centre is there is nothing to measure distance from.
> 
> ### Centre
> 
> - Frontier model releases and technical reports, read for the architecture and training decisions
>   they disclose rather than for the results they report.
> - Architecture and training dynamics: what a layer is made of, what can be removed from it, and
>   what happens to optimisation when you do.
> 
> ### Adjacent
> 
> - Training algorithms that change what can be trained: asynchronous and low-communication
>   optimisation, parallelism with a new invariant, low-precision pretraining, scaling laws that
>   configure a run.
> - MoE where the contribution is routing, balance, specialisation, or dense-to-sparse structure.
> - Compression and sparsity whose mechanism is new and whose gain is unconditional.
> 
> ### Far
> 
> - Making a known design run faster: kernels, communication schedules, serving, inference.
> - Post-training, agents, benchmarks, interpretability that stops at cataloguing features.
> - Everything outside language-model training.
> 
> 
> ## Topic Registry
> Use exactly one PRIMARY_TOPIC_ID chosen from the stable topic IDs below.
> - frontier_models: Frontier Model Releases and Technical Reports
>   - Frontier model and technical reports that disclose an architecture or training decision: layer and attention design, normalization and residual choices, hybrid stacks, sparsity layout, tokenizer and data mixture, optimizer and schedule, precision, and the stability problems that had to be solved.
> - architecture_training: Architecture and Training Dynamics
>   - Architectural and optimisation mechanisms, and the training dynamics that explain them: attention and normalization design, positional schemes, state-space and recurrent stacks, tokenizer-free and learned-chunking models, non-autoregressive and discrete-diffusion generation, optimizers and parameterisations including hyperparameter transfer across scale, and work that removes a standard component and shows the model still trains.
> - training_systems: Training Algorithms That Change What Is Possible
>   - Distributed training algorithms that change what can be trained rather than how fast it runs: asynchronous, low-communication and decentralised optimisation, parallelism schemes with a new invariant, low-precision and 1-bit training when the claim is stability, and scaling laws including data-constrained regimes and critical batch size.
> - moe_training: MoE Where It Changes the Design Space
>   - Mixture-of-Experts work that opens or closes a design axis: differentiable and stable routing, the training/inference router gap, expert collapse, granularity and layout as a new axis, dense-to-MoE conversion, and MoE scaling laws that fix one quantity and vary another. MoE systems and inference work is out.
> - efficiency_scaling: Efficiency, Compression, and Large-Scale Training
>   - Compression, sparsity, quantization, pruning, low-rank and memory or cache efficiency whose mechanism is new and whose gain is unconditional.
> 
> ## Papers
> 
> [PAPER LIST HERE]
> 
> ## Instructions
> 
> Respond in JSONL. Output exactly one JSON object per paper, one per line:
> 
> {"ARXIVID":"...","COMMENT":"...","RELEVANCE":0,"NOVELTY":0,"EVIDENCE":0,"LOAD":0,"PROXIMITY":0,"PRIMARY_TOPIC_ID":"...","MATCHED_TOPIC_IDS":[],"TOPIC_MATCH_COMMENT":"...","HOTSPOT_PAPER_TAGS":[],"HOTSPOT_PAPER_COMMENT":"..."}
> 
> Rules:
> - ARXIVID: the arXiv ID.
> - COMMENT: identify the single strongest matching criterion. Be brief and specific. Do not rely on generic phrases like "language modeling" or "advancement". Do not mention non-matching criteria.
> - RELEVANCE: integer from 1 to 10.
> - NOVELTY: integer from 1 to 10, scoring the claim as stated.
> - EVIDENCE: integer from 1 to 10, scoring whether the demonstration reaches as far as the claim.
> - LOAD: integer from 1 to 10, scoring what it costs the reader to extract the usable result.
> - PROXIMITY: integer from 1 to 10, scoring distance from the stated Active Lines.
> - PRIMARY_TOPIC_ID: exactly one stable topic ID from the allowed topic registry.
> - MATCHED_TOPIC_IDS: zero or more stable topic IDs from the same allowed set. Include PRIMARY_TOPIC_ID when there are multiple matches.
> - TOPIC_MATCH_COMMENT: briefly explain why the primary topic is the best fit.
> - HOTSPOT_PAPER_TAGS: zero or more tags from this exact set only: `daily_hot`, `new_frontier`.
> - HOTSPOT_PAPER_COMMENT: briefly explain why the paper belongs in the daily hotspot paper feed when HOTSPOT_PAPER_TAGS is non-empty; otherwise use an empty string.
> - Use HOTSPOT_PAPER_TAGS sparingly. Most papers should return `[]`.
> - `daily_hot` means the paper feels broadly important to the day and belongs in the daily hotspot paper section even if it is not part of the personalized foundational reading list.
> - `new_frontier` means the paper appears to open a genuinely new direction, paradigm, or field, even if the work is still early.
> - Do not output markdown, code fences, or any extra text.