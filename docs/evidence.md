# Evidence register · 16 December 2026

[Home](../README.md) · [Algorithm matrix](matrix.md) · [Test lab](../lab/README.md)

## What does Q-Day mean?

Define the key size, deadline and cost before comparing forecasts. Recovering a long-lived signing key over weeks and recovering a temporary key in seconds have different operational implications.

| Source | Published assessment | How to use it |
|---|---|---|
| [Global Risk Institute, 2025 edition](https://globalriskinstitute.org/publication/quantum-threat-timeline-report-2025b/), released March 2026 | 26 respondents. Summary ranges of 28–49% within ten years and 51–70% within fifteen years | Expert judgment relative to the survey period. Keep the interval intact |
| [US GAO, 2026](https://files.gao.gov/reports/GAO-27-108740/index.html) | Most industry experts consulted put the chance above 50% by 2040 | A majority statement gives no precise pooled estimate |
| [NIST IR 8547](https://doi.org/10.6028/NIST.IR.8547) | Transition guidance for cryptographic standards | Track policy milestones separately from hardware forecasts |

The groups may overlap and the horizons differ. Averaging these figures would create false precision. The calculator uses no survey weights. Run 2030, 2035 and 2040 separately, then compare which actions survive all three cases.

## Hardware roadmap

| Program | Published milestone or goal | Evidence to request next |
|---|---|---|
| [IBM history](https://www.ibm.com/quantum/assets/IBM_Quantum_Developmen_%26_Innovation_Roadmap_Explainer_2024-Update.pdf) and [Starling](https://www.ibm.com/quantum/blog/path-to-ibm-quantum-starling) | Eagle 127, Osprey 433 and Condor 1,121 physical qubits in 2021–23. Starling target for 2029 is 200 logical qubits and 100 million operations | Sustained logical operations with a stated error budget |
| [Google Willow](https://blog.google/innovation-and-ai/technology/research/google-willow-quantum-chip/) | 2024 report of below-threshold error correction on a 105-qubit chip | Scaling across interacting logical qubits |
| [Microsoft](https://www.microsoft.com/en-us/research/publication/roadmap-to-fault-tolerant-quantum-computation-using-topological-qubit-arrays/) | Proposed progression from topological devices to fault-tolerant arrays | Independent validation of encoded operations |
| [IonQ roadmap](https://ionq.com/roadmap) | Vendor goals of 800 logical qubits in 2027 and 1,600 in 2028 | Demonstrated depth, throughput and error rates |

Hardware counts do not form a consistent 2010–2040 power series. The dashboard plots historical observations only. Its overhead chart multiplies a fixed 100 logical qubits by illustrative ratios. A physical budget also depends on routing, ancillas, code distance, factories and runtime.

## Research notes

- [Gidney and Ekerå, 2019 preprint](https://arxiv.org/abs/1905.09749) model RSA-2048 with roughly 20 million noisy qubits and an eight-hour runtime. This is a resource estimate under a particular architecture.
- [Gidney, 2025](https://arxiv.org/abs/2505.15917) models the same modulus size with fewer than one million noisy qubits and a longer runtime. Changing time and space assumptions explains why a single qubit target is a poor alarm.
- [Häner et al., 2026 preprint](https://arxiv.org/abs/2609.05625) model secp256k1 with roughly 1,450 logical qubits and a specific 20,000-qubit trapped-ion design. The modeled 26 days depend on that design. This work does not demonstrate a recovered production key.
- [Grover resource analysis](https://csrc.nist.gov/csrc/media/events/2024/fifth-pqc-standardization-conference/documents/papers/on-practical-cost-of-grover.pdf) distinguishes reversible work from ideal oracle counts. The search chart plots log₂ queries and drops constant factors.

## Adoption tracker

| Milestone | Scope | What remains to verify |
|---|---|---|
| [Cloudflare, October 2022](https://blog.cloudflare.com/radar-2023-year-in-review) | Enabled post-quantum key agreement at the edge for capable clients | Separate connections from edge to origin |
| [Apple, February 2024](https://security.apple.com/blog/imessage-pq3/) | Announced PQ3 for iMessage with ongoing rekeying | Device eligibility, mixed versions and backup paths |
| [Google, September 2024](https://security.googleblog.com/2024/09/a-new-path-for-kyber-on-web.html) | Chrome 131 transition from experimental Kyber to standardized ML-KEM | Actual negotiated group and enterprise policy |
| [IETF RFC 10024](https://datatracker.ietf.org/doc/html/rfc10024) | Hybrid group definitions for TLS 1.3 | Provider support and interoperability in each client cohort |

Review dates quarterly. Record version, protocol role, deployment scope and primary announcement before adding a milestone. The weekly research job gathers paper candidates only. It never changes these claims automatically.

## Industry decisions

| Sector | Long-lived dependency | First test | Evidence of readiness |
|---|---|---|---|
| Banking | Payment signatures and HSM custody | Rotate a test issuer across partners | All verifiers reject the retired key |
| Healthcare | Imaging and research exports | Restore an old export under rotated wrapping keys | Every copy has a named key owner |
| Government and defense | Long-retention records and isolated networks | Rehearse an offline trust update | Recovery works without online enrollment |
| Telecom | Roaming and legacy equipment | Exercise larger handshakes through gateways | Success and latency by device cohort |
| Industrial | Firmware trust roots | Rehearse a signed update after long disconnection | Old roots cannot authorize fresh images |
| Software | Release signatures and package caches | Verify a staged release with a replacement root | Historical evidence remains auditable |
| Digital assets | Wallet authority and custody | Rehearse recovery with synthetic accounts | Owners can transition under documented rules |

## Blockchain exposure

| Network | Relevant signature boundary | Migration question |
|---|---|---|
| [Bitcoin](https://bips.dev/340/) | Legacy ECDSA and Taproot Schnorr use secp256k1. Public-key visibility depends on the output type and prior spends | How will wallets recognize new spending conditions and handle dormant outputs? |
| [Ethereum](https://ethereum.org/developers/docs/accounts/) | Conventional externally owned accounts use secp256k1. Contract accounts can have distinct validation rules | Can signers and recovery guardians rotate without keeping a vulnerable override? |
| [Solana](https://solana.com/developers/docs/core/wallets) | Ed25519 wallet authority differs from program-derived authority | Can clients carry larger signatures within transaction and fee constraints? |

A forged authorization and a history rewrite require different capabilities. Review bridge signers, validators, custodians and upgrade governance independently. Multiple classical signatures still share the same underlying mathematical risk.

## Dashboard assumptions

The categorical charts classify exposure and list sector checks. No observed readiness scores are available here. The cost panel uses 100 × 1.10^delay for illustration. The gap panel uses max(0, horizon − scenario year). A zero gap includes exact equality. The UI gives no break date for AES or hybrid key agreement. Its conditional gap assumes a separate exposed dependency.
