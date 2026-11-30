"""tR_spectrum.py -- the cut-localised spectrum of T_R, measured independently.

Claim (produced by swarm member m4, verified here and by nobody else yet):
    lambda_j = j * tau + eta,        tau = pi W/(2K),      eta = i * u W Upsilon/(8 K),
    Upsilon = int_{-pi}^{pi} (w^2+v w cos k) / ((E(k)^2+u^2) E(k)) dk,
so that eps_j = log((1-nu_j)/nu_j) = j * 2 pi K'/K + i theta.

This script does NOT use m4's code: it builds C_R and T_R from the Fourier coefficients of P,
diagonalises T_R, selects the eigenvectors that decay away from the cut, fits
lambda_j = j*tau + eta by least squares, and prints the residuals and the comparison.
Two things worth noting:
  * Omega = int dk/E = 4K/W (not 4K'/W), i.e. twice the real half-period 2K/W of the Abel theorem;
  * the fitted eta is purely imaginary and equals u W Upsilon/(8K) to all digits.
Runtime: about 20 s per parameter point.
"""
import numpy as np, mpmath as mp
mp.mp.dps = 30

def predict(v, u, w=1.0):
    v, u, w = mp.mpf(v), mp.mpf(u), mp.mpf(w)
    E0 = mp.sqrt((v+w)**2-u**2); Ep = mp.sqrt((w-v)**2-u**2)
    W, V = (E0+Ep)/2, (E0-Ep)/2
    k = V/W; m = k**2
    K = mp.ellipk(m); Kp = mp.ellipk(1-m)
    s = u*w/(w*w-V*V)
    theta = mp.pi*mp.ellipf(mp.asin(s), m)/K
    D = 2*mp.pi*Kp/K
    Om = mp.quad(lambda t: 1/mp.sqrt(float(v*v+w*w-u*u)+2*float(v*w)*mp.cos(t)), [-mp.pi, mp.pi])
    Ups = mp.quad(lambda t: (w*w+v*w*mp.cos(t)) /
                  ((v*v+w*w-u*u+2*v*w*mp.cos(t)+u*u) *
                   mp.sqrt(v*v+w*w-u*u+2*v*w*mp.cos(t))), [-mp.pi, mp.pi])
    return dict(W=W, V=V, k=k, K=K, Kp=Kp, theta=theta, Delta=D, Omega=Om, Upsilon=Ups,
                tau=mp.pi*W/(2*K), eta=u*W*Ups/(8*K))

def build(v, u, w, L, N=8000):
    ks = 2*np.pi*(np.arange(N)+0.5)/N
    E = np.sqrt(v*v+w*w-u*u+2*v*w*np.cos(ks)+0j)
    q = v+w*np.exp(-1j*ks); qt = v+w*np.exp(1j*ks)
    P = np.empty((N, 2, 2), complex)
    P[:, 0, 0] = 0.5*(1-1j*u/E); P[:, 1, 1] = 0.5*(1+1j*u/E)
    P[:, 0, 1] = -0.5*q/E; P[:, 1, 0] = -0.5*qt/E
    d = np.arange(-(L-1), L)
    G = np.einsum('dk,kab->dab', np.exp(1j*np.outer(d, ks)), P)/N
    C = np.zeros((2*L, 2*L), complex)
    for c in range(L):
        for cp in range(L):
            C[2*c:2*c+2, 2*cp:2*cp+2] = G[c-cp+L-1]
    T = np.zeros((2*L, 2*L), complex)
    for c in range(L):
        a, b = 2*c, 2*c+1; x = c+0.5
        T[a, a] = 1j*u*x; T[b, b] = -1j*u*x; T[a, b] = T[b, a] = v*x
        if c < L-1:
            T[b, a+2] = T[a+2, b] = w*(c+1)
    return C, T

for (v, u) in [(0.42, 0.31), (0.15, 0.55)]:
    d = predict(v, u)
    L = 150
    C, T = build(v, u, 1.0, L)
    ev, R = np.linalg.eig(T)
    rows = []
    for i in np.argsort(np.abs(ev))[:40]:
        r = R[:, i]; r = r/np.linalg.norm(r)
        if np.abs(r[-30:]).max() > 1e-8:
            continue
        nu = r.conj()@C@r
        if abs(nu) < 1e-13 or abs(1-nu) < 1e-13:
            continue
        if np.linalg.norm(C@r-nu*r) > 1e-6:
            continue
        eps = np.log((1-nu)/nu)
        rows.append((round(eps.real/float(d['Delta'])), eps, ev[i]))
    rows.sort(key=lambda t: t[0])
    js = np.array([r[0] for r in rows], float)
    lams = np.array([r[2] for r in rows])
    A = np.vstack([js, np.ones_like(js)]).T
    sol, *_ = np.linalg.lstsq(A, lams, rcond=None)
    print(f"\nv={v} u={u}  w=1  L={L}")
    print(f"  Omega = int dk/E = {mp.nstr(d['Omega'],12)}   4K/W = {mp.nstr(4*d['K']/d['W'],12)}"
          f"   4K'/W = {mp.nstr(4*d['Kp']/d['W'],12)}")
    print(f"  tau  predicted pi W/(2K) = {mp.nstr(d['tau'],12)}    fitted = {sol[0]:.12f}")
    print(f"  eta  predicted i u W Upsilon/(8K) = {mp.nstr(1j*d['eta'],12)}    fitted = {sol[1]:.12f}i")
    print(f"  least-squares residual over j = {js.min():+.0f}..{js.max():+.0f}: "
          f"{np.abs(A@sol-lams).max():.2e}")
    print(f"  theta = {mp.nstr(d['theta'],12)}   Delta = {mp.nstr(d['Delta'],12)}")
    print(f"  max |Re eps_j - j*Delta| / Delta = "
          f"{max(abs(r[1].real-js[k]*float(d['Delta']))/float(d['Delta']) for k, r in enumerate(rows)):.2e}")
