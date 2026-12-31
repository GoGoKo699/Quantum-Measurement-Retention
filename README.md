# Keeping a quantum sample while reporting its direction

**How well can an instrument return every copy of an unknown pure qubit after reporting the direction it found?**

The best joint guarantee follows from the leading eigenvector of a matrix as small as the available quantum memory. With two input spins and two memory levels, the best whole-block fidelity without a report constraint is about **81.62%**. Insisting on the best possible direction estimate reduces it to **60%**, even with unlimited quantum storage.

[Science](science/README.md) · [Model and result](science/model.md) · [Proof](science/result.md) · [Study guide](learning/README.md)

## [Decoding without the direction report](science/direction-retention.md)

An optimal report to an auditor still permits a persistent fidelity advantage for a coherent decoder at sufficiently small fixed c with ⌊c√n⌋ carriers. The [joint analysis](science/direction-retention.md) connects this model with [Spin-Carrier-Compression](https://github.com/GoGoKo699/Spin-Carrier-Compression).

## Choosing between return and comparison

Store n identical pure qubits before learning whether to return them all or test a
later qubit for a difference. With no direction-report constraint, **whole-block
fidelity tending to one and a never-false comparison deficit of order 1/n are
compatible exactly when D − log₂ log₂ n tends to infinity**. D counts coherent
levels, with free classical storage.

The [return argument](science/late-choice.md) shows why even a decoder with many
outcomes cannot compensate for a large leading filter weight.
[Universal-Comparison-Memory](https://github.com/GoGoKo699/Universal-Comparison-Memory)
supplies the comparison bound and the joint construction.

## How the result works

The instrument selects a direction and filters in order of the number of spins pointing against it. The filter keeps at most D amplitudes. Its shape sets the balance between a precise classical report and coherent recovery. With no reporting constraint, the leading loss is about 1.446 divided by D when D grows much more slowly than the sample size.

The output test projects the entire block onto the original product state. The receiver has a shared laboratory frame, unrestricted classical memory and no prior entanglement. See the [comparison with earlier work](references/README.md).

## Reproduce the examples

Run `python3 verification/verify.py` with NumPy installed. The check integrates the spin probabilities independently, tests the spectral comparison and recovers the exact two-level example. The [verification notes](verification/README.md) give the expected result and scope.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
