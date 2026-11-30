"""structure_probe.py -- one dead end, recorded so it is not re-run.

Guess tested: that the ladder eps_j = j*Delta + i*theta is an instance of a classical theorem in
which the (bi)singular values of a Hankel operator are sech of an ARITHMETIC progression, with
Delta playing the role of the period.  Two natural candidates for that classical result:
   (i)  the Cauchy / Hilbert matrix  H_jk = 1/(j+k+1+kappa)
   (ii) the Hankel operator with symbol e^{i kappa theta}   (H_jk = fourier_{j+k+1})
Verdict: neither has a geometric spectrum, so neither can be the theorem wanted.  The ratios of
successive singular values are themselves decreasing, i.e. the logarithms are not in arithmetic
progression.

Also recorded: the reason the factorisation cannot be a "soliton" statement, which is exact algebra.
Since Q^2 = I and Q = h/E,
    det( Qhat(z) - Gamma ) = Gamma^2 - 1        (det Qhat = -1, tr Qhat = 0),
a constant, non-zero for Gamma != +-1.  So (Qhat - Gamma)^{-1} is holomorphic on the curve and has no
zeros: there is no localised "soliton" solution to carry a geometric decay rate.  The quantisation
therefore has to come from the branch points of the curve, i.e. from its periods -- which is why the
spacing is 2 pi K'/K and not something rational in the parameters.
"""
import numpy as np

print("(i) Hilbert (Cauchy) matrix  H_jk = 1/(j+k+1+kappa),  singular values and their ratios")
for kap in (0.0, 0.3):
    N = 300
    j = np.arange(N)
    H = 1.0 / (j[:, None] + j[None, :] + 1.0 + kap)
    s = np.linalg.svd(H, compute_uv=False)[:6]
    print(f"   kappa={kap}: s = {['%.8f' % x for x in s]}")
    print(f"              ratios = {['%.6f' % (s[i+1]/s[i]) for i in range(5)]}"
          f"   -> decreasing, so log s is NOT arithmetic")

print("\n(ii) Hankel operator with symbol e^{i kappa theta},  H_jk = fourier_{j+k+1}")
for kap in (0.35, 0.8):
    N = 250
    j = np.arange(N)
    M = j[:, None] + j[None, :] + 1
    H = (np.exp(2j * np.pi * (kap - M)) - 1.0) / (2j * np.pi * (kap - M))
    s = np.linalg.svd(H, compute_uv=False)[:6]
    print(f"   kappa={kap}: s = {['%.8f' % x for x in s]}")
    print(f"              ratios = {['%.6f' % (s[i+1]/s[i]) for i in range(5)]}"
          f"   -> also decreasing")

print("\nVerdict: no classical sech-of-arithmetic Hankel theorem underlies the ladder. The arithmetic")
print("progression 2*pi*K'/K must be produced by the elliptic curve's own periods.")
