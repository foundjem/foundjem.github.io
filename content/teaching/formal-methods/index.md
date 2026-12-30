---
title: "Introduction to Formal Methods"
summary: "Model checking, temporal logic, and their application to concurrent, reactive, and AI-augmented systems—extended for graduate study with probabilistic/timed verification, compositional reasoning, and formal assurance of learning-enabled systems."
level: "Undergraduate / Graduate"
term: "2022–2024"
math: true
tags:
  - Formal Methods
  - Model Checking
  - Temporal Logic
  - Verification
  - Runtime Assurance
materials:
  - title: "Course Syllabus & Reading List"
    type: "Syllabus"
    url: ""
  - title: "Lecture Notes & Problem Sets"
    type: "Notes / Exercises"
    url: ""
  - title: "Graduate Module — Probabilistic, Timed & AI-Augmented Verification"
    type: "Seminar & Lab Notes"
    url: ""
---

## Overview

Introduces mathematical specification and automated verification techniques for concurrent, reactive, and AI-augmented systems, progressing from foundational transition systems and temporal logic to scalable and stochastic formal methods.

## Core Topics

* Propositional and temporal logics (LTL, CTL, CTL*) for specifying safety, liveness, and fairness properties
* Model checking algorithms, state-space exploration, symbolic representations (BDDs, SAT/SMT), and counterexample analysis
* Applying formal methods to concurrent, reactive, and AI-augmented software

## Foundational Specification & Model Checking

### 1. Transition Systems & Temporal Logic

A Kripke structure or labeled transition system models system states $S$, initial states $S_0 \subseteq S$, transition relation $\rightarrow \;\subseteq S \times S$, and atomic proposition labeling $L : S \to 2^{AP}$.

* **Safety vs. Liveness:** Safety properties informally state that *"something bad never happens"* (invariant $\Box \neg \text{bad}$), whereas liveness properties state that *"something good eventually happens"* ($\Box \Diamond \text{req}$).
* **Linear vs. Branching Time:** Linear Temporal Logic (LTL) evaluates formulas along execution paths $\pi = s_0 s_1 s_2 \dots$, while Computation Tree Logic (CTL) quantifies over paths at each state ($\forall$ and $\exists$ paired with path operators).

$$
\pi \models \Box \varphi \iff \forall i \ge 0,\; \pi^i \models \varphi, \qquad \pi \models \Diamond \varphi \iff \exists i \ge 0,\; \pi^i \models \varphi, \qquad \pi \models \varphi \mathbin{\mathcal{U}} \psi \iff \exists k \ge 0,\; \pi^k \models \psi \land \forall 0 \le j < k,\; \pi^j \models \varphi
$$

### 2. State-Space Explosion & Symbolic Verification

Explicit-state exploration scales poorly when concurrent components introduce exponential interleavings ($|S| = \prod_i |S_i|$).

* **Partial-Order Reduction (POR):** Exploits commutativity of independent transitions in concurrent programs to explore a representative subset of interleavings without losing property satisfaction (for $\text{LTL}_{-X}$ / stutter-invariant properties).
* **Symbolic & Bounded Model Checking (BMC):** Represents transition relations and state sets via Binary Decision Diagrams (BDDs) or encodes unrolled executions of length $k$ into propositional/SMT formulas checked by SAT/SMT solvers.
* **Counterexample-Guided Abstraction Refinement (CEGAR):** Starts with a coarse abstract model; if a spurious counterexample is found on an abstract path, refines the predicate or state partition and repeats.

## Advanced Graduate Topics & Concepts

### 1. Probabilistic, Stochastic & Timed Systems

Real-world reactive, distributed, and safety-critical systems exhibit timing constraints, random failures, and stochastic workloads rather than purely nondeterministic choices.

* **Markov Decision Processes (MDPs) & Probabilistic CTL (PCTL):** Distinguish nondeterministic choices (such as scheduling or adversarial actions) from probabilistic transitions. Graduate students analyze reachability and reward bounds:

$$
\mathbb{P}_{\max}\bigl(\Diamond_{\le k}\, \text{Unsafe}\bigr) \le \epsilon_{\text{risk}}, \qquad \mathbb{E}_{\min}\bigl[\text{RecoveryCost}\bigr]
$$

* **Timed Automata & Real-Time Logics (MTL / TCTL):** Model clock variables, invariants, and urgency constraints where deadlines and response bounds must hold across continuous or dense time.

### 2. Compositional Reasoning & Assume-Guarantee Contracts

Monolithic verification rarely scales to multi-component architectures or evolving software ecosystems.

* **Assume-Guarantee (A/G) Reasoning:** Proves that component $M_1$ satisfies guarantee $G_1$ *assuming* environment behavior $A_1$, and $M_2$ satisfies $G_2$ *assuming* $A_2$, where discharge rules relate $G_1 \Rightarrow A_2$ and $G_2 \Rightarrow A_1$ (carefully handling circularity).
* **Contract-Based Design:** Separates behavioral interfaces (assumptions and guarantees) from concrete implementations, enabling modular replacement, refinement checking, and interface compatibility analysis.

### 3. Formal Methods for AI-Augmented & Learning-Enabled Systems

Integrating neural networks or learned policies into software breaks classical assumptions of full observability, exact dynamics, and purely symbolic specifications.

* **Neural Network Verification & Reachability:** Computes over-approximations of reachable output sets (via abstract interpretation, zonotopes, polyhedra, or SMT/MILP encodings) for input perturbations $x' \in \mathcal{B}_\epsilon(x)$ to check local robustness or safety invariants:

$$
\forall x' \in \mathcal{B}_\epsilon(x),\; f_\theta(x') \in \mathcal{S}_{\text{safe}}
$$

* **Shield Synthesis & Runtime Assurance (RTA):** Combines a high-performance or learning-enabled controller with a formally synthesized *shield* or safety monitor that intervenes or switches to a verified fallback/simplex mode when a state approaches a violation boundary.
* **Limits & Threats to Validity:** Distribution shift, high-dimensional perception inputs, non-linear activation dynamics, and approximate abstractions mean formal guarantees are always relative to model assumptions, threat models, and operating envelopes.

## Graduate Seminar & Lab Prompts

1. **Counterexample & Refinement Analysis:** Construct a concurrent mutual-exclusion or protocol model with a subtle interleaving bug; compare explicit counterexamples against CEGAR refinement steps.
2. **Probabilistic & Timed Trade-Offs:** Model a fault-prone service or controller with timing deadlines and stochastic retry/failure rates; evaluate sensitivity to probability thresholds and clock bounds.
3. **Shield / Runtime Assurance Prototype:** Pair a nominal or learning-based policy with a discrete/shielded safety monitor on a small control or resource-management problem; analyze intervention frequency, fallback behavior, and modeling assumptions.