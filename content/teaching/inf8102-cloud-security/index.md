---
title: "Cloud Security (INF8102)"
summary: "Key cloud computing concepts, dependability and security in the cloud, IAM, secure configuration management, data protection and automation, networking and logging, compliance, incident response, penetration testing, and mobile cloud security."
date: 2023-10-24
type: docs
math: true
weight: 40
tags: ["INF8102", "Cloud Security", "Python", "Shell", "Docker", "Kubernetes"]
image:
  caption: "Cloud security models, threat landscapes, and attack lifecycles"
---

Key cloud computing concepts, dependability and security in the cloud, identity and access management, secure configuration management, data protection and automation, networking and logging, compliance, incident response, penetration testing, and security in mobile cloud environments.

---

## Lecture Notes

Slides: [Lec-1-1](slides/Lec-1-1-Intro_Infonuagique.pdf), [Lec-1-2](slides/Lec-1-2-Intro_Infonuagique.pdf), [Lec-2-1](slides/Lec-2-1-Gestion_Identite_Acces.pdf), [Lec-2-2](slides/Lec-2-2-Gestion_Identite_Acces.pdf), [Lec-3-1](slides/Lec-3-1-Gestion_Configuration.pdf), [Lec-3-2](slides/Lec-3-2-Security_Configuration.pdf)

---

## Complex Mathematical Model for Cloud Security

Cloud security integrates probability theory, queuing models, differential equations, and Markov processes to analyze attack surfaces, defense mechanisms, and system reliability across IAM, data protection, compliance, logging, and incident response.

### 1. Notation and Key Parameters

| Symbol | Definition |
| :--- | :--- |
| $A(t)$ | Rate of incoming access requests (authentication, API calls) at time $t$ |
| $P_{\text{auth}}$ | Probability of a user successfully authenticating |
| $T_{\text{auth}}$ | Authentication processing time |
| $\lambda_{\text{attack}}$ | Rate of attack attempts (DDoS, brute force, SQL injection) |
| $P_{\text{detect}}$ | Probability of an attack being detected |
| $P_{\text{mitigate}}$ | Probability of mitigation succeeding |
| $C_{\text{data}}$ | Data confidentiality level (measured in entropy) |
| $P_{\text{leak}}$ | Probability of a data breach |
| $R_{\text{comp}}$ | Compliance risk score |
| $U_{\text{log}}$ | Utilization of logging infrastructure |
| $X_{\text{log}}$ | Log analysis throughput |
| $S_{\text{cloud}}$ | Overall cloud security risk level |
| $R_{\text{resp}}(t)$ | Incident response time at time $t$ |

### 2. Identity and Access Management (IAM) Model

Authentication response time under capacity $\mu_{\text{auth}}$ (with queue buildup when $A(t) > \mu_{\text{auth}}$):

$$R_{\text{auth}} = T_{\text{auth}} + \frac{A(t)}{\mu_{\text{auth}} - A(t)}$$

Attack detection probability with IDS efficiency $\beta$ and compromised session probability with bypass probability $P_{\text{bypass}}$:

$$P_{\text{detect}} = 1 - e^{-\beta \lambda_{\text{attack}}}, \qquad P_{\text{compromised}} = (1 - P_{\text{auth}}) P_{\text{bypass}} + P_{\text{leak}}$$

### 3. Secure Configuration Management

Configuration drift $D(t)$ with misconfiguration rate $\alpha$, baseline security probability $P_{\text{secure}}$, patching rate $\gamma$, and equilibrium $D_{\text{eq}}$:

$$\frac{dD(t)}{dt} = \alpha (1 - P_{\text{secure}}) - \gamma D(t), \qquad D_{\text{eq}} = \frac{\alpha (1 - P_{\text{secure}})}{\gamma}$$

### 4. Data Protection and Encryption Model

Breach probability using entropy $C_{\text{data}}$ and encryption effectiveness $\eta$, alongside data loss rate with breach impact $S_{\text{impact}}$:

$$P_{\text{leak}} = 1 - e^{-\eta C_{\text{data}}}, \qquad L_{\text{data}}(t) = \lambda_{\text{attack}} (1 - P_{\text{mitigate}}) S_{\text{impact}}$$

### 5. Network Security and Log Analysis

Log processing delay and utilization for log arrival rate $\lambda_{\text{log}}$ and analysis capacity $\mu_{\text{log}}$:

$$R_{\text{log}} = \frac{1}{\mu_{\text{log}} - \lambda_{\text{log}}}, \qquad U_{\text{log}} = \frac{\lambda_{\text{log}}}{\mu_{\text{log}}}$$

### 6. Compliance, Incident Response, and Overall Risk

Compliance risk score across $N$ regulatory factors:

$$R_{\text{comp}} = \sum_{i=1}^{N} w_i P_{\text{non-compliance}, i}$$

Incident response time and response success probability:

$$R_{\text{resp}}(t) = T_{\text{detect}} + T_{\text{analysis}} + T_{\text{mitigation}}, \qquad P_{\text{success}} = P_{\text{detect}} \cdot P_{\text{analysis}} \cdot P_{\text{mitigate}}$$

Overall cloud security risk and constrained minimization objective:

$$S_{\text{cloud}} = w_1 P_{\text{compromised}} + w_2 P_{\text{leak}} + w_3 U_{\text{log}} + w_4 R_{\text{comp}}$$

$$\min_{P_{\text{auth}},\, P_{\text{mitigate}},\, \mu_{\text{log}}} S_{\text{cloud}} \quad \text{s.t.} \quad P_{\text{auth}} \ge 0.95,\; P_{\text{mitigate}} \ge 0.9,\; U_{\text{log}} \le 0.8$$

---

## Deep Mathematical Models in Cybersecurity

### 1. Intrusion Detection (Markov Chains)

First-order Markov transition property, transition matrix $P$, and anomaly deviation score against baseline $P_{\text{baseline}}$:

$$P(X_{t+1} \mid X_t, X_{t-1}, \dots, X_0) = P(X_{t+1} \mid X_t)$$

$$P = \begin{bmatrix} P_{11} & P_{12} & \cdots & P_{1n} \\ P_{21} & P_{22} & \cdots & P_{2n} \\ \vdots & \vdots & \ddots & \vdots \\ P_{n1} & P_{n2} & \cdots & P_{nn} \end{bmatrix}, \qquad S_t = \sum_{i=1}^{n} \left\vert{} P(X_{t+1} \mid X_t) - P_{\text{baseline}}(X_{t+1} \mid X_t) \right\vert{}$$

### 2. Attack Modeling (Game Theory)

Zero-sum payoff $U(A, D)$ with attack cost $C(A)$, benefit $B(A, D)$, detection probability $P(D)$, and defense cost $C(D)$, with equilibrium conditions:

$$U(A, D) = -C(A) + B(A, D) - P(D) C(D), \qquad \frac{\partial U}{\partial A} = 0,\quad \frac{\partial U}{\partial D} = 0$$

### 3. Cyber Risk Assessment

Expected risk and Poisson-Gamma loss distribution:

$$R = \sum_{i=1}^{n} P(A_i) I(A_i), \qquad L(x) = \int_0^x P_{\text{attack}}(\lambda) P_{\text{loss}}(x \mid \lambda)\,d\lambda$$

$$P_{\text{attack}}(\lambda) = \frac{\lambda^k e^{-\lambda}}{k!}, \qquad P_{\text{loss}}(x \mid \lambda) = \frac{\beta^\alpha x^{\alpha-1} e^{-\beta x}}{\Gamma(\alpha)}$$

### 4. Cryptographic Key Strength

Key entropy and brute-force probability over time $t$:

$$H(K) = -\sum_{i=1}^{n} P(k_i) \log_2 P(k_i), \qquad P_{\text{break}}(t) = 1 - e^{-t / T_{\text{search}}}$$

### 5. Traffic Anomaly Detection (GMM)

Gaussian Mixture Model likelihood across $K$ components:

$$P(x) = \sum_{i=1}^{K} w_i \mathcal{N}(x \mid \mu_i, \Sigma_i), \qquad L = \prod_{i=1}^{N} P(x_i)$$

### 6. Security Investment Optimization

Budgeted defense allocation under total budget $B$ and optimality condition:

$$\max_{x} U(x) = \sum_{i=1}^{n} P(A_i)\bigl(I(A_i) - C(x_i)\bigr) \quad \text{s.t.} \quad \sum_{i=1}^{n} x_i \le B, \qquad \frac{\partial U}{\partial x_i} = \lambda$$

### 7. Botnet Propagation (SIS Model) and Malware Detection (SVM)

Compartmental SIS dynamics and equilibrium threshold:

$$\frac{dS}{dt} = -\beta S I + \gamma I, \qquad \frac{dI}{dt} = \beta S I - \gamma I, \qquad I^* = \frac{\beta S^*}{\gamma}$$

Maximum-margin SVM classification objective:

$$\max_{w, b} \frac{1}{\Vert{}w\Vert{}} \sum_{i=1}^{n} y_i (w^T x_i + b) \ge 1$$

---

## Code Reference

### 1. Attack Modeling with Game Theory (Zero-Sum Game)

```python
import nashpy as nash
import numpy as np

payoff_matrix = np.array([
    [-10, -5, -20],
    [-5, -2, -10],
    [-15, -7, -25],
])

game = nash.Game(payoff_matrix)
for attacker_strategy, defender_strategy in game.support_enumeration():
    print("Attacker Strategy:", attacker_strategy)
    print("Defender Strategy:", defender_strategy)





    ---

### **2. Intrusion Detection with Markov Chains**
We model **network states** as a Markov Chain where transitions represent **normal vs anomalous behavior**.

```python
import numpy as np
import matplotlib.pyplot as plt

# Transition Matrix (Normal, Suspicious, Attack)
P = np.array([
    [0.7, 0.2, 0.1],  # Normal state
    [0.3, 0.5, 0.2],  # Suspicious state
    [0.1, 0.3, 0.6]   # Attack state
])

# Initial state probabilities
initial_state = np.array([1, 0, 0])  # Start in normal state

# Simulate 20 steps
num_steps = 20
state_probabilities = [initial_state]

for _ in range(num_steps):
    new_state = state_probabilities[-1] @ P
    state_probabilities.append(new_state)

# Convert results for plotting
state_probabilities = np.array(state_probabilities)

# Plot state evolution over time
plt.figure(figsize=(8, 5))
plt.plot(state_probabilities[:, 0], label="Normal State")
plt.plot(state_probabilities[:, 1], label="Suspicious State")
plt.plot(state_probabilities[:, 2], label="Attack State")
plt.xlabel("Time Steps")
plt.ylabel("Probability")
plt.title("Intrusion Detection Markov Model")
plt.legend()
plt.grid()
plt.show()
```

#### **Explanation:**
- The **transition matrix** defines probabilities of moving between states.
- We compute **state probabilities** over time and plot them.

---

### **3. Intrusion Detection with Gaussian Mixture Model (GMM)**
GMM is used to classify **network traffic anomalies**.

```python
import numpy as np
import matplotlib.pyplot as plt
from sklearn.mixture import GaussianMixture
from sklearn.datasets import make_blobs

# Generate synthetic normal and attack network traffic data
X_normal, _ = make_blobs(n_samples=300, centers=[[5, 5]], cluster_std=1.0, random_state=42)
X_attack, _ = make_blobs(n_samples=100, centers=[[10, 10]], cluster_std=1.5, random_state=42)

# Combine normal and attack data
X = np.vstack((X_normal, X_attack))

# Fit a GMM model (2 clusters: Normal and Attack)
gmm = GaussianMixture(n_components=2, covariance_type='full', random_state=42)
gmm.fit(X)
labels = gmm.predict(X)

# Plot the results
plt.figure(figsize=(8, 5))
plt.scatter(X[:, 0], X[:, 1], c=labels, cmap='coolwarm', edgecolors='k')
plt.xlabel("Feature 1 (e.g., Packet Size)")
plt.ylabel("Feature 2 (e.g., Request Rate)")
plt.title("Intrusion Detection using GMM")
plt.colorbar(label="Cluster (0: Normal, 1: Attack)")
plt.show()
```

#### **Explanation:**
- We generate **synthetic network traffic** data.
- GMM classifies **normal vs attack** behavior.
- The **scatter plot** visualizes network behavior, separating normal vs attack traffic.

---

## **Conclusion**
- **Game Theory**: Models the attack-defense interaction and finds optimal strategies.
- **Markov Chains**: Models system states and predicts anomalies over time.
- **GMM**: Detects anomalies in network traffic.

These models **enhance cybersecurity** by predicting attack strategies, **detecting intrusions**, and **optimizing defensive responses**. 🚀


## Cyber Threat Landscape: Attack Vectors and Methods

```markmap 
- Cyber Attack Model
  - Reconnaissance
    - Passive Scanning
    - Active Scanning
    - Social Engineering
  - Initial Access
    - Phishing
    - Exploit Public-Facing Apps
    - Supply Chain Compromise
  - Execution
    - Remote Code Execution (RCE)
    - PowerShell Scripting
    - Macro-based Attacks
  - Privilege Escalation
    - Kernel Exploits
    - Credential Dumping
    - Bypassing UAC
  - Defense Evasion
    - Obfuscation
    - Rootkits
    - Code Injection
  - Lateral Movement
    - Pass-the-Hash
    - Remote Services Exploitation
    - SSH Hijacking
  - Exfiltration
    - Data Compression
    - Encrypted Channel
    - Cloud Data Theft
  - Impact
    - Ransomware
    - Data Manipulation
    - Service Disruption (DDoS)
  - Advanced Persistent Threats (APT)
    - Nation-State Actors
    - Zero-Day Exploits
    - Supply Chain Attacks
```

### **Explanation:**
- **Reconnaissance**: The attacker gathers intelligence before launching an attack.
- **Initial Access**: How the attacker infiltrates the system (e.g., phishing, exploiting vulnerabilities).
- **Execution**: Running malicious code after gaining access.
- **Privilege Escalation**: Gaining higher permissions to execute more dangerous actions.
- **Defense Evasion**: Hiding attack traces using stealth techniques.
- **Lateral Movement**: Expanding control over the network.
- **Exfiltration**: Stealing sensitive information.
- **Impact**: Consequences like **ransomware**, **DDoS**, or **data manipulation**.
- **APT**: Advanced threats by nation-state actors using **zero-day exploits**.

This **Markmap attack model** gives a clear **visual representation** of how cyber attacks progress in different stages. 🚀


## Cyber Attack Lifecycle: A Time-Based Perspective

```mermaid
gantt
title Cyber Attack Lifecycle
dateFormat  YYYY-MM-DD
section Reconnaissance
Passive Scanning  :done,   scan1, 2024-02-01, 2d
Active Scanning   :active, scan2, 2024-02-02, 3d
Social Engineering :        scan3, after scan2, 2d

section Initial Access
Phishing          :done, access1, after scan3, 1d
Exploit Vulnerabilities :done, access2, after scan3, 1d
Supply Chain Compromise :        access3, after access2, 2d

section Execution
Remote Code Execution (RCE) :active, exec1, after access3, 2d
PowerShell Scripting        :        exec2, after exec1, 2d

section Privilege Escalation
Kernel Exploits     :done, priv1, after exec2, 2d
Credential Dumping  :active, priv2, after priv1, 3d

section Lateral Movement
Pass-the-Hash Attack   :done, lateral1, after priv2, 1d
SSH Hijacking         :active, lateral2, after lateral1, 2d

section Exfiltration
Cloud Data Theft      :done, exfil1, after lateral2, 1d
Encrypted Channel Exfiltration :active, exfil2, after exfil1, 2d

section Impact
Ransomware Deployment :active, impact1, after exfil2, 3d
Data Manipulation     :        impact2, after impact1, 2d
Service Disruption (DDoS) :     impact3, after impact2, 2d
```

### **Explanation:**
- **Reconnaissance**: Attackers gather intelligence before striking.
- **Initial Access**: Attackers infiltrate the system (via phishing, exploits, etc.).
- **Execution**: Malicious code runs (e.g., RCE, scripts).
- **Privilege Escalation**: Attackers gain higher privileges for deeper system control.
- **Lateral Movement**: Attackers expand their reach across the network.
- **Exfiltration**: Data is stolen through encrypted channels.
- **Impact**: Attackers deploy ransomware, manipulate data, or disrupt services.

This **Mermaid Gantt chart** provides a **time-based visualization** of how attacks progress in stages, highlighting **dependencies** between different attack techniques. 🚀