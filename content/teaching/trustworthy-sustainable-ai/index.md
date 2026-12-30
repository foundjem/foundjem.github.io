---
title: "Trustworthy & Sustainable AI Systems"
summary: "Covers measurement of trustworthiness (robustness, fairness, transparency) and sustainability (energy, carbon, maintainability), runtime assurance, and engineering practices for AI inside software ecosystems—extended for graduate study with multi-objective trade-offs, lifecycle carbon/energy accounting, and assurance under drift."
level: "Graduate course"
term: "2024–present"
math: true
tags:
  - Trustworthy AI
  - Sustainable AI
  - Runtime Assurance
  - Software Ecosystems
  - Green AI
materials:
  - title: "Course Syllabus & Reading List"
    type: "Syllabus"
    url: ""
  - title: "Lecture Slides & Notebooks"
    type: "Slides / Code"
    url: ""
  - title: "Graduate Module — Joint Trustworthiness, Sustainability & Ecosystem Assurance"
    type: "Seminar & Lab Notes"
    url: ""
---

## Overview

Explores how to measure, engineer, and assure AI-enabled software systems so they remain reliable, transparent, fair, and environmentally sustainable across their lifecycle, from model training and ecosystem integration to runtime operation and maintenance.

## Core Topics

* Trustworthiness dimensions: robustness, reliability, transparency, and fairness
* Sustainability metrics: energy consumption, carbon footprint, and long-term maintainability
* Runtime assurance and verification for AI-driven software ecosystems

## Foundational Measurement & Lifecycle Framing

Engineering trustworthy and sustainable AI systems requires moving beyond single-number accuracy benchmarks to evaluate behavior across shifted distributions, protected groups, and full software/hardware lifecycles.

* **Distributional & Adversarial Robustness:** Measuring worst-case or expected performance degradation under perturbations $\delta$ (e.g., $\max_{\|\delta\| \le \epsilon} \ell(f_\theta(x + \delta), y)$) and natural/temporal distribution shifts.
* **Group & Individual Fairness:** Quantifying disparities in error rates, selection rates, or calibration across sensitive subgroups $g \in \mathcal{G}$ (such as demographic parity, equalized odds, or predictive parity).
* **Operational & Lifecycle Sustainability:** Accounting for training, fine-tuning, inference, data storage/pipelines, and ongoing maintenance overhead across software releases.

## Advanced Graduate Concepts & Mathematical Models

### 1. Lifecycle Energy & Carbon Accounting in AI Software Systems

Sustainable AI engineering treats compute, energy, and carbon not as afterthoughts, but as first-class engineering constraints across both offline training/retraining and online inference.

* **Operational Energy & Carbon Emissions:** Across a training run or inference workload of duration $T$, total energy $E$ (in $\text{kWh}$) depends on hardware power draw $P_{\text{hw}}(t)$ and Power Usage Effectiveness ($\text{PUE}$), while operational carbon emissions $C_{\text{op}}$ (in $\text{kgCO}_2\text{e}$) couple energy with time- and region-varying grid carbon intensity $I_{\text{grid}}(t)$:

$$
E = \text{PUE} \int_0^T P_{\text{hw}}(t)\,dt, \qquad C_{\text{op}} = \int_0^T \text{PUE} \cdot P_{\text{hw}}(t) \cdot I_{\text{grid}}(t)\,dt
$$

* **Amortized Inference & Retraining Cost:** When a model or agentic pipeline is retrained periodically at interval $\Delta T_{\text{retrain}}$ with training footprint $C_{\text{train}}$ and serves request rate $\lambda_{\text{inf}}$ with per-request energy $e_{\text{inf}}$, amortized per-query carbon intensity links model freshness with sustainability:

$$
c_{\text{query}} \approx \frac{C_{\text{train}}}{\lambda_{\text{inf}}\,\Delta T_{\text{retrain}}} + e_{\text{inf}} \cdot \bar{I}_{\text{grid}}
$$

* **Structural & Maintainability Debt:** High model complexity, tight coupling to brittle data/dependency pipelines, and frequent emergency patches increase long-term maintenance effort and technical debt—especially across shared software ecosystems and supply chains.

### 2. Multi-Objective Pareto Trade-Offs & Constrained Optimization

Trustworthiness and sustainability goals can reinforce or conflict with one another (for instance, adversarial training, ensemble/verification checks, or frequent retraining may improve robustness/freshness while increasing latency, energy, or compute cost).

* **Constrained & Pareto Formulation:** Graduate students model design choices $\theta$ (architecture, quantization/compression, routing/cascading, retraining cadence, or guardrails) as a constrained multi-objective problem balancing task loss $\mathcal{L}_{\text{task}}$, fairness gap $\Delta_{\text{fair}}$, robustness risk $\mathcal{R}_{\text{rob}}$, and emissions/energy $C_{\text{total}}$:

$$
\min_{\theta \in \Theta} \; \Bigl( \mathcal{L}_{\text{task}}(\theta),\; \Delta_{\text{fair}}(\theta),\; \mathcal{R}_{\text{rob}}(\theta),\; C_{\text{total}}(\theta) \Bigr)
\quad \text{subject to} \quad
\text{Latency}_{p95}(\theta) \le \tau_{\text{sla}}, \quad \text{FairnessViolation}(\theta) \le \delta_{\text{fair}}
$$

* **Dynamic Routing, Quantization & Cascading:** Lightweight models, early-exit/cascading policies, or carbon-aware scheduling can defer heavy models or non-urgent batch jobs when grid intensity $I_{\text{grid}}(t)$ is high or confidence is sufficient, subject to safety and accuracy floors.

### 3. Software Ecosystems, Drift & Runtime Assurance

In real-world software ecosystems, AI components interact with upstream libraries, external APIs, evolving data distributions, and autonomous/agentic workflows.

* **Ecosystem Dependency & Drift Propagation:** Changes in upstream packages, data schemas, or user behavior can induce concept/covariate drift or regressions across downstream consumers. A system may appear accurate on static validation sets yet fail silently in production when inputs shift or tool/API preconditions change.
* **Runtime Assurance & Guardrails:** Rather than relying solely on static pre-deployment testing, graduate students study runtime monitors, uncertainty/out-of-distribution detectors, abstention/fallback mechanisms, and human-in-the-loop escalation that trigger when confidence drops or safety/fairness constraints risk violation.
* **Auditability, Provenance & Threat-to-Validity:** Reproducible telemetry (data/model lineage, energy measurement methodology, evaluation slices, and failure modes) is essential so sustainability and trustworthiness claims are verifiable rather than cherry-picked.

## Graduate Seminar & Lab Prompts

1. **Accuracy–Fairness–Carbon Trade-Off Study:** Train or evaluate models across compression/quantization levels, subgroup slices, and retraining schedules; plot the Pareto frontier relating accuracy, fairness disparity, and energy/carbon cost.
2. **Carbon- & Latency-Aware Inference/Scheduling:** Simulate workloads with time-varying arrival rates and grid carbon intensity; compare naive vs. threshold/cascading or deferrable execution policies on SLA compliance and total emissions.
3. **Ecosystem Drift & Assurance Audit:** Inject distribution shift, noisy telemetry, or upstream dependency changes into an AI-enabled workflow; design runtime checks/fallbacks and document threats to validity and measurement assumptions.