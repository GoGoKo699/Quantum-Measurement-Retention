# Can a decoder hide a large filter weight?

Suppose one encoder stores n copies of an unknown pure qubit. A later request
specifies either whole-block return or comparison with a new qubit. A comparison
click must rule out equality with certainty. Its efficiency is the minimum click
probability on an orthogonal test qubit. Return is scored by projection onto the
original n-copy state, including every measurement outcome. We require both
guarantees uniformly over input directions.

A shared frame and an unrestricted classical record are available. At most D
coherent levels cross the delay on each branch, with no prior entanglement.
There is no prescribed accuracy for a directional report.

**Joint threshold.** Fidelity can approach one with comparison deficit of order
1/n exactly when D − log₂ log₂ n tends to infinity. This holds for arbitrary
decoder instruments. The [full theorem and filter construction](https://github.com/GoGoKo699/Universal-Comparison-Memory/blob/main/science/late-choice.md)
are in Universal-Comparison-Memory. Here we derive the obstruction on the return
side.

## What survives a change of decoder

Resolve the early encoding into individual Kraus maps A. Average over uniform
pure directions. The input is then maximally mixed on the symmetric space,
so each map has weight equal to its squared Hilbert–Schmidt norm divided by n+1.
For a fixed nonzero A put ρ = A†A / Tr(A†A).

A return operation may depend on the available classical record. Any output
outside the symmetric space can first be replaced by a fixed symmetric state
without lowering the score. For this resulting channel write Rⱼ for its Kraus
operators and form the positive effects Hⱼ = A†Rⱼ†RⱼA. Their sum is A†A.
Discard zero terms. With probabilities pⱼ = Tr(Hⱼ)/Tr(A†A), the normalized
operators ρⱼ = Hⱼ/Tr(Hⱼ) average to ρ.

Test those operators on one leading eigenvector of ρ. This gives

```math
\sum_j p_j\lambda_{\max}(\rho_j)\ge\lambda_{\max}(\rho).
```

This comparison uses only trace preservation on return. The measurement for a
later test qubit has no access to the index j. Optimizing a comparison separately
on each refined return branch would change the experiment.

## How fidelity detects concentration

For each refined return branch, write x for the square roots of the eigenvalues
of ρⱼ in decreasing order, padded with zeros through index n. The [ordered
filter bound](result.md#from-channels-to-short-vectors) controls the branch's
mean return fidelity per unit weight by xᵀBx. Use the [full matrix](model.md)
with all n+1 coordinates. Its rows sum to one by the binomial integral, so

```math
1-x^\mathsf{T} Bx=\frac12\sum_{i,k} B_{ik}(x_i-x_k)^2.
```

If x₀² ≥ δ for a fixed δ above zero, choose a fixed integer k ≥ 4/δ. Since
xₖ² ≤ 1/(k+1), the two terms connecting 0 and k cost at least δ B₀ₖ/4 for
all n ≥ k. The explicit matrix gives B₀ₖ → 2⁻ᵏ⁻¹. Even a small fixed fraction
of such branches prevents mean fidelity from approaching one.

Thus fidelity tending to one forces the mean largest eigenvalue of the refined
effects to vanish. Since the eigenvalues lie between zero and one, this follows
by bounding the mean by δ plus the probability of exceeding δ and then sending
δ to zero. The same holds for the **original** effects by the inequality above.

## Where comparison enters

The [one-sided effect bound](https://github.com/GoGoKo699/Universal-Comparison-Memory/blob/b48ee3dc1bb3927eb6bf82be0142919e9877354c/science/comparison.md)
and [weight recurrence](https://github.com/GoGoKo699/Universal-Comparison-Memory/blob/b48ee3dc1bb3927eb6bf82be0142919e9877354c/science/dimension.md)
give a different constraint. If comparison deficit is at most C/n, at least
half the original branch weight has optimal branch deficit at most 2C/n.
On these branches the final positive eigenvalue is at most 2C/n. Reading the
recurrence backward bounds earlier eigenvalues by successive square roots.
For D ≤ log₂ log₂ n + a with fixed a, the ith largest is at most
the following quantity for C ≥ 1 and indices starting at one.

```math
\lambda_i\le 16C\exp(-2^{i-a}\ln 2).
```

This summable envelope forces a fixed positive leading weight, contradicting
the return requirement.

In the other direction, use a growing number of linearly decreasing amplitudes
followed by a tail whose weights fall doubly exponentially. The gentle slope
makes the return loss vanish. The short tail makes the comparison deficit
asymptotic to 1/(n+1). The receiver can either embed the amplitudes for return
or compare with the new qubit in the rotated frame.

## Two copies

Take normalized filter amplitudes 2/√5 and 1/√5 followed by zero. Coherent
embedding gives return fidelity 4/5. Reading the memory level before embedding
resolves two rank-one effects. The mean largest eigenvalue rises from 4/5 to
one and the fidelity falls to 14/25. The same early filter supports a never-false
comparison of efficiency 2/5 when the comparison is requested.

[Check the example](../verification/README.md#late-choice) ·
[Learning route](../learning/README.md#keeping-track-of-the-decoder) · [Overview](../README.md)
