"""Reconstruct the refined decoder bound and the two-spin example."""
from math import comb, sqrt

import numpy as np


def scores():
    points, w = np.polynomial.legendre.leggauss(6)
    total = np.zeros(2)
    for t, weight in zip((1+points)/2, 1.5*w):
        # Relative azimuth cancels. Include orbit factor three in the weight.
        block = np.array([1-t, sqrt(2*t*(1-t)), t])
        terms = block[:2]**2 * np.array([2,1]) / sqrt(5)
        total += weight*np.array([terms.sum()**2, terms @ terms])
    np.testing.assert_allclose(total, [4/5, 14/25], atol=1e-12, rtol=0)
    print("coherent %.6f, resolved %.6f" % tuple(total))


def refined(n, rng):
    # Split the output of a rectangular filter by a random isometry.
    def gaussian(shape):
        return rng.normal(size=shape) + 1j*rng.normal(size=shape)
    size = n+1
    d = min(4, size)
    a = gaussian((d, size))
    a /= np.linalg.norm(a)
    v, _ = np.linalg.qr(gaussian((3*size, d)))
    total = np.zeros((size, size), complex)
    leading = 0.
    b = np.array([[(n+1)*comb(n,i)*comb(n,j)/((2*n+1)*comb(2*n,i+j))
                   for j in range(size)] for i in range(size)])
    for r in np.split(v, 3):
        h = (r @ a).conj().T @ (r @ a)
        total += h
        values = np.linalg.eigvalsh(h)[::-1]
        leading += values[0]
        x = np.sqrt(np.clip(values / values.sum(), 0, None))
        loss = 1 - x @ b @ x
        energy = 0.5 * np.sum(b * (x[:, None] - x[None, :])**2)
        assert abs(loss - energy) < 1e-12
        assert loss >= b[0, n]*(x[0]-x[-1])**2 - 1e-12
    np.testing.assert_allclose(total, a.conj().T @ a, rtol=0, atol=1e-12)
    assert leading >= np.linalg.eigvalsh(total)[-1] - 1e-12


if __name__ == "__main__":
    scores()
    rng = np.random.default_rng(8129)
    for n in range(2, 17):
        for _ in range(4):
            refined(n, rng)
    print("60 decoder refinements and 180 branch energy identities passed")
