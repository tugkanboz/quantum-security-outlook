# Algorithm comparison matrix

[Home](../README.md) · [Measured latency and CPU](../lab/README.md)

Sizes in bytes. Input is the public key for public-key schemes, secret key for symmetric schemes and example message-independent parameter where indicated. Output is a ciphertext, signature, public share, tag or digest as labeled. Raw encodings omit certificates, framing and metadata. RSA lists modulus size only. Throughput depends on provider and CPU, so the last column reports cost drivers or measured paired times from this repository.

| Algorithm | Role | Input | Output | Quantum assessment | Cost consideration |
|---|---|---:|---:|---|---|
| RSA-OAEP-2048 | Transport |256|256|Shor|Private exponentiation|
| RSA-OAEP-3072 | Transport |384|384|Shor|Larger modulus|
| RSA-OAEP-4096 | Transport |512|512|Shor|Larger modulus|
| RSA-PSS-2048 | Sign |256|256|Shor|Private signing|
| RSA-PSS-3072 | Sign |384|384|Shor|Private signing|
| RSA-PSS-4096 | Sign |512|512|Shor|Private signing|
| FFDHE2048 | Exchange |256|256|Shor|Modular exponentiation|
| FFDHE3072 | Exchange |384|384|Shor|Modular exponentiation|
| X25519 | Exchange |32|32|Shor|105.77 µs pair|
| X448 | Exchange |56|56|Shor|Scalar multiplication|
| ECDH P-256 | Exchange |65|65|Shor|Uncompressed point|
| ECDH P-384 | Exchange |97|97|Shor|Uncompressed point|
| ECDH P-521 | Exchange |133|133|Shor|Uncompressed point|
| ECDSA P-256 | Sign |65|64|Shor|Raw r and s|
| ECDSA P-384 | Sign |97|96|Shor|Raw r and s|
| ECDSA P-521 | Sign |133|132|Shor|Raw r and s|
| Ed25519 | Sign |32|64|Shor|197.11 µs pair|
| Ed448 | Sign |57|114|Shor|Curve operations|
| BIP340 Schnorr | Sign |32|64|Shor|X-only encoding|
| ML-KEM-512 | KEM |800|768|PQC|Smallest ML-KEM payload|
| ML-KEM-768 | KEM |1184|1088|PQC|76.68 µs pair|
| ML-KEM-1024 | KEM |1568|1568|PQC|Largest ML-KEM payload|
| X25519MLKEM768 | Hybrid client/server shares |1216|1120|Hybrid|Two primitives|
| SecP256r1MLKEM768 | Hybrid client/server shares |1249|1153|Hybrid|Two primitives|
| SecP384r1MLKEM1024 | Hybrid client/server shares |1665|1665|Hybrid|Two primitives|
| ML-DSA-44 | Sign |1312|2420|PQC|Certificate growth|
| ML-DSA-65 | Sign |1952|3309|PQC|1716.39 µs pair|
| ML-DSA-87 | Sign |2592|4627|PQC|Certificate growth|
| SLH-DSA-SHA2-128s | Sign |32|7856|PQC|Size-oriented|
| SLH-DSA-SHA2-128f | Sign |32|17088|PQC|Speed-oriented|
| SLH-DSA-SHA2-192s | Sign |48|16224|PQC|Size-oriented|
| SLH-DSA-SHA2-192f | Sign |48|35664|PQC|Speed-oriented|
| SLH-DSA-SHA2-256s | Sign |64|29792|PQC|Size-oriented|
| SLH-DSA-SHA2-256f | Sign |64|49856|PQC|Speed-oriented|
| AES-128-GCM | AEAD |16|16 tag|Key search|Hardware support|
| AES-192-GCM | AEAD |24|16 tag|Key search|Hardware support|
| AES-256-GCM | AEAD |32|16 tag|Key search|Hardware support|
| ChaCha20-Poly1305 | AEAD |32|16 tag|Key search|Software vectorization|
| SHA-256 | Digest |variable|32|Preimage search|Input length|
| SHA-384 | Digest |variable|48|Preimage search|Input length|
| SHA-512 | Digest |variable|64|Preimage search|Input length|
| SHA3-256 | Digest |variable|32|Preimage search|Sponge rate|
| SHA3-512 | Digest |variable|64|Preimage search|Sponge rate|

Shor denotes exposure given a capable machine. PQC denotes designs intended to withstand known quantum attacks. Hybrid assumes the standardized combiner and a secure surviving component. Search costs and collision bounds require separate models. AEAD rows use a 16-byte tag and exclude nonce and plaintext-length ciphertext.

### Encoding references

[PKCS #1](https://www.rfc-editor.org/rfc/rfc8017) · [FFDHE](https://www.rfc-editor.org/rfc/rfc7919) · [X25519/X448](https://www.rfc-editor.org/rfc/rfc7748) · [EdDSA](https://www.rfc-editor.org/rfc/rfc8032) · [ECDSA raw](https://www.rfc-editor.org/rfc/rfc7518) · [BIP340](https://bips.dev/340/) · [ML-KEM](https://doi.org/10.6028/NIST.FIPS.203) · [ML-DSA](https://doi.org/10.6028/NIST.FIPS.204) · [SLH-DSA](https://doi.org/10.6028/NIST.FIPS.205) · [Hybrid TLS](https://datatracker.ietf.org/doc/html/rfc10024) · [GCM](https://doi.org/10.6028/NIST.SP.800-38D) · [ChaCha20](https://www.rfc-editor.org/rfc/rfc8439) · [SHA-2](https://doi.org/10.6028/NIST.FIPS.180-4) · [SHA-3](https://doi.org/10.6028/NIST.FIPS.202)
