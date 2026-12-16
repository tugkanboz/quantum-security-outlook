# What a quantum computer could change

[Outlook](README.md) · [Migration plan](migration.md)

## Two attacks with different consequences

**Shor's algorithm** makes factoring and discrete logarithms tractable in principle on a sufficiently capable fault-tolerant machine. Factoring an RSA modulus can expose the private exponent. Solving the elliptic-curve discrete logarithm can recover a private scalar from a public point. Increasing RSA key size changes resource requirements while preserving the underlying vulnerability.

**Grover's algorithm** reduces ideal unstructured search over N candidates to roughly the square root of N quantum queries. For a random AES-256 key that suggests an order of 2^128 queries. Each query needs a coherent implementation and error correction. Query counts do not translate directly to elapsed time, energy or practical security bits. For SHA-256 the analogous estimate concerns a specified preimage. Collision search is a separate problem. An online login endpoint cannot be queried as a coherent quantum circuit.

## A recorded HTTPS request

Consider a client using TLS 1.3 with classical ephemeral ECDH, an RSA certificate and AES-GCM. Later theft of the RSA signing key alone does not decrypt those sessions. A future attacker able to solve discrete logarithms for recorded ephemeral key shares could reconstruct the shared secret in a conventional full handshake. This distinction explains why a certificate replacement alone leaves a confidentiality gap.

Hybrid X25519MLKEM768 combines two contributions to the handshake secret. Its confidentiality goal survives a break of one component under the protocol's assumptions. The certificate signature remains a separate authentication decision. Check both the public edge and the connection from that edge to the application. An upstream proxy may terminate the first connection.

## Selecting controls

| Function | Candidate | Engineering constraint |
|---|---|---|
| Establish a shared secret | ML-KEM, including standardized hybrid TLS groups | Use the protocol's key schedule. A KEM alone does not authenticate a peer |
| Sign messages or releases | ML-DSA | Verify support across issuers, hardware modules and every verifier before rollout |
| Diversify signing assumptions | SLH-DSA | Hash-based design with large signatures. Measure storage and transfer costs |
| Bulk authenticated encryption | AES-256-GCM | Enforce nonce uniqueness per key and protect all wrapping keys |
| Store passwords | Salted Argon2id where supported | Benchmark memory and latency under load. Password entropy remains critical |

ML-KEM and ML-DSA rely on structured lattice problems. SLH-DSA relies on hash-based constructions. Security assessments can change. A protocol needs agreed encodings, identifiers and validation rules before a new primitive can be deployed safely.

Quantum key distribution requires dedicated infrastructure and authenticated endpoints. A one-time pad requires independent, uniformly random secret material as long as the message, used once, plus separate authentication. Both have narrow use cases. Neither supplies a general replacement for software signatures.

## Sources and scope

- [NIST FIPS 203](https://doi.org/10.6028/NIST.FIPS.203), [204](https://doi.org/10.6028/NIST.FIPS.204) and [205](https://doi.org/10.6028/NIST.FIPS.205) define the three post-quantum primitives.
- [IETF RFC 10024](https://datatracker.ietf.org/doc/html/rfc10024) specifies hybrid TLS 1.3 key agreement. [RFC 8446](https://datatracker.ietf.org/doc/html/rfc8446) describes the TLS 1.3 handshake.
- [Practical cost of Grover search for AES](https://csrc.nist.gov/csrc/media/events/2024/fifth-pqc-standardization-conference/documents/papers/on-practical-cost-of-grover.pdf) discusses the gap between query complexity and implementation cost.
- [RFC 9106](https://datatracker.ietf.org/doc/html/rfc9106) covers Argon2.

Sector effects are engineering judgments. Validate each deployment against its actual protocol, legal obligations and supplier support.
