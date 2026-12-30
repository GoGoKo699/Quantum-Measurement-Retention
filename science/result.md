# Why an ordered filter is optimal

[Model and theorem](model.md) · [Checks](../verification/README.md)

## From channels to short vectors

The input lives in the symmetric space of dimension $`n+1`$. Project the output to that space and replace the orthogonal outcome by any symmetric state. This cannot lower the block score and preserves the report. Refine all Kraus indices for analysis. Each resulting square matrix $`A`$ factors through the memory, so its rank is at most $`D`$. It need not be positive or covariant. The weights $`\mathrm{Tr}(A^\dagger A)/(n+1)`$ sum to one. The identities below apply to outcome densities as well as sums, using the finite trace measure of the instrument.

Normalize a nonzero matrix to squared Hilbert–Schmidt norm one. Its contribution per unit weight to the return score is

```math
(n+1)\int|\langle s_u|A|s_u\rangle|^2\,du .
```

Let $`X=|A|`$ and $`Y=|A^\dagger|`$. Cauchy–Schwarz on the singular vectors bounds the integrand by $`Q_X Q_Y`$, where $`Q_H(u)=\langle s_u|H|s_u\rangle`$. This is at most $`(Q_X^2+Q_Y^2)/2`$. The two positive operators have the same eigenvalues $`x_i`$ in decreasing order. The isospectral inequality of [Abreu](https://arxiv.org/abs/2608.12248), proved in the needed form below, places both lists in the Dicke basis ordered by the number of spins opposite the report. For $`t=1-|\langle v,u\rangle|^2`$ that basis has probabilities $`p_i(t)=\binom ni t^i(1-t)^{n-i}`$, with $`t`$ uniform. Integrating $`(n+1)p_i p_j`$ gives exactly $`B_{ij}`$. Hence the block score is at most $`x^T Bx`$.

The report score uses $`X^2`$ alone. Azimuthal integration kills off-diagonal entries in the report basis. The test operator has eigenvalues $`(n+1)\int_0^1(1-t)p_i(t)\,dt=(n+1-i)/(n+2)`$ in decreasing order. Pairing the largest eigenvalues together maximizes the trace, since the matrix of squared basis overlaps is doubly stochastic. Thus the report cost is at least $`\sum_i i x_i^2`$. The same positive diagonal seed saturates both bounds. The gap between nonsymmetric and symmetric output spaces has already been accounted for.

## Why the sorting step works

For a positive operator $`H`$ on the symmetric space of $`k`$ spins, consider the trace-preserving map

```math
C_k(H)=\frac{a_0^\dagger H a_0+a_1^\dagger H a_1}{k+2}
```

on the next symmetric space. Here $`a_b`$ removes one spin of type $`b`$ with factor equal to the square root of its occupation. For a rank-$`l`$ output projection $`P`$, the positive operator $`\sum_b a_b P a_b^\dagger`$ is at most $`(k+2)I`$ and has trace $`l(k+1)`$. With eigenvalues $`h_0\ge\cdots\ge h_k`$, the sum of the largest $`l`$ output eigenvalues is consequently at most

```math
\sum_{i=0}^{l-2}h_i+\left(1-\frac{l}{k+2}\right)h_{l-1}
\qquad (1\le l\le k+1).
```

The full trace is fixed. An ordered diagonal input attains every bound simultaneously. Its output entries $`[(k+1-i)h_i+i h_{i-1}]/(k+2)`$ remain ordered, with absent terms zero. Each partial-sum bound is a convex combination of two consecutive partial sums. Induction therefore gives majorization after any number of steps by the output started from the ordered input.

For a final size $`m`$ the rescaled map, multiplied by $`(m+1)/(n+1)`$, is the compression of $`H\otimes I^{\otimes(m-n)}`$ to the symmetric space. Indeed, splitting off the last spin gives exactly the one-step formula before trace normalization, and the nested symmetric projections absorb each other. Its expectation on $`u^{\otimes m}`$ equals $`Q_H(u)`$. Integrating the squared expectation is bounded by the normalized trace of the square by Cauchy–Schwarz and the resolution of the identity. The resolution follows by integrating the Dicke probabilities and azimuth. Majorization bounds this trace by the corresponding ordered one. At occupation $`j`$ the ordered rescaled operator has diagonal entry equal to the mean of $`h_i`$ when drawing $`n`$ spins without replacement from $`m`$ containing $`j`$ opposite spins. For fixed $`n`$ this differs uniformly from sampling with replacement by at most $`2\|H\|\binom n2/m`$, by coupling through repeated draws. The normalized trace of its square thus tends by Riemann sums to the integral of the ordered squared symbol. This proves the claimed ordering.

## Realizing the bound

For any nonnegative unit vector $`x`$ of length $`d`$, define $`X_v`$ as the diagonal seed with these entries in the Dicke basis pointing along $`v`$, padded by zeros. Use Kraus density $`\sqrt{n+1}X_v`$ with uniform measure, report $`v`$ and transmit the support coordinates coherently. Rotational averaging makes the integrated effect the identity by irreducibility and trace. The receiver embeds the coordinates in the same basis. These two scores are exactly $`x^TBx`$ and $`R=\sum i x_i^2`$ even if the entries are unordered. A finite realization follows by convexifying the finite list of real and imaginary matrix coefficients specifying completeness and both scores as polynomials in the input density. Compactness and Carathéodory's theorem give a finite weighted subset.

For fixed price $`a\ge0`$ maximize $`F-aR`$. The matrix in the theorem has strictly positive off-diagonal entries, so adding a large scalar multiple of the identity gives a simple leading eigenvalue with positive vector. The rank-one case is immediate. This proves the support formula. The optimal report cost varies continuously from the zero-price value to zero as the price diverges, since the leading eigenspace stays simple and the first-coordinate trial gives a fixed lower bound. All intermediate constraints are attained by continuity. At zero budget use the first-coordinate seed, and for a loose budget use price zero. These observations prove the stated infimum without an assumption of differentiability at the endpoints.

## The price of finite memory

Write $`j_{0,1}`$ for the first positive zero of the Bessel function $`J_0`$. With no report constraint, as $`D\to\infty`$ and $`D/n\to0`$,

```math
D(1-F_*)\longrightarrow j_{0,1}^2/4 .
```

Here is a spectral proof that does not replace the finite kernel by a limiting kernel without error control. Extend vectors by zeros to length $`n+1`$. Write $`K`$ for the full matrix and $`L`$ for the positive difference operator with quadratic form

```math
x^T Lx=\sum_{i=0}^{n-1}(i+1)(n-i)(x_i-x_{i+1})^2 .
```

Both are symmetric and preserve the polynomial spaces in the index. For $`L`$, expanding the two neighboring differences on $`i^\ell`$ gives leading coefficient $`\ell(\ell+1)`$. For $`K`$, draw a beta variable with parameters $`i+1,n-i+1`$ and then a binomial count of size $`n`$. Its falling factorial moments give leading coefficient $`\lambda_\ell=\prod_{b=0}^{\ell-1}(n-b)/(n+2+b)`$. Orthogonalizing the monomials in order therefore diagonalizes both. With $`H=L/(n+1)`$, product expansion of the inverse and the union bound on the product itself give

```math
H(I+H)^{-1}\ \le\ I-K\ \le\ H .
```

Indeed the inverse factors exceed one by $`(2+2b)/(n-b)`$, whereas the direct factors fall short by $`(2+2b)/(n+2+b)`$.

On $`m`$ coordinates, impose $`z_m=0`$. The minimum Rayleigh quotient for $`\sum_{i=0}^{m-1}(i+1)(z_i-z_{i+1})^2`$ is the first zero $`b_m`$ of the Laguerre polynomial $`L_m`$. Expanding the tridiagonal determinant gives the recurrence $`(i+1)L_{i+1}(t)=(2i+1-t)L_i(t)-i L_{i-1}(t)`$ with $`L_0=1,L_1=1-t`$. The series $`L_m(s/m)=\sum_i\binom mi(-s/m)^i/i!`$ converges uniformly on bounded intervals to $`J_0(2\sqrt{s})`$ by factorial domination. Positivity before the first zero and its sign change there give $`m b_m\to j_{0,1}^2/4`$. Thus the trial vector on $`D`$ coordinates gives loss at most $`b_D`$.

For the matching bound let $`x`$ be the optimal unit vector and $`y=(I+H)^{-1}x`$. Then

```math
\|x-y\|^2+y^T H y=x^T H(I+H)^{-1}x\le 1-F_*=O(D^{-1}).
```

For fixed $`\delta\gt0`$, some $`m`$ between $`D`$ and $`(1+\delta)D`$ satisfies $`|y_m|^2=O_\delta(D^{-2})`$ because the entire tail has squared norm $`O(D^{-1})`$. Subtract $`y_m`$ from the first $`m`$ coordinates to get a vector of norm $`1-o(1)`$ with a zero boundary. Its differences through that boundary are unchanged. There the factors $`(n-i)/(n+1)`$ tend uniformly to one. Therefore the loss is at least $`(1-o(1))b_m`$. Taking the lower limit and then sending $`\delta`$ to zero gives the stated constant. This argument requires a growing dimension small compared with the sample size. It makes no assertion of this form for nearly full storage.

[Return to the experiment](model.md) · [Learning map](../learning/README.md)
