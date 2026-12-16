# Quantum Security Outlook · 2026–2040

**Research snapshot · 16 December 2026** | For engineering, security and product teams

A hospital sending records that must stay private for twenty years and a software publisher signing a ten-year device update face different deadlines. A recorded connection can lose confidentiality years later. A device can accept a forged update while it still trusts an obsolete signing key. Start both migrations while the existing trust chain still works.

## Explore the project

| Start here | What you can do |
|---|---|
| [Planning dashboard](docs/index.html) | Open the downloaded HTML alongside its two scripts. Compare six mechanisms across seven sectors, explore ten visual panels and export a JSON scenario |
| [43 algorithm variants](docs/matrix.md) | Compare raw byte sizes, exposure and performance considerations by role |
| [Evidence register](docs/evidence.md) | Check Q-Day estimates, four hardware roadmaps, research notes, deployment milestones, sectors and digital assets |
| [Verification lab](lab/README.md) | Run local TLS, signature and KEM tests. Reproduce the [benchmark snapshot](docs/results.json) |
| [Five migration examples](examples/) | Try ML-KEM-768 in Python, Node.js, Java, Go or C# |
| [50 questions and glossary](docs/guide.md) | Look up terminology and common migration decisions |

### Run the dashboard

From the repository root, run `python -m http.server 8000 --bind 127.0.0.1 --directory docs` and open [localhost](http://127.0.0.1:8000/). No build, telemetry or remote calculation is required.

For hosted deployment select **Settings → Pages → Source → GitHub Actions** and run [Publish planning lab](https://github.com/tugkanboz/quantum-security-outlook/actions/workflows/pages.yml). The deployment summary gives the live URL. Changes under docs trigger subsequent deploys.

[Weekly paper review](https://github.com/tugkanboz/quantum-security-outlook/actions/workflows/research.yml) checks arXiv with a Crossref fallback each Monday at 07:23 UTC and on manual dispatch. Review the summary or download the artifact. Validate preprints before adding them to the evidence register. [Continuous checks](https://github.com/tugkanboz/quantum-security-outlook/actions/workflows/verify.yml) exercise the five examples and test fixtures on pushes and pull requests.

## Three possible futures

The dates below are stress tests. They carry no probability estimates. A cryptographically relevant quantum computer here means a machine that can solve a particular deployed public-key problem within a useful time and budget. Different key types and targets can cross that threshold years apart.

![Hypothetical attack windows through 2040](charts/scenarios.svg)

| Scenario | Assumed first useful capability | Likely pressure | Decision today |
|---|---|---|---|
| Accelerated | By 2030 | High-value archived traffic and exposed, long-lived verification keys face the earliest pressure. A rushed hardware rollout leaves gaps. | Protect sensitive links now. Require a tested trust-anchor replacement path before buying devices. |
| Gradual | 2031–2035 | Managed services migrate faster than partner integrations, private PKI and embedded fleets. | Align certificate, hardware and contract renewals with migration tests. Fund exceptions separately. |
| Delayed | 2036–2040 or later | Long-lived data remains exposed. Early deployments may need a second algorithm change. | Keep tested hybrid deployments, review standards annually and avoid locking products to a single scheme. |

**Highest confidence** — recorded data and slow upgrade cycles create exposure before a practical attack. **Lower confidence** — the order in which industries move. **Lowest confidence** — the calendar year of a practical break. NIST's [transition guidance](https://doi.org/10.6028/NIST.IR.8547) informs planning. The scenarios are independent estimates.

## Which systems move first?

| System | What could fail | First decision |
|---|---|---|
| Health, government and financial archives | Recorded key exchanges or copied RSA-wrapped data keys expose records later | Trace every copy and encryption layer, including exports and disaster recovery |
| HTTPS, VPN and SSH | Classical DH or ECDH can reveal a recorded session secret | Measure negotiated key exchange on each hop. Validate server identity separately |
| Banking, identity and JWT | Forged RSA or elliptic-curve signatures could pass verification | Inventory issuers, relying parties, accepted algorithms and key caches |
| Software distribution and industrial devices | A forged release could survive normal signature checks | Test a root change on the oldest supported device, including offline recovery |
| Public blockchains | An exposed elliptic-curve verification key may allow forged transfers under existing rules | Track protocol governance, wallet support and recovery for inactive owners |
| Encrypted storage | A vulnerable key wrapper can expose a strong AES data key | Trace the wrapping chain and test restoration after rotation |
| Consumer accounts | Weak passwords, phishing and compromised devices remain relevant | Keep unique passwords, MFA and rate limits. Track the algorithms behind authenticators |

## When should migration start?

Using the [sample inventory](inventory.csv), a three-year API migration followed by ten years of secrecy takes protection needs through 2039. Backups migrate a year faster but need two more years of secrecy.

![API protection extends through 2039 and backup protection through 2040](charts/exposure.svg)

Under the 2035 scenario, the API falls four years short and backups fall five years short. Even the 2040 scenario leaves backups with no buffer. See the [calculation and assumptions](migration.md).

![Margins in 2030, 2035 and 2040 for the API are minus nine, minus four and plus one year. Backup margins are minus ten, minus five and zero.](charts/margin.svg)

## How to use this repository

1. Read the [technical assessment](assessment.md) to separate confidentiality from authenticity.
2. Copy the [inventory](inventory.csv) and replace the illustrative entries with observed configurations.
3. Apply the [migration and verification plan](migration.md) to one customer journey, including its backups.

## What would change this outlook?

Review quarterly. Track independently reproduced fault-tolerant circuit depth, logical error rates, runtime and full resource estimates for named key sizes. Raw physical qubit counts alone cannot establish a deadline. Accelerate if a credible estimate fits inside a migration window. Reassess a selected algorithm after new cryptanalysis or standards changes. Move suppliers up the queue if they miss interoperability milestones.
