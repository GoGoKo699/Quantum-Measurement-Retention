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
