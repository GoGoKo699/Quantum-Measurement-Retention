"""Compare finite spin predictions to direct coherent-state quadrature."""
from math import comb
import numpy as np

def kernel(n):
    return np.array([[(n+1)*comb(n,i)*comb(n,j)/((2*n+1)*comb(2*n,i+j))
                      for j in range(n+1)] for i in range(n+1)])

def check(n):
    B = kernel(n)
    t, weights = np.polynomial.legendre.leggauss(n+2)
    t = (t+1)/2
    p = np.array([comb(n,i)*t**i*(1-t)**(n-i) for i in range(n+1)])
    np.testing.assert_allclose(B, (n+1)*0.5*(p*weights)@p.T, atol=2.e-13)
    i = np.arange(n)
    a = (i+1)*(n-i)
    L = np.diag(np.r_[a,0] + np.r_[0,a])-np.diag(a,1)-np.diag(a,-1)
    lam, Q = np.linalg.eigh(L)
    test = np.r_[1., np.cumprod((n-i)/(n+2+i))]
    np.testing.assert_allclose(Q.T @ B @ Q, np.diag(test), atol=1.e-12)
    assert np.all(1-test <= lam/(n+1)+1.e-12)
    assert np.all(1-test >= lam/(n+1+lam)-1.e-12)
    for D in (1, 2, n, n+1):
        for price in (0., 0.05, 1.):
            _, vec = np.linalg.eigh(B[:D,:D]-price*np.diag(np.arange(D)))
            assert np.max(np.diff(abs(vec[:,-1])),initial=0)<1.e-11

for n in range(1,19):
    check(n)
assert abs(np.linalg.eigvalsh(kernel(2)[:2,:2])[-1]-(5+10**.5)/10)<1.e-13
print("Finite kernel, spectral bounds and ordered optima verified for n = 1 through 18.")
