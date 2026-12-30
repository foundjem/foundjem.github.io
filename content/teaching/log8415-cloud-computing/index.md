---
title: "Advanced Concpets in Cloud Computing (LOG8415E)"
summary: "Multi-tenant architectures, virtualization, distributed analytics, and assurance—covering IaaS/PaaS/SaaS/SDN platforms, cloud migration, SLAs, security/legal risk assessment, and quantitative reliability models."
level: "Graduate"
term: "39 Hours (13 Sessions)"
math: true
tags:
  - Cloud Computing
  - Multi-Tenancy
  - Virtualization
  - Distributed Analytics
  - Cloud Security
  - SLAs & Assurance
materials:
  - title: "Course Syllabus & Reading List (EN / FR)"
    type: "Syllabus"
    url: ""
  - title: "Lecture Notes & Architecture Labs"
    type: "Notes / Labs"
    url: ""
  - title: "Seminar Module — Migration, SLAs & Multi-Tenant Assurance"
    type: "Seminar & Critiques"
    url: ""
---

## Overview

**LOG8415E (Advanced Concepts in Cloud Computing)** examines how large-scale, multi-tenant cloud platforms are engineered, operated, migrated, and assured. Rather than treating the cloud as an opaque utility, the course connects low-level systems mechanisms—hypervisors, isolation boundaries, network overlays, and distributed data engines—to architectural trade-offs in latency, availability, economics, compliance, and security.

## Core Concepts & Architecture

### Service Models & Shared Responsibility
Cloud offerings (IaaS, PaaS, SaaS, Serverless/FaaS, and SDN) shift control-plane ownership and operational risk between provider and tenant:

<div class="matrix-wrap">
  <table class="resp-matrix">
    <thead>
      <tr>
        <th scope="col">Layer / Responsibility</th>
        <th scope="col">IaaS</th>
        <th scope="col">PaaS</th>
        <th scope="col">SaaS / FaaS</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td>Data, Auth &amp; App Logic</td>
        <td><span class="badge badge--tenant">Tenant</span></td>
        <td><span class="badge badge--tenant">Tenant</span></td>
        <td><span class="badge badge--shared">Tenant*</span></td>
      </tr>
      <tr>
        <td>Runtime &amp; Frameworks</td>
        <td><span class="badge badge--tenant">Tenant</span></td>
        <td><span class="badge badge--provider">Provider</span></td>
        <td><span class="badge badge--provider">Provider</span></td>
      </tr>
      <tr>
        <td>OS Kernel &amp; Patching</td>
        <td><span class="badge badge--tenant">Tenant</span></td>
        <td><span class="badge badge--provider">Provider</span></td>
        <td><span class="badge badge--provider">Provider</span></td>
      </tr>
      <tr>
        <td>Hypervisor / MicroVM</td>
        <td><span class="badge badge--provider">Provider</span></td>
        <td><span class="badge badge--provider">Provider</span></td>
        <td><span class="badge badge--provider">Provider</span></td>
      </tr>
      <tr>
        <td>Physical Compute / Net / DC</td>
        <td><span class="badge badge--provider">Provider</span></td>
        <td><span class="badge badge--provider">Provider</span></td>
        <td><span class="badge badge--provider">Provider</span></td>
      </tr>
    </tbody>
  </table>
  <p class="matrix-note">*Tenant still governs access policies, key management, and data classification.</p>
</div>

### Virtualization Theory & Isolation Trade-Offs
Virtualization decouples hardware resources from guest execution via trap-and-emulate, hardware-assisted extensions (Intel VT-x / AMD-V), paravirtualization, and lightweight sandboxing:

* **Type-1 Hypervisors &amp; MicroVMs:** Strong hardware-enforced memory/CPU isolation (EPT/NPT), slower cold starts than containers, smaller attack surface when paired with minimal device models.
* **OS-Level Containers:** Shared host kernel; high density and fast startup, but noisy-neighbor and kernel-escape risks demand namespaces, `seccomp`, cgroups, and rootless runtimes.
* **Serverless / Ephemeral Execution:** Amortizes idle capacity via snapshotting and copy-on-write memory, introducing cold-start tail latency and state-externalization constraints.

### Distributed Data Systems (MapReduce, NoSQL, Spark)
At cloud scale, data movement dominates runtime:

<div class="pipeline-strip" aria-label="Distributed data pipeline flow">
  <div class="pipeline-node">
    <strong>Object Store / DFS</strong>
    <small>Locality-aware splits</small>
  </div>
  <span class="pipeline-arrow" aria-hidden="true">→</span>
  <div class="pipeline-node">
    <strong>Map / Narrow Ops</strong>
    <small>Shuffle &amp; spill (net + disk I/O)</small>
  </div>
  <span class="pipeline-arrow" aria-hidden="true">→</span>
  <div class="pipeline-node">
    <strong>Reduce / Wide Ops</strong>
    <small>Checkpoints, lineage, retries</small>
  </div>
</div>

* **CAP &amp; PACELC Reasoning:** Partition tolerance forces trade-offs between linearizability and availability under network splits; latency vs. consistency trade-offs persist even during healthy operation.
* **Execution Engines:** Disk-heavy batch pipelines (MapReduce) vs. in-memory DAG execution with lineage recovery (Spark) and schema-flexible partitioning (NoSQL).

### Cloud Architectural Patterns &amp; Multi-Tenancy
Multi-tenant systems balance cost amortization against blast-radius containment:

* **Isolation Models:** Silo (dedicated stack per tenant), Bridge/Pool (shared compute with tenant-scoped keys/schemas), and hybrid tiers for enterprise SLAs.
* **Resilience Patterns:** Circuit breakers, bulkheads, idempotent retries with jitter, backpressure, CQRS/event sourcing, and cell-based architectures to bound failure domains.

### Migration, Interoperability, SLAs &amp; Governance
* **Migration Strategies:** Rehost, replatform, refactor, and retire—governed by egress costs, data gravity, state synchronization windows, and rollback readiness.
* **Interoperability &amp; Lock-In:** API/format abstraction vs. native managed-service leverage; portability is rarely free once control planes and IAM semantics diverge.
* **SLAs &amp; Risk Assurance:** Translating p99/p99.9 latency and availability targets into error budgets, contractual remedies, threat models (STRIDE/MITRE), auditability, and jurisdictional/data-residency compliance.

## Formal Foundations & Quantitative Models

<div class="math-showcase">
  <article class="math-card">
    <div class="math-card__meta">
      <span class="math-tag">Availability &amp; SLOs</span>
      <span class="math-code">EQ-01</span>
    </div>
    <h3>Composite Availability &amp; Error Budgets</h3>
    <div class="math-formula">
      $$A_{\text{sys}} = \prod_{i=1}^{n} A_i^{\,m_i}, \qquad \text{Budget} = (1 - A_{\text{SLO}}) \cdot T$$
    </div>
    <p>
      Serial dependencies multiply failure probability; redundant cells ($m_i$) raise ceiling availability
      only up to shared control-plane and DNS/IAM coupling limits.
    </p>
  </article>

  <article class="math-card">
    <div class="math-card__meta">
      <span class="math-tag">Consistency &amp; Latency</span>
      <span class="math-code">EQ-02</span>
    </div>
    <h3>PACELC Trade-Off Surface</h3>
    <div class="math-formula">
      $$\mathcal{L}(R, W, Q) = \mathbb{P}(\text{Part})\cdot\mathbf{1}_{\neg A} + \bigl(1-\mathbb{P}(\text{Part})\bigr)\cdot \alpha\,\Delta t_{\text{repl}}(Q)$$
    </div>
    <p>
      Captures quorum sizing ($Q$), replica lag ($\Delta t_{\text{repl}}$), and partition risk—showing why
      stronger linearizability inflates tail latency even outside outages.
    </p>
  </article>

  <article class="math-card">
    <div class="math-card__meta">
      <span class="math-tag">Migration Economics</span>
      <span class="math-code">EQ-03</span>
    </div>
    <h3>Data-Gravity Cutover Cost</h3>
    <div class="math-formula">
      $$C_{\text{mig}}(\tau) = \underbrace{c_{\text{egress}}\,D_0}_{\text{transfer}} + \underbrace{\lambda\,R_{\text{mut}}\,\tau}_{\text{dual-write}} + \underbrace{\gamma\,\mathbb{E}[\text{Downtime}(\tau)]}_{\text{SLA penalty}}$$
    </div>
    <p>
      Balances bulk egress, mutation rate ($R_{\text{mut}}$), and cutover window ($\tau$) to pick between
      big-bang maintenance windows and shadow dual-writes.
    </p>
  </article>

  <article class="math-card">
    <div class="math-card__meta">
      <span class="math-tag">Multi-Tenancy</span>
      <span class="math-code">EQ-04</span>
    </div>
    <h3>Blast-Radius &amp; Noisy-Neighbor Bound</h3>
    <div class="math-formula">
      $$\mathcal{R}_{\text{tenant}} = \frac{1}{k}\sum_{j=1}^{k} \Pr\!\left(L_{p99}^{(j)} &gt; \tau_{\text{SLO}} \,\middle|\, \text{Contention}\right)\cdot \text{Impact}_j$$
    </div>
    <p>
      Quantifies silo vs. pooled isolation: shrinking cell size ($k$) lowers cross-tenant tail spikes at the
      cost of higher idle capacity and control-plane overhead.
    </p>
  </article>
</div>

<div class="regime-diagram">
  <div class="regime-diagram__header">
    <strong>Architectural Regime Map</strong>
    <span>Isolation vs. Operational Coupling</span>
  </div>
  <div class="regime-grid">
    <div class="regime-cell regime-cell--silo">
      <span class="regime-title">Silo / MicroVM</span>
      <small>Strongest blast-radius cap · Highest idle cost</small>
    </div>
    <div class="regime-cell regime-cell--hybrid">
      <span class="regime-title">Cell-Based Pool</span>
      <small>Bounded noisy neighbors · Sharded SLOs</small>
    </div>
    <div class="regime-cell regime-cell--serverless">
      <span class="regime-title">Ephemeral / FaaS</span>
      <small>Zero idle tax · Cold-start &amp; state-hop risk</small>
    </div>
  </div>
</div>
