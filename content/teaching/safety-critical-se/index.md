---
title: "Software Engineering for Safety-Critical Systems"
summary: "Requirements, architecture, verification, and runtime assurance for systems that must not fail—extended for graduate students with queuing/reliability coupling, feedback control stability, and runtime assurance."
level: "Graduate course"
term: "2023–present"
math: true
tags:
  - Safety-Critical Systems
  - Verification
  - Runtime Assurance
  - Feedback Control
  - Reliability
materials:
  - title: "Course Syllabus & Reading List"
    type: "Syllabus"
    url: ""
  - title: "Lecture Slides & Case Studies"
    type: "Slides / Notes"
    url: ""
  - title: "Graduate Module — Feedback Control, Assurance & Fault-Tolerant Adaptation"
    type: "Seminar & Lab Notes"
    url: ""
---

## Course Overview

Focuses on requirements, architecture, verification, and runtime assurance for safety-critical systems where failures carry high operational, physical, or security consequences, including systems incorporating machine learning components.

## Core Topics

* Safety requirements, hazard analysis, and resilient system architectures
* Static and dynamic verification techniques
* Runtime assurance and fallback mechanisms for learning-enabled components

## Foundational Performance, Queuing & Reliability Models

Safety-critical and adaptive software systems depend on predictable timing, resource utilization, and reliability under load.

### 1. Queueing Theory & Little's Law

* **Single-Server Queue ($M/M/1$):** For arrival rate $\lambda$ and service rate $\mu$ with utilization $\rho = \frac{\lambda}{\mu}$ ($0 \leq \rho < 1$), expected queue length is $L = \frac{\rho}{1 - \rho}$ and expected response time is:

$$R = \frac{1}{\mu - \lambda}$$

* **Multi-Server Queue ($M/M/c$):** For $c$ parallel servers and per-server utilization $\rho = \frac{\lambda}{c \cdot \mu}$, the probability all servers are busy (Erlang-C) is:

$$P_0 = \left[ \sum_{n=0}^{c-1} \frac{(\lambda / \mu)^n}{n!} + \frac{(\lambda / \mu)^c}{c!(1 - \rho)} \right]^{-1}$$

  with expected response time:

$$R = \frac{1}{\mu} + \frac{P_0 \cdot \rho}{c(1 - \rho)\mu}$$

* **Little's Law & Bottleneck Utilization:** Average number of requests in the system satisfies $L = \lambda \times R$, resource utilization satisfies $U_i = X \times S_i$, and bottleneck throughput is bounded by $X_{\max} = \frac{1}{S_{\max}}$.

### 2. Scalability, Latency & Reliability

* **Amdahl's Law & Universal Scalability Law (USL):** Parallel speedup with $p$ processors is bounded by $S(p) = \frac{1}{(1 - \sigma) + \frac{\sigma}{p}}$ for parallelizable fraction $\sigma$, and refined under contention $\alpha$ and coherence penalty $\beta$ by:

$$S(p) = \frac{p}{1 + \alpha(p - 1) + \beta p(p - 1)}$$

* **Multi-Tier Response Time & Probabilistic Latency:** In a multi-tier system with service times $S_i$ and queue lengths $N_i$, tier response time is $R_i = S_i \times (1 + N_i)$ and total response time is $R_{\text{total}} = \sum_{i=1}^{n} R_i$. When service $i$ has response time $R_i$ and call probability $P_i$, expected latency is $E[R] = \sum_{i=1}^{n} P_i \times R_i$.
* **Reliability & Cost Trade-Off:** Exponential reliability is $R(t) = e^{-\lambda_{\text{fail}} t}$, and total operational cost combines infrastructure, latency, and failure costs:

$$C_{\text{total}} = C_{\text{infra}} + C_{\text{latency}} + C_{\text{failure}}$$

### 3. Discrete-Time PID Control & Dynamic Layered Queuing Networks (DLQN)

* **Continuous & Discrete-Time PID:** With tracking error $e(t) = R_{\text{target}} - R_{\text{actual}}$, continuous control action is $u(t) = K_p e(t) + K_i \int_{0}^{t} e(\tau)\,d\tau + K_d \frac{d}{dt}e(t)$. Sampled at discrete steps $k$ with interval $\Delta t$, error $e_k$, integral term $I_k = I_{k-1} + e_k \Delta t$, and derivative term $D_k = \frac{e_k - e_{k-1}}{\Delta t}$:

$$u_k = K_p e_k + K_i I_k + K_d D_k$$

* **Dynamic Layered Queuing Networks (DLQN):** Across interacting tasks $T_i$ with time-varying arrival rate $\lambda_i(t)$, service demand $S_i(t)$, utilization $U_i(t) = \frac{\lambda_i(t) S_i}{m_i(t)}$, and queue evolution:

$$\frac{dN_i(t)}{dt} = \lambda_i(t) - \mu_i(t) N_i(t)$$

  adaptive capacity adjustments $\Delta m_i$ can be driven by feedback control to keep utilization within target bounds.

## Advanced Graduate Module: Feedback Control, Assurance & Fault-Tolerant Adaptation

### Closed-Loop Stability & Performance–Safety Coupling

Safety-critical and learning-enabled software systems must maintain safe operation and bounded response times even under hardware faults, workload spikes, or model uncertainty. Drawing on queuing theory, reliability modeling, and feedback control, graduate students examine how **runtime adaptation and control loops** interact with safety guarantees:

* **Reliability & Degradation Under Load:** Component reliability and service latency are coupled through resource contention, queueing delay, and fault recovery dynamics. Pushing a multi-tier or learning-enabled pipeline near saturation ($\rho_i \to 1$) or compounding transient faults can violate timing deadlines and degrade assurance margins.
* **Adaptive Control with Safety Bounds:** When a feedback controller (such as discrete-time PID or adaptive resource scaling) adjusts system parameters $u_k$, controller gains must be analyzed for **stability, overshoot, and wind-up** so corrective actions do not induce oscillations or push the system into unsafe operating states.

### Constrained Assurance & Runtime Fallback

For systems incorporating machine learning or dynamic adaptation, graduate students study **runtime assurance architectures** that pair nominal/learning-enabled controllers with safety monitors, fallback/simplex modes, and explicit operating envelopes:

$$\text{Safety Margin } M(x_k, u_k) \geq \delta_{\text{safe}} \quad \forall k, \qquad \text{Failure / Degraded Mode: } R_{\text{sys}}(k) \leq R_{\text{safe, max}}$$

where state and actuation bounds are checked continuously against timing, reliability, and safety constraints rather than relying solely on offline average-case metrics.

### Graduate Seminar & Lab Prompts

1. **Stability & Overshoot Analysis:** Modify a discrete-time PID and dynamic resource-scaling simulation to test integral wind-up, measurement noise, and actuator delay; identify gain regimes that cause oscillation or deadline misses.
2. **Fault Injection & Chaos Verification:** Design fault-injection and degradation scenarios (node/service failure, latency spikes, or out-of-distribution inputs) and evaluate fallback/simplex transitions and recovery times.
3. **Assurance Case & Threat-to-Validity Critique:** Construct an assurance argument linking requirements, verification evidence, and runtime monitors for a safety-critical or ML-enabled system, explicitly documenting assumptions and residual risks.

## Simulation Example (Python)

```python
import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import odeint

time = 0.0
integral = 0.0
time_prev = -1e-6
e_prev = 0.0


def pid_controller(kp, ki, kd, setpoint, measurement):
    global time, integral, time_prev, e_prev

    offset = 320.0
    dt = max(time - time_prev, 1e-6)
    error = setpoint - measurement

    p_term = kp * error
    integral = integral + ki * error * dt
    d_term = kd * (error - e_prev) / dt

    mv = offset + p_term + integral + d_term

    e_prev = error
    time_prev = time
    return mv


def plant_model(t, temp, tq):
    epsilon = 1.0
    tau = 4.0
    tf = 300.0
    q = 2.0
    return (1.0 / (tau * (1.0 + epsilon))) * (tf - temp) + (q / (1.0 + epsilon)) * (tq - temp)


n_steps = 250
time_prev = 0.0
y0 = 300.0
dt = 0.1
y_sol = [y0]
t_sol = [time_prev]
tq_val = 320.0
setpoint = 310.0
integral = 0.0
e_prev = 0.0

for i in range(1, n_steps):
    time = i * dt
    tspan = np.linspace(time_prev, time, 10)
    tq_val = pid_controller(0.6, 0.2, 0.1, setpoint, y_sol[-1])
    yi = odeint(plant_model, y_sol[-1], tspan, args=(tq_val,), tfirst=True)
    t_sol.append(time)
    y_sol.append(yi[-1][0])
    time_prev = time

plt.figure(figsize=(8, 4.5))
plt.plot(t_sol, y_sol)
plt.xlabel("Time")
plt.ylabel("State / Temperature")
plt.title("Closed-Loop Feedback Simulation")
plt.grid(True)
plt.show()