---
title: "Software Quality Engineering (LOG8371)"
summary: "Software quality assurance, testing, anomaly prevention, fault tolerance, reliability engineering, performance modeling (SPE), PID autoscaling, and dynamic LQNs."
date: 2023-10-24
type: docs
math: true
weight: 30
tags: ["LOG8371", "SPE", "Quality Engineering", "Reliability", "Autoscaling"]
image:
  caption: "Embed rich media such as videos and LaTeX math"
---

Concepts relevant to software quality, quality assurance and testing, quality engineering and quality planning, anomaly prevention, defect classification, fault tolerance, software reliability engineering, quality models, QA technique comparisons, process improvement, and risk-driven quality planning.

---

## Lecture Notes

Slides: [Lec-01](slides/01_Intro.pdf), [Lec-05](slides/05_perf_eng.pdf), [Lec-06](slides/06_perf_model.pdf), [Lec-11](slides/11_security_testing.pdf), [Lec-12](slides/12_security_testing_2.pdf), [Lec-14](slides/14_Autoscaling.pdf)

---

## Course Outline

```mermaid
mindmap
  root((LOG8371))
    Module 1 (Qualité fonctionnelle, Fiabilité)
      Activités et processus de SQA
      Normes de qualité
      Assurance de qualité fonctionnelle
      Tests unitaires
      Tests automatiques
      Débogage
      Inspections, audits et revues
      Vérification et validation
      Intégration continue
      Livraison continue
      Conflits de fusion
    Module 2 (Efficacité)
      Performance
      Profiling
      Monitoring
      Allocation des ressources
      Modèle de performance
      Systèmes auto-adaptatifs
      Autoscaling
    Module 3 (Sécurité)
      Tests de pénétration
      Mitigation des attaques
      Chaos Engineering
      Systèmes auto-réparateurs
```

**Module 1 — Functional Quality & Reliability:** SQA processes, quality standards, unit and automated testing, debugging, inspections, audits and reviews, verification and validation, CI/CD, and merge conflicts.

**Module 2 — Efficiency (SPE):** Performance, profiling, monitoring, resource allocation, performance models, self-adaptive systems, and autoscaling.

**Module 3 — Security:** Penetration testing, attack mitigation, chaos engineering, and self-healing systems.

---

## Mathematical Models for SPE

> Software Performance Engineering (SPE) relies on quantitative models to analyze, predict, and optimize contention, response time, and throughput.

### 1. Queuing Theory Models

#### 1.1 Single Queue (`M/M/1`)

Arrival rate $\lambda$ and service rate $\mu$ (requests per second).

$$\rho = \frac{\lambda}{\mu}, \qquad 0 \le \rho < 1$$

$$L = \frac{\rho}{1 - \rho}, \qquad R = \frac{1}{\mu - \lambda}$$

#### 1.2 Multi-Server Queue (`M/M/c`)

With $c$ servers and utilization per server $\rho = \frac{\lambda}{c\mu}$:

$$P_0 = \left[ \sum_{n=0}^{c-1} \frac{(\lambda/\mu)^n}{n!} + \frac{(\lambda/\mu)^c}{c!(1-\rho)} \right]^{-1}$$

$$R = \frac{1}{\mu} + \frac{P_0 \cdot \rho}{c(1-\rho)\mu}$$

---

### 2. Core Laws & Scaling Models

**Little's Law** relates queue length, arrival rate, and response time:

$$L = \lambda \times R$$

**Utilization Law (Bottleneck)** bounds throughput by the slowest resource:

$$U_i = X \times S_i, \qquad X_{\max} = \frac{1}{S_{\max}}$$

**Amdahl's Law** models parallel speedup for parallelizable fraction $\sigma$ across $p$ processors:

$$S(p) = \frac{1}{(1-\sigma) + \frac{\sigma}{p}}$$

**Gunther's Universal Scalability Law (USL)** adds contention ($\alpha$) and coherence ($\beta$) penalties:

$$S(p) = \frac{p}{1 + \alpha(p-1) + \beta p(p-1)}$$

**Mean Value Analysis** estimates per-tier and total response time:

$$R_i = S_i(1 + N_i), \qquad R_{\text{total}} = \sum_{i=1}^{n} R_i$$

**Probabilistic Latency, Concurrency, Reliability, and Cost:**

$$E[R] = \sum_{i=1}^{n} P_i R_i, \qquad X = \frac{N}{R}, \qquad R(t) = e^{-\lambda t}, \qquad C_{\text{total}} = C_{\text{infra}} + C_{\text{latency}} + C_{\text{failure}}$$

---

## PID Controllers in SPE

A PID controller adjusts actuators (replicas, CPU limits, rate limits) from error $e(t) = R_{\text{target}} - R_{\text{actual}}$:

$$u(t) = K_p e(t) + K_i \int_0^t e(\tau)\,d\tau + K_d \frac{de(t)}{dt}$$

In discrete time at step $k$ with sampling interval $\Delta t$:

$$u_k = K_p e_k + K_i \sum_{i=0}^{k} e_i \Delta t + K_d \frac{e_k - e_{k-1}}{\Delta t}$$

### Ziegler-Nichols Tuning Reference

| Control Type | $K_p$ | $K_i$ | $K_d$ |
| :--- | :--- | :--- | :--- |
| P | $0.5 K_c$ | $0$ | $0$ |
| PI | $0.45 K_c$ | $1.2 K_c / T_c$ | $0$ |
| PID | $0.6 K_c$ | $2 K_c / T_c$ | $K_c T_c / 8$ |

### Stability (Laplace Domain)

$$U(s) = \left(K_p + \frac{K_i}{s} + K_d s\right) E(s), \qquad 1 + \left(K_p + \frac{K_i}{s} + K_d s\right) G_{\text{plant}}(s) = 0$$

---

## Dynamic Layered Queuing Networks (DLQN)

DLQN extends LQNs across tasks $T_i$, entries $E_i$, and calls $C_{ij}$ with time-varying arrival rates $\lambda_i(t)$ and service demands $S_i(t)$.

**Layer Response Time & Task Throughput:**

$$R_i = S_i + \frac{Q_i}{1 - \rho_i}, \qquad \rho_i = \frac{\lambda_i S_i}{m_i}, \qquad X_i = \frac{\lambda_i}{1 + \sum_{j \in C_i} P_{ij} R_j}$$

**Queue Evolution & Adaptive Capacity:**

$$\frac{dN_i(t)}{dt} = \lambda_i(t) - \mu_i(t) N_i(t), \qquad m_i(t) = \max\left(1, \frac{\lambda_i(t) S_i}{\rho_{\max}}\right), \qquad \mu_i(t) = \frac{m_i(t)}{S_i}$$

**End-to-End System Metrics:**

$$R_{\text{sys}}(t) = \sum_{i=1}^{n} P_i R_i(t), \qquad U_i(t) = \frac{\lambda_i(t) S_i}{m_i(t)}, \qquad X_{\text{sys}}(t) = \frac{\lambda_{\text{entry}}(t)}{1 + \sum_{i=1}^{n} P_i R_i(t)}$$

---

## Simulation Reference (Python / PID)

```python
import matplotlib.pyplot as plt
import numpy as np
from scipy.integrate import odeint

time = 0.0
integral = 0.0
time_prev = -1e-6
e_prev = 0.0


def pid(kp, ki, kd, setpoint, measurement, offset=320.0):
    global time, integral, time_prev, e_prev
    dt = max(time - time_prev, 1e-6)
    err = setpoint - measurement
    integral += ki * err * dt
    deriv = kd * (err - e_prev) / dt
    mv = offset + kp * err + integral + deriv
    e_prev = err
    time_prev = time
    return mv


def system(t, temp, tq):
    epsilon = 1.0
    tau = 4.0
    tf = 300.0
    q = 2.0
    return (tf - temp) / (tau * (1 + epsilon)) + (q / (1 + epsilon)) * (tq - temp)