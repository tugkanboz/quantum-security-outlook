# Field guide · 50 questions

[Outlook](../README.md) · [Evidence and papers](evidence.md) · [Algorithms](matrix.md)

## Threats

1. **What is Q-Day?** A shorthand for the first practical quantum break of a specified target within a useful budget.
2. **Will every key fail at once?** Each family and key size has its own resource threshold.
3. **Why does RSA face risk?** Efficient factoring would expose its underlying secret structure.
4. **What about ECC?** The discrete logarithm problem also admits a quantum algorithm.
5. **Does doubling RSA size solve this?** It increases resources while leaving the mathematical exposure.
6. **Does Grover halve every security guarantee?** It gives a quadratic ideal search speedup under specific oracle assumptions.
7. **Does that bypass MFA?** A remote login service does not offer coherent oracle access.
8. **Is SHA-256 encryption?** It produces a digest and has no decryption key.
9. **Why keep AES-256?** Generic quantum key search still requires enormous ideal work.
10. **Can old records become readable?** Yes, if captured material later reveals the needed decryption keys.

## Transport

11. **Is TLS 1.3 enough?** Check the negotiated group and authentication algorithm separately.
12. **Does ephemeral exchange help?** It limits damage from later signing-key theft. Recorded ephemeral shares can still face future cryptanalysis.
13. **What does hybrid mean?** A protocol combines traditional and post-quantum contributions.
14. **Can I concatenate secrets myself?** Use the defined protocol combiner and transcript binding.
15. **Does a KEM authenticate a server?** Authentication needs a trusted credential or equivalent mechanism.
16. **Does edge protection cover the origin?** Inspect every independent handshake.
17. **Can larger messages fail?** Gateways may impose handshake, transport or parser limits.
18. **What about old clients?** Track approved compatibility routes separately and give exceptions end dates.
19. **Which signal proves adoption?** Observe actual negotiated groups across representative production connections.
20. **When is a fallback unsafe?** When a protected route silently accepts a mechanism outside policy.

## Keys and signatures

21. **Is a public key secret?** Public keys are designed for distribution.
22. **What does a signature protect?** Authenticity and integrity under a trusted verification key.
23. **Can signed software remain vulnerable?** A device accepting an obsolete root could accept a forged update.
24. **Does key rotation replace migration?** Rotation must change the vulnerable mechanism and retire the old verification path.
25. **What happens to historical signatures?** Preserve trusted timestamps, validation evidence and archival renewal records.
26. **Which scheme handles signatures?** ML-DSA is a standardized option where supported.
27. **Why consider SLH-DSA?** It offers a different mathematical foundation with larger signatures.
28. **Can JWT switch immediately?** Issuers and all verifiers need compatible identifiers, encodings and policy.
29. **Do password hashes need ML-KEM?** Use a salted password KDF. A KEM serves a different purpose.
30. **What is the backup risk?** Old snapshots can retain key wrappers that outlive the primary store.

## Decisions

31. **Where should a team begin?** Inventory long-lived data and devices that cannot easily update.
32. **How is margin calculated?** Subtract migration, delay and confidentiality years from years until the scenario.
33. **Why ignore secrecy for signatures?** Verification exposure depends on the final acceptance date.
34. **Does negative margin prove compromise?** It identifies a planning shortfall under stated assumptions.
35. **Can migration erase captured copies?** No. Reassess residual exposure and minimize future collection.
36. **Why does the sector selector change advice only?** Sector labels provide no measured probability of compromise.
37. **What if deployment slips?** Increase delay and compare which data outlives the threshold.
38. **How often should estimates change?** Review quarterly and after significant standards or research changes.
39. **What should suppliers provide?** Supported algorithms, versions, test evidence and upgrade commitments.
40. **When can an exception close?** Verify compliant operation and remove the old path.

## Measurement

41. **What does a physical qubit count tell us?** Hardware scale within a design. It omits error rates and usable depth.
42. **Why track logical qubits?** They describe encoded computational resources under a specified error model.
43. **Can a roadmap predict a break?** A vendor goal alone cannot establish that the necessary computation will run.
44. **What does a benchmark pair measure?** Both sides of an exchange or signing plus verification.
45. **Does process RSS equal algorithm memory?** It includes the runtime and loaded libraries.
46. **Why use a local baseline?** Processor, provider and scheduling affect timing.
47. **How do I test certificate validation?** Require rejection of an otherwise trusted fixture with the wrong hostname.
48. **How do I test rotation?** Verify new material and reject fresh releases signed solely by the retired key.
49. **Can CI certify an entire deployment?** Local tests establish fixture behavior. Production policy requires separate observations.
50. **What belongs in a public report?** Aggregated results, versions, methods and limitations. Keep identifiers and secrets private.

## Glossary

| Term | Meaning |
|---|---|
| AEAD | Authenticated encryption with associated data |
| CRQC | Cryptographically relevant quantum computer |
| ECDH | Elliptic-curve Diffie–Hellman key agreement |
| HNDL | Harvest now, decrypt later |
| HSM | Hardware security module |
| KDF | Key derivation function |
| KEM | Key encapsulation mechanism |
| ML | Module lattice in ML-KEM and ML-DSA |
| PKI | Public key infrastructure |
| PQC | Post-quantum cryptography |
| RSS | Resident set size |
| SLH | Stateless hash-based in SLH-DSA |
| Trust anchor | A preconfigured root of trust for verification |
| Verifier | A component that checks signatures and policy |
