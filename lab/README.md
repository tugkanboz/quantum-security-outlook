# Local verification lab

Use Linux, Python 3.12, OpenSSL CLI 3.5+ with X25519MLKEM768, and Node 24. The CLI and the Python wheel may have different providers.

~~~sh
python -m venv .venv
. .venv/bin/activate
pip install cryptography==50.0.0
python -m unittest discover -s lab -v
node --test lab/model.test.cjs
python lab/bench.py > measurements.json
~~~

Run from the repository root. The tests generate ephemeral keys, bind to loopback and remove their temporary certificates. They cover hybrid negotiation, explicit legacy compatibility, rejection of an unsupported group, hostname mismatch, release verification after rotation, modified encapsulation, authenticated envelope integrity and a regression threshold. The envelope is a local fixture. Use a standardized authenticated protocol for production.

## Benchmarks

[Raw snapshot](../docs/results.json) · Linux x86-64, AMD EPYC 9V74 virtualized environment, Python 3.12.16, cryptography 50.0.0, OpenSSL 4.0.1. Values include language binding overhead. Scheduling, acceleration and shared-host load can change ordering.

| Pair | Median wall µs | p95 batch µs/op | Median CPU µs | Peak process MiB |
|---|---:|---:|---:|---:|
| X25519 |105.77|145.39|105.40|15.25|
| ML-KEM-768 |76.68|109.13|76.65|15.38|
| Ed25519 |197.11|270.36|197.07|15.50|
| ML-DSA-65 |1716.39|2020.56|1716.25|15.38|

Each child warms up 40 times, then runs 31 batches of 100 pairs. One pair performs both sides of X25519, one encapsulation and decapsulation, or a signature and verification over 128 bytes. Keys are reused for measurement only. Key generation, networking and certificate parsing are excluded. Peak RSS includes the interpreter. Batch percentiles cannot estimate individual request tails.

For a local gate, retain an earlier run from the same machine and execute
`python lab/check_budget.py baseline.json measurements.json`. The example threshold flags a median above 150% of baseline. Replace it with a service budget before enforcing. Hosted CI archives the run without comparing unrelated machines.

## Migration examples

Each standalone program generates an ML-KEM-768 key, encapsulates and decapsulates, compares secrets and prints only a success message. Each requires a supporting provider. The C# example uses the experimental .NET 10 API.

| Runtime | Command |
|---|---|
| Python with the dependency above | `python examples/kem.py` |
| Node 24.7+ | `node examples/kem.mjs` |
| Go 1.24+ | `go run examples/kem.go` |
| JDK 25 | `java examples/Kem.java` |
| .NET 10 with OpenSSL 3.5+ on Linux | `dotnet run --file examples/Kem.cs` |

The demos omit authentication, session binding, key storage and rotation. For network migration, enable a supported hybrid TLS group on both peers, require certificate verification and compare observed negotiation to policy. Keep strict and compatibility routes separate.
