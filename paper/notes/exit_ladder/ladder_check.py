"""Independent check of the sharp predictions of (star):
     eps_0 purely imaginary  <=>  nu_0 = 1/(1+e^{i theta}) exactly (no real part)
     Re eps_{j+1} - Re eps_j = Delta = 2 pi K'/K exactly
Built from scratch (Fourier coefficients of P), not from the paper's script.
"""
import numpy as np, mpmath as mp

def predict(v,u,w=1.0):
    E0=np.sqrt((v+w)**2-u**2); Ep=np.sqrt((w-v)**2-u**2)
    W=(E0+Ep)/2; V=(E0-Ep)/2; k=V/W; m=k*k
    s=u*w/(w*w-V*V)
    K=float(mp.ellipk(m)); th=float(mp.pi*mp.ellipf(mp.asin(s),m)/K)
    return 2*np.pi*float(mp.ellipk(1-m))/K, th

def build(v,u,w,L,N=12000):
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
        for cp in range(L):
            C[2*c:2*c+2,2*cp:2*cp+2]=G[c-cp+L-1]
    T=np.zeros((2*L,2*L),complex)
    for c in range(L):
        a,b=2*c,2*c+1; x=c+0.5
        T[a,a]=1j*u*x; T[b,b]=-1j*u*x; T[a,b]=T[b,a]=v*x
        if c<L-1: T[b,a+2]=T[a+2,b]=w*(c+1)
    return C,T

def levels(v,u,L,w=1.0,nlev=9,tail=40):
    C,T=build(v,u,w,L)
    ev,R=np.linalg.eig(T)
    out=[]
    for i in np.argsort(np.abs(ev))[:4*nlev]:
        r=R[:,i]; r=r/np.linalg.norm(r)
        if np.abs(r[-tail:]).max()>1e-8: continue      # must decay away from the cut
        nu=r.conj()@C@r                                # quotient r^*Cr, kept only because res below validates it
        res=np.linalg.norm(C@r-nu*r)
        if res>1e-6 or abs(nu)<1e-13 or abs(1-nu)<1e-13: continue
        out.append((ev[i].real, np.log((1-nu)/nu), res))
    out.sort(key=lambda t:t[0])
    return out

for (v,u) in [(0.50,0.40),(0.20,0.70)]:
    D,th=predict(v,u)
    print(f"\nv={v} u={u}   predicted Delta={D:.12f}  theta={th:.12f}  theta/pi={th/np.pi:.12f}")
    for L in (100,200):
        lv=levels(v,u,L)
        if not lv: print(f"   L={L}: no edge levels"); continue
        rows=[]
        for lam,eps,res in lv:
            j=eps.real/D
            rows.append((j,eps.real,eps.imag,res))
        rows.sort()
        eps_s=sorted({round(r[1],9) for r in rows})
        sp=[eps_s[i+1]-eps_s[i] for i in range(len(eps_s)-1)]
        sp=[x for x in sp if 0.5*D<x<1.5*D]
        jm=min(rows,key=lambda r:abs(r[0]-round(r[0])))
        print(f"   L={L:3d}: levels j = {[f'{r[0]:+.4f}' for r in rows]}")
        print(f"           Im eps   = {[f'{r[2]:+.7f}' for r in rows]}   (theta = {th:.7f})")
        print(f"           spacing = {np.mean(sp) if sp else float('nan'):.10f}  relerr {abs(np.mean(sp)-D)/D if sp else float('nan'):.2e}"
              f"   |Im eps - theta| max = {max(abs(r[2]-th) for r in rows):.2e}")
        # eps_j = j Delta + i theta forces eps_{-j} = -conj(eps_j); a strong falsifier
        sc={round(r[0]): r[1]+1j*r[2] for r in rows}
        for jj in sorted(sc):
            if jj>0 and -jj in sc:
                print(f"           symmetry |eps_-{jj} + conj(eps_+{jj})| = {abs(sc[-jj]+np.conj(sc[jj])):.2e}")
