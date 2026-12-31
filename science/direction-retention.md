# Decoding without the direction report

An optimal report to an auditor still permits a persistent fidelity advantage for a coherent decoder at sufficiently small fixed c with ⌊c√n⌋ carriers.

## What the auditor learns and what a carrier can still do

At the best possible single-qubit report score, the optimal effect on the symmetric input has rank one. To see this, order the Dicke basis along the reported direction by the number of reversed spins. The report operator has strictly decreasing eigenvalues (n + 1 − t)/(n + 2), so only the top vector can contribute at equality. Every conditional carrier state therefore depends on the report alone. A receiver with the report could immediately prepare a parallel block and attain (n + 1)/(2n + 1) in whole-block fidelity.

Here the report goes to an auditor. A second, separately covariant apparatus receives just the physical spins. The crucial choice is whether it must measure those spins before constructing its output. No additional classical record or shared reference connects the two devices.

## Work through two inputs and one carrier

Take the reported axis as north for the calculation. Averaging the original two-spin projector under the posterior gives weights 3/5, 3/10 and 1/10 on the three Dicke levels. A north-pointing carrier followed by the symmetric universal cloner produces weights 2/3, 1/3 and zero. Their scalar product is 1/2.

For a decoder that measures first, work backwards from any prepared two-spin state. Its normalized overlap distribution on parallel inputs has mean Bloch vector of length at most 1/2. Averaging over the original reporting channel shrinks that vector by another factor 1/2. A one-spin effect can then give conditional return at most (1 + 1/4)/3 = 5/12. Parallel preparation along the measured direction attains it.

The gap at two inputs alone says little about large blocks. The growing-carrier argument uses a superposition of spin sectors for recovery and a concentration bound uniform over arbitrary prepared blocks. Its limiting separation applies for sufficiently small fixed positive c. It leaves the optimal curves at larger c undetermined.

## Proof and checks

The [full derivation in Spin-Carrier-Compression](https://github.com/GoGoKo699/Spin-Carrier-Compression/blob/8aa20aca32219af6da2ff47a9d5fa2c7638e24ba/science/direction-retention.md) gives the hypotheses, proof and limits. The [original account](https://github.com/GoGoKo699/Quantum-Measurement-Retention/tree/231373d9f1e265a93c9a7f48b137f2061244fe1f/science) supplies the starting model here.

Run `python3 verification/check_direction_retention.py` from the repository root to [check the finite example](../verification/check_direction_retention.py). See the [guided application](../learning/milestones.md) and [overview](../README.md).
