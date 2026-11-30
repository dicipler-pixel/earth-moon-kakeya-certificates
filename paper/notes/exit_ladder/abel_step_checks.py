"""abel_step_checks.py -- every number and every identity quoted in abel_step.md.

Run:  python3 abel_step_checks.py
Needs sympy and mpmath.  High precision numerics use mp.mp.dps = 30; they CORROBORATE
the symbolic identities, they are not the proof of them.

Notation (paper, Lemma 5.1):
   E0 = sqrt((v+w)^2-u^2),  Epi = sqrt((w-v)^2-u^2),  W = (E0+Epi)/2,  V = (E0-Epi)/2,
   k = V/W,  s = u w/(w^2-V^2),  theta = (pi/K) F(arcsin s|k),  Delta = 2 pi K'/K.
Curve:  y^2 = -z(V+Wz)(Vz+W) = -v w z (z-A)(z-B),   A = -W/V,  B = -V/W.
"""
import sympy as sp
import mpmath as mp
mp.mp.dps = 30

print("#" * 78)
print("# PART 1.  Exact symbolic identities (sympy).  These ARE the proof.")
print("#" * 78)

v, w, u, V, W, z = sp.symbols('v w u V W z', positive=True)
# Lemma 5.1 gives, for V = (E0-Epi)/2 and W = (E0+Epi)/2:
#     V^2 + W^2 = v^2 + w^2 - u^2        and        V W = v w
# We use exactly these two relations.  (Eliminating W gives (L) below for V^2.)
L = sp.expand(V**2 - (v**2 + w**2 - u**2) + (v * w / V)**2) * V**2
L = sp.expand(V**4 - (v**2 + w**2 - u**2) * V**2 + v**2 * w**2)
print("\n  (L)  the quadratic satisfied by X = V^2:   ", L, " = 0")

def zero(e, label):
    """Test e == 0 as a rational identity in v,w,u,V with W = vw/V and L = 0."""
    e = sp.simplify(sp.expand(e.subs(W, v * w / V)))
    num, den = sp.fraction(sp.cancel(sp.together(e)))
    _, r = sp.div(sp.Poly(sp.expand(num), V), sp.Poly(L, V))
    r = sp.simplify(r.as_expr())
    print(f"      {label:<58s} remainder = {r}")
    return r == 0

A, B, k = -W / V, -V / W, V / W
xi = lambda zz: W * (V + W * zz) / (V * (W + V * zz))

print("\n  I1.  xi(z) = A(z-B)/(B(z-A)) = W(V+Wz)/(V(W+Vz))")
zero(xi(z) - A * (z - B) / (B * (z - A)), "two forms of xi agree")
print("       xi(B)=", sp.simplify(xi(B)), "  xi(0)=", sp.simplify(xi(0)),
      "  xi -> infinity at z = A (a pole of xi, i.e. the branch point A)")

print("\n  I2.  the differential reduces to Legendre form with parameter k^2")
zs = sp.symbols('xi_', positive=True)
z_of = sp.simplify(A * B * (zs - 1) / (zs * B - A))
y2 = sp.simplify(-sp.expand(z_of * (V + W * z_of) * (V * z_of + W)))
ratio = sp.simplify(sp.diff(z_of, zs)**2 / y2 * (W**2 * zs * (1 - zs) * (1 - k**2 * zs)))
print(f"      z(xi) = {z_of}")
print(f"      (dz/y)^2 / [1/(W^2 xi(1-xi)(1-k^2 xi))]  =  {sp.simplify(ratio)}   -> "
      + ("IDENTICAL" if sp.simplify(ratio - 1) == 0 else "MISMATCH"))
zero(sp.expand(z_of * (V + W * z_of) * (V * z_of + W) - v*w*z_of*(z_of-A)*(z_of-B)), "z(V+Wz)(Vz+W) = vw z(z-A)(z-B), so y^2 = -vw z(z-A)(z-B)")

print("\n  I3.  xi(z0) = s^2  at z0 = -v/w        [the whole Abel step]")
zero(xi(-v / w) - (w**2 - W**2) / (w**2 - V**2), "(i)   xi(z0) = (w^2-W^2)/(w^2-V^2)")
zero((w**2 - W**2) * (w**2 - V**2) - u**2 * w**2, "(ii)  (w^2-W^2)(w^2-V^2) = u^2 w^2")
zero((w**2 - W**2) / (w**2 - V**2) - (u * w / (w**2 - V**2))**2, "(iii) that equals s^2")

print("\n" + "#" * 78)
print("# PART 2.  High-precision numerics (mpmath, dps = 30).  Corroboration only.")
print("#" * 78)

def data(vv, uu, ww=1):
    vv, uu, ww = mp.mpf(vv), mp.mpf(uu), mp.mpf(ww)
    E0 = mp.sqrt((vv + ww)**2 - uu**2); Ep = mp.sqrt((ww - vv)**2 - uu**2)
    WW = (E0 + Ep) / 2; VV = (E0 - Ep) / 2
    kk = VV / WW; m = kk**2; s = uu * ww / (ww**2 - VV**2)
    K = mp.ellipk(m)
    return dict(v=vv, u=uu, w=ww, V=VV, W=WW, k=kk, m=m, s=s, K=K,
                theta=mp.pi * mp.ellipf(mp.asin(s), m) / K,
                Delta=2 * mp.pi * mp.ellipk(1 - m) / K)

def curve(vv, uu, ww=1):
    d = data(vv, uu, ww); W_, V_ = d['W'], d['V']
    AA, BB = -W_ / V_, -V_ / W_
    yf = lambda zz: mp.sqrt(-mp.mpc(zz) * (V_ + W_ * mp.mpc(zz)) * (V_ * mp.mpc(zz) + W_))
    return d, AA, BB, (lambda a, b: mp.quad(lambda zz: 1 / yf(zz), [a, b]))

pts = [(0.50,0.40),(0.30,0.50),(0.50,0.25),(0.20,0.70),(0.60,0.30),(0.10,0.80),(0.45,0.40)]
print("\n  N1.  int_B^z0 dz/y  /  int_B^0 dz/y   =   F(arcsin s|k)/K   =   theta/pi")
print(f"      {'v':>5} {'u':>5} {'k':>10} {'s':>10} {'Abel ratio':>17} {'theta/pi':>17} {'diff':>9}")
worst = 0
for (vv, uu) in pts:
    d, AA, BB, I = curve(vv, uu)
    z0 = -d['v'] / d['w']
    r = I(BB, z0) / I(BB, 0)
    t = d['theta'] / mp.pi
    worst = max(worst, abs(r.real - t), abs(r.imag))
    print(f"      {vv:5.2f} {uu:5.2f} {float(d['k']):10.6f} {float(d['s']):10.6f} "
          f"{mp.nstr(r.real,14):>17} {mp.nstr(t,14):>17} {mp.nstr(r.real-t,3):>9}")
print(f"      largest deviation over 7 points: {mp.nstr(worst,3)}")

print("\n  N2.  half periods:  int_B^0 = 2K/W,   int_B^A = 2 i K'/W,   ratio = K'/K")
worst = 0
for (vv, uu) in pts:
    d, AA, BB, I = curve(vv, uu)
    b = I(BB, 0); a = I(BB, AA)
    e1 = abs(b - 2 * d['K'] / d['W']); e2 = abs(a - 2j * mp.ellipk(1 - d['m']) / d['W'])
    r = abs(a) / abs(b); t = mp.ellipk(1 - d['m']) / d['K']
    worst = max(worst, e1, e2, abs(r - t))
    print(f"      v={vv:4.2f} u={uu:4.2f}:  int_B^0={mp.nstr(b,13):>18} 2K/W={mp.nstr(2*d['K']/d['W'],13):>18}"
          f"   |int_B^A|/int_B^0={mp.nstr(r,12)} K'/K={mp.nstr(t,12)}")
print(f"      largest deviation: {mp.nstr(worst,3)}")

print("\n  N3.  int_0^inf deta/sqrt(eta(1+eta)(1+k^2 eta)) = 2K'   (the negative-xi half period)")
worst = 0
for (vv, uu) in pts:
    d, AA, BB, I = curve(vv, uu)
    g = lambda e: 1 / mp.sqrt(e * (1 + e) * (1 + d['m'] * e))
    lhs = mp.quad(g, [0, 1, mp.inf]); rhs = 2 * mp.ellipk(1 - d['m'])
    worst = max(worst, abs(lhs - rhs))
print(f"      largest deviation over 7 points: {mp.nstr(worst,3)}")

print("\n  N4.  the ladder normalisation, stated as an identity (pure algebra, no numerics):")
print("       eps_j = j Delta + i theta    <=>    (b/2pi) eps_j = j a + (i/2) rho,")
print("       a = |int_B^A| = 2K'/W  the imaginary half period,  b = int_B^0 = 2K/W  the real one,")
print("       rho = int_B^z0 = (2/W) F(arcsin s|k).  Check: Delta = 2 pi a/b and theta = pi rho/b.")
worst = 0
for (vv, uu) in pts:
    d, AA, BB, I = curve(vv, uu)
    a = abs(I(BB, AA)); b = I(BB, 0).real; rho = I(BB, -d['v'] / d['w']).real
    worst = max(worst, abs(2 * mp.pi * a / b - d['Delta']), abs(mp.pi * rho / b - d['theta']))
print(f"      largest deviation over 7 points: {mp.nstr(worst,3)}")

print("\n  N5.  a 200-point random sweep of the gapped region (dps = 40, seed 20261130).")
print("       maxima over the sample; takes about half a minute.")
_mpdps = mp.mp.dps
mp.mp.dps = 40
import random
random.seed(20261130)

def sweep_point(vv, uu, ww=1):
    d = data(vv, uu, ww)
    W_, V_ = d['W'], d['V']
    AA, BB = -W_ / V_, -V_ / W_
    yf = lambda zz: mp.sqrt(-mp.mpc(zz) * (V_ + W_ * mp.mpc(zz)) * (V_ * mp.mpc(zz) + W_))
    I = lambda a, b: mp.quad(lambda zz: 1 / yf(zz), [a, b])
    z0 = -vv / ww
    xi = W_ * (V_ + W_ * z0) / (V_ * (W_ + V_ * z0))
    ratio = I(BB, z0) / I(BB, 0)
    return (abs(ratio.real - d['theta'] / mp.pi), abs(ratio.imag), abs(xi - d['s']**2),
            abs(abs(I(BB, AA)) / I(BB, 0).real - mp.ellipk(1 - d['m']) / d['K']), d['s'])

n, worst, smax = 0, [0, 0, 0, 0], mp.mpf(0)
while n < 200:
    vv = mp.mpf(random.uniform(0.02, 0.7)); uu = mp.mpf(random.uniform(0.02, 0.9))
    if (1 - vv)**2 - uu**2 < mp.mpf('0.04'):
        continue
    r = sweep_point(vv, uu); n += 1
    worst = [max(worst[i], r[i]) for i in range(4)]; smax = max(smax, r[4])
print(f"      |Abel ratio - theta/pi|   max = {mp.nstr(worst[0],3)}")
print(f"      |Im(Abel ratio)|          max = {mp.nstr(worst[1],3)}")
print(f"      |xi(z0) - s^2|            max = {mp.nstr(worst[2],3)}")
print(f"      |period ratio - K'/K|     max = {mp.nstr(worst[3],3)}")
print(f"      max s over the sample       = {mp.nstr(smax,8)}   (stays in (0,1))")
mp.mp.dps = _mpdps
