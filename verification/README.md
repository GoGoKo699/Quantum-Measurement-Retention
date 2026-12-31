# Reproduce the finite checks

From the repository root, use Python 3.10 or newer with NumPy 1.24 or newer. Leave assertions enabled.

```sh
python3 verification/verify.py
```

Expected output

```text
Finite kernel, spectral bounds and ordered optima verified for n = 1 through 18.
```

The check integrates the spin probabilities independently, tests the spectral comparison and recovers the exact two-level example. These checks address the stated finite cases and numerical tolerances. The [proof](../science/result.md) establishes the full result.

[Source code](verify.py) · [Overview](../README.md)

## Late choice

Run the [decoder check](check_late_choice.py) under the same conditions.

```sh
python3 verification/check_late_choice.py
```

```text
coherent 0.800000, resolved 0.560000
60 decoder refinements and 180 branch energy identities passed
```

The first line integrates squared return amplitudes with and without resolving
the two levels. The integrands are polynomials of degree at most four. Six Gauss
nodes suffice. The second test splits random isometries into three decoder
operators, reconstructs the original effect, checks the largest-eigenvalue bound
and evaluates the stochastic energy identity on each resulting normalized
spectrum. The tolerance of 10⁻¹² allows double-precision rounding on matrices
of size at most 17. The [general decoder argument](../science/late-choice.md)
also covers continuous records.
