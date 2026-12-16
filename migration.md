# Migration and verification plan

[Outlook](README.md) · [Inventory template](inventory.csv)

## Calculate the decision window

For confidentiality, compare remaining secrecy lifetime L plus migration time M with years H until an assumed practical attack. If L + M reaches H, start now. This heuristic assumes traffic remains collectible until migration finishes. It cannot recover copies already captured.

A project starting in late 2026 needs three years to migrate and produces records with ten years of confidentiality. Its last vulnerable records could still matter in 2039. Under a 2035 stress test, the margin is roughly negative four years. Protect the highest-value data flows first.

For signatures, compare the last date a verifier will accept an old key with each scenario. A sensor deployed in 2027 for twelve years could trust its original root into 2039. If that root cannot rotate, procurement is the last cheap intervention.

## Delivery sequence

| Window from kickoff | Owner | Evidence required to exit |
|---|---|---|
| Days 1–30 | Security and service owners | Map sensitive flows, keys, certificates, libraries, hardware modules, backups and suppliers. Assign every unknown a review date |
| Days 31–60 | Platform and QA | Pilot hybrid handshakes in staging. Record actual groups, signature schemes, latency, bytes and failures by client cohort |
| Days 61–90 | Operations and data owners | Canary a high-priority flow, restore an encrypted backup and rehearse rollback with documented exposure |
| Months 4–12 | Identity and release engineering | Exercise issuer and verifier upgrades, trust rotation and revocation. Obtain dated supplier commitments |
| Each quarter | Risk owner | Re-score unknowns, expire exceptions and repeat recovery tests on the oldest supported client |

## Acceptance tests

| Test | Pass condition |
|---|---|
| Modern client through every proxy | Every required hop negotiates the approved hybrid group. Observe the result on each terminating endpoint |
| Legacy client | A strict route fails closed. A compatibility route records an approved exception with an expiry date |
| Invalid certificate with valid hybrid exchange | Client rejects the connection |
| Signed token or artifact | Valid fixture succeeds. Tampered content, wrong issuer where applicable, unapproved algorithm and retired key fail |
| Larger handshakes | Test constrained networks and middleboxes. Compare p95 latency, timeout rate and bytes with the existing service budget |
| Key rotation | Fresh and restored records decrypt under policy. Unauthorized identities cannot unwrap keys |
| Offline device | Device accepts the authorized root transition and rejects new releases signed solely by the retired root |
| Rollback | Recovery stays within the approved algorithm policy and raises an alert on any exception |

Track protected sensitive sessions divided by all sensitive sessions, including unknowns in the denominator. Separately track verified trust rotation by device model, unresolved key wrappers and overdue exceptions. Report traffic volume and affected customer count together so large clients cannot hide an unsupported minority.

Keep secrets, customer identifiers and private infrastructure details out of the inventory. Record references to internal evidence instead.
