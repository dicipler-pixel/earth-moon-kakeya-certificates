"""tail_probe.py -- the shape of the cut-localised eigenvectors far from the cut.

Measured (v=0.5,u=0.4 and v=0.2,u=0.7, blocks of 400 cells):
  * the decay ratio |r_{c+1}/r_c| is the SAME for every ladder level j, to six digits, at each c;
  * it is not constant in c -- it drifts slowly downward -- so the tail is not a single geometric
    mode and not rho^c with rho = |B| = k.  For v=0.2,u=0.7 the ratios at c=250..300 are
    0.6695, 0.6364, 0.6113, 0.5913, 0.5750, 0.5615, against k = 0.4313.
  * beyond c ~ 300 (v=0.2) or c ~ 130 (v=0.5,u=0.4 at block 160, see ladder_check.py) the amplitude
    is at roundoff and the ratios are noise; read only the monotone stretch.
The j-independence is the useful part: the ladder levels differ only in a discrete label, and share
one envelope.  The eigenvectors are therefore Heun-type, not geometric, which is consistent with T_R
being a tridiagonal matrix with entries linear in c.
Runtime: about 90 s.
"""
import numpy as np, mpmath as mp
mp.mp.dps = 30

def build(v,u,w,L,N=8000):
    ks=2*np.pi*(np.arange(N)+0.5)/N
    E=np.sqrt(v*v+w*w-u*u+2*v*w*np.cos(ks)+0j)
    q=v+w*np.exp(-1j*ks); qt=v+w*np.exp(1j*ks)
    P=np.empty((N,2,2),complex)
    P[:,0,0]=0.5*(1-1j*u/E); P[:,1,1]=0.5*(1+1j*u/E)
    P[:,0,1]=-0.5*q/E; P[:,1,0]=-0.5*qt/E
    d=np.arange(-(L-1),L)
    G=np.einsum('dk,kab->dab',np.exp(1j*np.outer(d,ks)),P)/N
    C=np.zeros((2*L,2*L),complex)
    for c in range(L):
        for cp in range(L): C[2*c:2*c+2,2*cp:2*cp+2]=G[c-cp+L-1]
    T=np.zeros((2*L,2*L),complex)
    for c in range(L):
        a,b=2*c,2*c+1; x=c+0.5
        T[a,a]=1j*u*x; T[b,b]=-1j*u*x; T[a,b]=T[b,a]=v*x
        if c<L-1: T[b,a+2]=T[a+2,b]=w*(c+1)
    return C,T

for (v, u) in [(0.5, 0.4), (0.2, 0.7)]:
    E0=np.sqrt((1+v)**2-u**2); Ep=np.sqrt((1-v)**2-u**2)
    W=(E0+Ep)/2; V=(E0-Ep)/2; k=V/W
    D=2*np.pi*float(mp.ellipk(1-k*k))/float(mp.ellipk(k*k))
    th=float(mp.pi*mp.ellipf(mp.asin(u/(1-V*V)),k*k)/float(mp.ellipk(k*k)))
    L=400
    C,T=build(v,u,1.0,L)
    ev,R=np.linalg.eig(T)
    print(f"\nv={v} u={u}   k=v'/w'={k:.12f}   Delta={D:.8f}  theta={th:.8f}")
    for i in np.argsort(np.abs(ev))[:24]:
        r=R[:,i]; r=r/np.linalg.norm(r)
        if np.abs(r[-40:]).max()>1e-10: continue
        nu=r.conj()@C@r
        if abs(nu)<1e-13 or abs(1-nu)<1e-13: continue
        if np.linalg.norm(C@r-nu*r)>1e-6: continue
        eps=np.log((1-nu)/nu); j=eps.real/D
        if abs(j)>2.5: continue
        rs=np.abs(r[0::2]).real
        cs=list(range(250,381,10))
        ratios=[rs[c+1]/rs[c] for c in cs]
        print(f"  j={j:+.0f}: ratios {['%.9f'%x for x in ratios]}")
        print(f"          mean {np.mean(ratios):.10f}   k={k:.10f}   mean/k={np.mean(ratios)/k:.8f}")
