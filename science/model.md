# A direction report and the returned sample

A source sends $`n`$ copies of one unknown pure qubit $`u`$. The receiver must announce a pure direction $`v`$ and later return the entire block. The only link from measurement to return is a classical record of unrestricted size and a register with at most $`D`$ orthogonal levels, with no preshared entanglement. Any joint operation is allowed on either side. The announced direction is a function of the record. The apparatus may have a laboratory frame.

Use normalized uniform measure on the Bloch sphere. Write $`s_u=u^{\otimes n}`$. The two scores, averaged over input and outcomes, are

```math
G=\mathbb E|\langle v,u\rangle|^2,\qquad
F=\mathbb E\langle s_u|\rho_{\rm out}|s_u\rangle .
```

Thus $`F`$ tests the whole block in one projection. Returning a single good marginal can conceal correlations that this projection detects. A random common rotation before and after the protocol makes both scores independent of input without changing either average. Thus the upper frontier also holds when both scores must be guaranteed for **every** direction.

## The finite answer

Set $`d=\min(D,n+1)`$ and $`R=(n+2)(1-G)-1`$. A smaller $`R`$ means a more accurate report. Use zero-based indices $`0\le i,j\lt d`$ and the matrix

```math
B_{ij}=\frac{n+1}{2n+1}\,
 \frac{\binom ni\binom nj}{\binom{2n}{i+j}} .
```

For an allowed report cost $`R\le r`$, with $`r\ge0`$, the best return score is

```math
F_*(r)=\inf_{a\ge0}\left[
 ar+\lambda_{\max}\big(B-a\,\mathrm{diag}(0,1,\ldots,d-1)\big)
\right].
```

A demand $`r\lt0`$ is impossible. For finite price $`a`$ take the positive unit eigenvector of the displayed matrix, use its entries as amplitudes of a direction-dependent filter, and keep the filtered state in $`d`$ levels. The [proof](result.md) gives the normalization and the choice of price.

| Setting | Best block fidelity |
|---|---|
| Only classical storage, or the most accurate possible report | $`(n+1)/(2n+1)`$ |
| Enough storage for the full symmetric subspace and no useful report required | $`1`$ |
| Two inputs, two levels and no report constraint | $`(5+\sqrt{10})/10`$ |

For growing memory with $`D/n\to0`$ and no report constraint, the loss is [asymptotic to a constant divided by D](result.md#the-price-of-finite-memory). A dimension doubling can therefore halve the leading loss even though both protocols have unlimited classical storage. No gate or storage-time advantages are assumed.

[Science guide](README.md) · [Prior work](../references/README.md)
