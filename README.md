# Not Secure Enough: Formalizing Five Orthogonal Deployment Barriers in Post-Quantum Cryptography

[![License: AGPL v3](https://img.shields.io/badge/License-AGPL%20v3-blue.svg)](https://www.gnu.org/licenses/agpl-3.0)
[![Status: Embargoed](https://img.shields.io/badge/Status-Under_Drafting-red.svg)](https://github.com/Jitterx69/JUNTH-Loc.env)
[![Conference: ACM CCS 2026](https://img.shields.io/badge/Target-ACM_CCS_2026-blueviolet.svg)](https://www.sigsac.org/ccs.html)
[![Artifact Evaluation: Prepared](https://img.shields.io/badge/Artifact_Evaluation-Ready-success.svg)](https://github.com/Jitterx69/JUNTH-Loc.env)

**Author:** Mohit Ranjan ([ORCID: 0009-0005-9879-7373](https://orcid.org/0009-0005-9879-7373))
**Target Publication:** Proceedings of the ACM Conference on Computer and Communications Security (CCS) 2026

---

## 1. Abstract and Embargo Notice

This repository contains the official Artifact Evaluation (AE) source code, formal verification scripts, and theoretical frameworks accompanying the forthcoming paper: *"Not Secure Enough: Formalizing Five Orthogonal Deployment Barriers in Post-Quantum Cryptography"*.

**NOTICE OF EMBARGO:** The theoretical conclusions, explicit numerical vulnerabilities, and full unmasked hardware telemetry derived from this framework are currently strictly embargoed pending peer review at ACM CCS 2026. The implementation details provided in this repository are strictly structural. The exact parameterizations, threshold boundary definitions, and specific algorithmic exploits are generalized to prevent premature disclosure of identified post-quantum cryptographic vulnerabilities in heterogeneous embedded environments.

---

## 2. Introduction and Motivation

The transition to Post-Quantum Cryptography (PQC), primarily driven by the NIST standardization of algorithms such as ML-KEM (Kyber) and ML-DSA (Dilithium), assumes homogenous deployment capabilities across arbitrary hardware. However, our research mathematically demonstrates that practical, secure deployment is hindered by five mutually orthogonal barriers. Attempting to optimize an implementation for one specific barrier predictably induces critical failures in the complementary axes.

This repository implements the **JUNTH** (Joint Unified Normative Threshold for Heterogeneous Deployment) framework. It provides a formal, automated pipeline to evaluate PQC algorithms against these five axes, proving that isolated optimization leads to catastrophic deployment failures in constrained environments (e.g., IoT edge devices, embedded controllers, and strictly-timed network processors).

---

## 3. The JUNTH Formalism

The JUNTH framework is mathematically modeled as an optimization problem across a 5-dimensional bounded space. Each axis represents a specific deployment barrier that must be strictly bounded beneath a normative threshold vector $\tau$.

### 3.1 The Five Orthogonal Axes

The state vector of a post-quantum cryptographic implementation is defined as $\mathbf{P} \in \mathbb{R}^5$:

$$ \mathbf{P}(\mathbf{c}) = \langle \mathcal{M}(\mathbf{c}), \mathcal{L}(\mathbf{c}), \mathcal{E}(\mathbf{c}), \mathcal{P}(\mathbf{c}), \mathcal{A}(\mathbf{c}) \rangle $$

Where $\mathbf{c}$ represents the configuration parameter space of the implementation, and:

1.  **Memory Constraints ($\mathcal{M}$)**: The maximal dynamic and static memory allocation footprint, including stack utilization during NTT/INTT (Number Theoretic Transform) polynomial multiplications.
2.  **Latency Bounds ($\mathcal{L}$)**: The strict execution time measured in CPU cycles and wall-clock time, critically bounding responsiveness in real-time operating systems (RTOS).
3.  **Energy Consumption ($\mathcal{E}$)**: The total joules expended per cryptographic operation, heavily restricted in battery-powered or energy-harvesting IoT environments.
4.  **Physical Security ($\mathcal{P}$)**: The vulnerability to physical side-channel analysis (SCA). This is formally quantified via the Test Vector Leakage Assessment (TVLA) $t$-statistic.
5.  **Agility and Migration ($\mathcal{A}$)**: The systemic overhead required to deprecate, swap, and re-verify cryptographic primitives within active protocols (e.g., TLS 1.3 or IPsec) without inducing network partition states.

### 3.2 Bounded Constraints

A valid deployment configuration $\mathbf{c}$ must satisfy the strict inequalities defined by the heterogeneous environment's normative threshold vector $\tau$:

$$ \forall i \in \{\mathcal{M}, \mathcal{L}, \mathcal{E}, \mathcal{P}, \mathcal{A}\} : \mathbf{P}_i(\mathbf{c}) \le \tau_i $$

If any single bound is breached, the configuration is defined as *catastrophically deployed*.

### 3.3 The Deployment Readiness Index (DRI)

To formalize compliance, we introduce the Deployment Readiness Index (DRI). The DRI aggregates the normalized margins of safety across the orthogonal axes.

$$ \mathrm{DRI}(\mathbf{c}) = \min_{i \in \{\mathcal{M}, \mathcal{L}, \mathcal{E}, \mathcal{P}, \mathcal{A}\}} \left( \frac{\tau_i - \mathbf{P}_i(\mathbf{c})}{\tau_i} \right) + 1.0 $$

A system is deemed securely deployable if and only if $\mathrm{DRI}(\mathbf{c}) \ge 1.0$.

### 3.4 The Orthogonality Dilemma

The primary thesis evaluated by this codebase is the mutual orthogonality of these constraints. Let $\Delta \mathbf{c}$ represent an optimization operation applied to the configuration space. We formally verify that:

$$ \frac{\partial \mathcal{P}(\mathbf{c})}{\partial \mathcal{M}(\mathbf{c})} < 0 \quad \text{and} \quad \frac{\partial \mathcal{E}(\mathbf{c})}{\partial \mathcal{P}(\mathbf{c})} > 0 $$

Specifically, implementing boolean or arithmetic masking to satisfy Physical Security ($\mathcal{P} < \tau_{\mathcal{P}}$) fundamentally requires a non-linear increase in Memory ($\mathcal{M}$) and Latency ($\mathcal{L}$), frequently violating $\tau_{\mathcal{M}}$ and $\tau_{\mathcal{L}}$ on platforms such as the STM32F4 or ATmega328P.

---

## 4. Repository Architecture

The codebase is strictly modularized to conform to the ACM AE packaging requirements. Each axis is isolated to prevent cross-contamination of state parameters during isolated benchmarking, before being unified by the cross-axis orchestrator.

### 4.1 Sub-System Directory Structure

```text
JUNTH-Loc.env/
├── benchmarks/
│   ├── raw/                 # Ignored: Unaggregated massive side-channel traces
│   └── results/             # Aggregated telemetry and cross-axis DRI matrices
├── junth/
│   ├── axes/
│   │   ├── memory/          # Axis 1: Stack analyzers, heap profilers (Rust/C)
│   │   ├── latency/         # Axis 2: Cycle-accurate profilers and RTOS noise allocators
│   │   ├── energy/          # Axis 3: Power modeling and DVFS simulators
│   │   ├── physical/        # Axis 4: TVLA statistical engines and masking verification (SymbiYosys)
│   │   └── agility/         # Axis 5: Protocol state-machine transition models (Go)
│   ├── orchestrator/        # The global parameter solver and simulation executor
│   ├── verify/              # Formal proof outputs and compliance gates
│   └── validation/          # AE Packaging schemas and cryptographic hashes
├── scripts/
│   ├── build.sh             # Deterministic build sequence
│   ├── package_ae.sh        # Generates the compliant ACM tarball
│   └── final_integration.sh # Comprehensive test harness
├── artifacts/               # Rendered data, matrices, and LaTeX-ready figures
└── docs/                    # Internal schematics and configuration guides
```

---

## 5. Formal Verification Subsystem

Empirical testing is insufficient to guarantee physical security ($\mathcal{P}$) bounds against side-channel attacks. Therefore, JUNTH integrates rigorous formal verification methodologies for specific masked PQC operations.

### 5.1 Masking Equivalence Proofs

Within the `junth/axes/physical/scripts/` directory, we utilize Bounded Model Checking (BMC) via `SymbiYosys` (`sby`) to prove the non-interference and probing security of our arithmetic-to-boolean masking conversions.

The properties verified include:
- **Value Preservation**: $DeMask(Mask(X)) \equiv X$ under all randomized states.
- **Independence**: The probability distribution of intermediate wires is independent of the secret polynomial coefficients.

If the BMC solver fails to construct a counter-example within a depth of $k=20$ clock cycles, the implementation is certified secure up to the specified probing order $d$.

---

## 6. Experimental Methodology

To generate the empirical Pareto frontiers and demonstrate the failure of monolithic optimization, JUNTH runs an extensive suite of benchmarks across simulated heterogeneous hardware profiles.

### 6.1 Hardware Target Matrix

The framework natively targets and profiles against four distinct architectural archetypes:
1.  **Cortex-A72 (RPi 4)**: High-performance, high-energy environment.
2.  **Cortex-M4 (STM32F4)**: Constrained embedded environment with DSP capabilities.
3.  **AVR 8-bit (ATmega328P)**: Ultra-constrained legacy environment.
4.  **Artix-7 FPGA**: Hardware-accelerated fabric environment.

### 6.2 Data Acquisition

For each profile, the orchestrator compiles the target PQC algorithm with varying compilation flags, masking orders, and memory alignment constraints.

- Memory and Latency are captured via hardware performance counters and DWT (Data Watchpoint and Trace) units.
- Energy is modeled via instantaneous power estimation algorithms factoring dynamic voltage and frequency scaling (DVFS) states.
- Physical Security is evaluated by running millions of fixed-vs-random encap/decap operations to calculate the maximal Welch's $t$-test statistic across all temporal traces.

---

## 7. Visualization and Pareto Optimization

A core contribution of the repository is the robust generation of high-resolution, ACM CCS-compliant vector figures depicting the mathematical limits of co-optimization.

### 7.1 Cross-Axis Empirical Pareto Fronts

The scripts located in `junth/` (e.g., `pareto.py`, `pareto_energy_phys.py`, `visualize_pareto_math.py`) parse the unified benchmark data to construct mathematically rigorous Pareto boundaries. 

The optimization algorithm utilizes a non-dominated sorting approach to isolate configurations $\mathbf{c}^*$ where:

$$ \nexists \mathbf{c} : \forall i, \mathbf{P}_i(\mathbf{c}) \le \mathbf{P}_i(\mathbf{c}^*) \land \exists j, \mathbf{P}_j(\mathbf{c}) < \mathbf{P}_j(\mathbf{c}^*) $$

The visualizations utilize standard scientific geometry, rendering theoretical tradeoff boundaries strictly within a 3.45-inch ACM column format, utilizing `Computer Modern` typography for immediate LaTeX integration.

---

## 8. Installation and Deployment

This repository is constructed to guarantee deterministic reproducibility across arbitrary host machines.

### 8.1 Prerequisites

- **Nix Package Manager**: Required for deterministic toolchain provisioning.
- **Python 3.14+**: For orchestrator logic, visualization, and statistical modeling.
- **Rust Toolchain (1.80+)**: For the ML-KEM baseline implementations.
- **Go 1.23+**: For protocol agility simulations.
- **Yosys & SymbiYosys**: For hardware masking formal proofs.

### 8.2 Environment Initialization

To initialize the completely isolated and hermetic development environment, execute the Nix development flake:

```bash
# Clone the repository
git clone https://github.com/Jitterx69/JUNTH-Loc.env.git
cd JUNTH-Loc.env

# Enter the reproducible Nix environment
nix develop
```

This will automatically fetch, compile, and configure the precise versions of the compilers, verifiers, and Python libraries utilized during the original paper drafting.

---

## 9. Usage Instructions

The repository exposes several unified entry points to replicate the findings detailed in the paper.

### 9.1 Isolated Axis Benchmarking

To profile a specific configuration against a single deployment barrier without invoking the full cross-axis penalty matrices:

```bash
# Evaluate strictly for memory footprint (Axis 1)
python3 -m junth.benchmarks.runners.sim_memory --config baseline_kyber512

# Evaluate strictly for protocol agility states (Axis 5)
python3 -m junth.benchmarks.runners.sim_agility --target TLS_1_3
```

### 9.2 Comprehensive Cross-Axis Orchestration

To run the complete JUNTH evaluation sequence, which automatically synthesizes the 5-dimensional vectors and calculates the Deployment Readiness Index (DRI) for the target parameter set:

```bash
# Run the global orchestrator with 30 statistical runs
python3 junth/orchestrator/harness.py --runs 30 --output artifacts/cross_axis/unified_benchmarks.csv
```

### 9.3 Visualization Generation

To convert the resulting raw CSV telemetry into the exact vector PDFs utilized in the manuscript:

```bash
# Generate the Memory vs Latency theoretical boundary
python3 junth/visualize_pareto_math.py

# Generate the Energy vs Physical Security boundary
python3 junth/pareto_energy_phys.py
```

The resulting high-DPI vector figures will be securely exported to the `artifacts/` directory.

---

## 10. ACM CCS Artifact Evaluation Compliance

This repository has been engineered to comply with the stringent artifact submission standards of the ACM Conference on Computer and Communications Security.

### 10.1 AE Packaging

A deterministic archiving pipeline is included to package the minimal requisite data for artifact reviewers, stripping massive binary traces and sensitive configurations (as dictated by the `.gitignore` policy).

```bash
# Generate the deterministic AE bundle
bash scripts/package_ae.sh
```

This script produces `artifacts/validation/junth_v1.0_ae_package.tar.gz`. The tarball is generated with locked timestamps and deterministic file sorting, guaranteeing identical cryptographic hashes across independent evaluator environments.

### 10.2 Final Compliance Gate

Before committing or pushing data, maintainers must run the integration sequence which serves as a cryptographic lock for the DRI=1.0 gating condition:

```bash
bash scripts/final_integration.sh
```

This process mathematically asserts that the formal proof bundles, statistical tests, and boundary assertions match the reference hashes listed in the manuscript.

---

## 11. Citations & References

If you build upon this framework or utilize the architectural concepts presented in the JUNTH methodology, please cite the corresponding ACM CCS 2026 proceedings once the embargo is lifted.

```bibtex
@inproceedings{ranjan2026notsecure,
  author    = {Mohit Ranjan},
  title     = {Not Secure Enough: Formalizing Five Orthogonal Deployment Barriers in Post-Quantum Cryptography},
  booktitle = {Proceedings of the 2026 ACM SIGSAC Conference on Computer and Communications Security (CCS)},
  year      = {2026},
  publisher = {ACM},
  note      = {Artifact available at: https://github.com/Jitterx69/JUNTH-Loc.env}
}
```

---

## 12. Extensibility and Future Work

While the initial release of JUNTH natively evaluates ML-KEM and ML-DSA, the framework is architecturally designed to be primitive-agnostic. The overarching interfaces for the five orthogonal axes permit the integration of arbitrary cryptographic operations.

Future architectural roadmaps include:
1. Extending Axis 4 ($\mathcal{P}$) physical modeling to encompass electro-magnetic (EM) leakage profiles utilizing multivariate correlation analysis.
2. Expanding the Axis 5 ($\mathcal{A}$) state machine to natively verify IKEv2 and custom wire-protocol migrations.
3. Accelerating the Pareto frontier convergence times using localized gradient-descent surrogates for constrained optimization boundaries.

---

## 13. License Information

This software is released under the **GNU Affero General Public License v3.0 (AGPL v3)**. 

Permissions of this strongest copyleft license are conditioned on making available complete source code of licensed works and modifications, which include larger works using a licensed work, under the same license. Copyright and license notices must be preserved. Contributors provide an express grant of patent rights. When a modified version is used to provide a service over a network, the complete source code of the modified version must be made available.

For explicit licensing terms, please see the accompanying `LICENSE` document in the root of the repository or visit [https://www.gnu.org/licenses/agpl-3.0.html](https://www.gnu.org/licenses/agpl-3.0.html).

---

## 14. Contact and Authorship

**Primary Investigator:**
Mohit Ranjan
- ORCID: [0009-0005-9879-7373](https://orcid.org/0009-0005-9879-7373)
- GitHub: [@Jitterx69](https://github.com/Jitterx69)

All internal technical inquiries regarding the statistical models, hardware masking implementations, or theoretical bounds should be deferred until the formal peer-review period concludes. Public issue tracking will be enabled synchronous with the final ACM publication release schedule.
