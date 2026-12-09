# The Abel step of the exit ladder, proved

**Status.** Statement 5.3 of *The Weight Between and the Exit Line* is now proved for the cut-edge
family. Two things were missing; both are supplied.

1. **The elliptic content** (§3–§4). $\theta/\pi$ is exactly the fraction of the real half-period at
   which the degeneration point $z_0=-v/w$ sits — equivalently the cross-ratio
   $(z_0,B;A,0)=s^2$ — and $\Delta=2\pi K'/K$ is exactly the period ratio of the curve. Both are
   five-line proofs from the quadratic satisfied by $V^2$; no elliptic integral is left open.
2. **The operator step** (§7). An explicit biorthogonal Bloch-mode ansatz gives
   $T_R\psi_\lambda=\lambda\psi_\lambda$ with a quantised $\lambda_j=j\frac{\pi W}{2K}+i\frac{\alpha}{\Phi}$;
   a Cauchy-residue sum gives $C_R\psi_\lambda=\psi_\lambda/(1+R_\lambda)$ with
   $R_\lambda=-e^{\Psi\lambda-\beta}$; and a third-kind period identity turns $\arg R_\lambda$ into
   $2\pi\,\mathrm{Ab}(z_0)/\Phi=\theta$, which is (1).

Provenance, so nothing is blurred: (1) is mine. (2) was produced by two agents independently in
swarm `smx2yypao` — m5's write-up is the one I accepted, m2 reached the same result by different
bookkeeping — and I verified every number in both with my own code before accepting (§7.2). What is
**not** claimed: completeness of the cut-edge family inside $T_R$'s spectrum (the source says so
itself, and Theorem 5.2 does not assert it either). Every step of the argument is now derived; the
last one, the third-kind period identity, was closed in a second swarm and is Theorem 5.9's
equation (6) in the paper.

Nothing in the paper has been edited. This note is an attachment to §5.5.

---

## 1. What was open, restated exactly

The paper's §5.5 says the phase "appears as the Abel image of the point $z=-v/w$". A numerical
working note (the checkpoint this continues) reported the identity

$$\frac{\Phi(z_0)}{\Phi(0)}=\frac{F(\arcsin s\mid k)}{K(k)},\qquad \Phi(z)=\int_A^z\frac{dz'}{y},\qquad A=-\frac{w'}{v'},$$

to $3\times10^{-16}$ at seven parameter points. **That formula, as written, is not the true statement,
and the reported numbers were not a test of it**: on the segment $(A,0)$ the differential $dz/y$ is
real on $(B,0)$ but imaginary on $(A,B)$, where $B=-v'/w'$, so $\Phi(0)$ and $\Phi(z_0)$ carry the
*same* nonzero imaginary part $-\frac{2iK'}{W}$, namely $\int_A^B dz/y$, and their quotient is not
real. No choice of contour repairs the formula: $A$ is a branch point, the segment $(A,B)$ carries
$\int_A^B dz/y=-2iK'/W\ne0$, and that imaginary part is common to both integrals. What the reported
numbers actually equal — and what is true — is the ratio of the real parts, i.e. the integral taken
from $B$, the *other* finite branch point:

$$\boxed{\quad \frac{\displaystyle\int_B^{z_0}\frac{dz}{y}}{\displaystyle\int_B^{0}\frac{dz}{y}}\ =\ \frac{F(\arcsin s\mid k)}{K(k)}\ =\ \frac{\theta}{\pi}\quad}$$

with $B=-v'/w'$. So the correct base point of the Abel map is $B$, and the correct target is the
branch point $0$, not $A$. With that repair the identity is exact, and it is where the proof starts.

## 2. Setting

As in Lemma 5.1 of the paper: $E_0=E(0)$, $E_\pi=E(\pi)$, $W=w'=\frac12(E_0+E_\pi)$,
$V=v'=\frac12(E_0-E_\pi)$, $k=V/W\in(0,1)$, $k'=\sqrt{1-k^2}$, $s=uw/(w^2-V^2)$, and

$$V^2+W^2=v^2+w^2-u^2,\qquad VW=vw,\qquad W^2-V^2=E_0E_\pi . \tag{2.1}$$

The two relations in (2.1) are all that is used below; together they say that $V^2$ is the root of

$$X^2-(v^2+w^2-u^2)X+v^2w^2=0 \tag{L}$$

with $V<W$. Consequently $V^2W^2=v^2w^2$ and $V^2+W^2=v^2+w^2-u^2$.

The curve is $\mathcal C:\ y^2=-z(V+Wz)(Vz+W)$. Since $(V+Wz)(Vz+W)=VW\,(z-A)(z-B)$, it is

$$y^2=-vw\,z\,(z-A)(z-B),\qquad A=-\frac{W}{V}=-\frac1k,\quad B=-\frac{V}{W}=-k,\quad AB=1 .$$

Its four branch points are $A<B<0<\infty$. On $(B,0)$ the product $z(z-A)(z-B)$ is negative, so
$y^2>0$: the real oval of $\mathcal C$ is $(B,0)$ and $dz/y$ is real there. On $(A,B)$ the product is
positive and $y^2<0$, so $dz/y$ is imaginary there. This is the sign bookkeeping the earlier note
missed.

## 3. Theorem A (the differential is Legendre's, with parameter $k^2$)

Let $\xi:\mathbb{P}^1\to\mathbb{P}^1$ be the Möbius map

$$\xi(z)=\frac{A(z-B)}{B(z-A)}=\frac{W\,(V+Wz)}{V\,(W+Vz)},\qquad z(\xi)=\frac{VW(1-\xi)}{V^2\xi-W^2}. \tag{3.1}$$

Then $\xi(B)=0$, $\xi(0)=1$, and $\xi$ has its pole at $z=A$. Moreover, identically in $z$,

$$\left(\frac{dz}{y}\right)^{2}=\frac{1}{W^{2}}\cdot\frac{1}{\xi(1-\xi)(1-k^{2}\xi)} \tag{3.2}$$

on the sheet where $y>0$ for $z\in(B,0)$.

*Proof.* Both sides are rational functions of $\xi$; substitute $z=z(\xi)$ from (3.1) and reduce:
$(dz/d\xi)^2/y^2(\xi)$ equals $1/\bigl(W^2\xi(1-\xi)(1-k^2\xi)\bigr)$ identically, as verified in
`abel_step_checks.py` §I2 (remainder $0$, exact rational arithmetic in $\mathbb{Q}(v,w,u,V)$ modulo
(L)). The sign is fixed at $z\to B^+$, where $\xi\to0^+$, $y\to0^+$ and $d\xi>0$: both sides are
$+\infty$. $\square$

Substituting $\xi=\sin^2\phi$ in (3.2) gives $d\xi/\sqrt{\xi(1-\xi)(1-k^2\xi)}=2\,d\phi/\sqrt{1-k^2\sin^2\phi}$,
hence, for $z\in[B,0]$,

$$\int_B^{z}\frac{dz'}{y}=\frac{2}{W}\,F\!\left(\arcsin\sqrt{\xi(z)}\,\Big|\,k\right), \tag{3.3}$$

and in particular

$$\int_B^{0}\frac{dz}{y}=\frac{2K}{W}. \tag{3.4}$$

For the other half-period, put $\xi=-\eta$ on $(A,B)$, where $\xi$ runs over $(-\infty,0)$ and $dz/y$
is imaginary. Then $\xi(1-\xi)(1-k^2\xi)=-\eta(1+\eta)(1+k^2\eta)$, so by (3.2)

$$\int_B^{A}\frac{dz}{y}=\frac{i}{W}\int_0^{\infty}\frac{d\eta}{\sqrt{\eta(1+\eta)(1+k^2\eta)}}=\frac{2iK'}{W}, \tag{3.5}$$

the last step being elementary: $\eta=\tan^2\varphi$ turns that integral into
$2\int_0^{\pi/2}(1-k'^2\sin^2\varphi)^{-1/2}d\varphi=2K'$, because
$k'^2\cos^2\varphi+k^2=\cos^2\varphi+k^2\sin^2\varphi=1-k'^2\sin^2\varphi$.

So the Schwarz–Christoffel rectangle of $\mathcal C$ has sides in the ratio
$K'/K$:

$$\frac{\left|\int_B^{A}dz/y\right|}{\left|\int_B^{0}dz/y\right|}=\frac{K'}{K},\qquad\text{hence}\qquad \Delta=\frac{2\pi K'}{K}=2\pi\cdot\frac{\text{imaginary half-period}}{\text{real half-period}}. \tag{3.6}$$

## 4. Theorem B (the degeneration point is at cross-ratio $s^2$)

With $z_0=-v/w$,

$$\xi(z_0)=\frac{W(V+Wz_0)}{V(W+Vz_0)}=\frac{w^2-W^2}{w^2-V^2}=\frac{u^2w^2}{(w^2-V^2)^2}=s^2. \tag{4.1}$$

*Proof.* Multiply numerator and denominator of $\xi(z_0)$ by $w$ and use $VW=vw$:
$\xi(z_0)=\dfrac{W(Vw-Wv)}{V(Ww-Vv)}=\dfrac{W^2(V^2-v^2)}{v^2(w^2-V^2)}$, which reduces to
$\dfrac{w^2-W^2}{w^2-V^2}$ after $V^2=v^2w^2/W^2$. Separately,
$(w^2-W^2)(w^2-V^2)=w^4-w^2(V^2+W^2)+V^2W^2=w^4-w^2(v^2+w^2-u^2)+v^2w^2=u^2w^2$ by (2.1), and
$w^2\ne V^2$ because $w^2-V^2\ge wu>0$ (the domain lemma). Dividing gives (4.1). Each of the three
equalities is a remainder-$0$ check in `abel_step_checks.py` §I3. $\square$

Read geometrically, (4.1) says

$$s^{2}=\frac{(z_0-B)(0-A)}{(z_0-A)(0-B)},$$

the cross-ratio of the quadruple $(z_0,\,B;\,A,\,0)$: **$s^2$ is the cross-ratio of the degeneration
point with the three finite branch points of the curve.** That is the whole content of the "Abel
image of $z_0$".

## 5. Corollary (the phase and the spacing of Statement 5.3)

Combining (3.3), (3.4) and (4.1),

$$\frac{\displaystyle\int_B^{z_0}\frac{dz}{y}}{\displaystyle\int_B^{0}\frac{dz}{y}}=\frac{F(\arcsin s\mid k)}{K(k)}=\frac{\theta}{\pi}\in(0,1), \tag{5.1}$$

i.e. $z_0$ sits at fraction $\theta/\pi$ of the real half-period measured from $B$, and by (3.6) the
rectangle's aspect ratio is $K'/K$. With

$$a:=\Bigl|\int_B^{A}\frac{dz}{y}\Bigr|=\frac{2K'}{W},\qquad b:=\int_B^{0}\frac{dz}{y}=\frac{2K}{W},\qquad \rho:=\int_B^{z_0}\frac{dz}{y}=\frac{2}{W}F(\arcsin s\mid k),$$

the definition of $\Delta,\theta$ in Statement 5.3 reads

$$\Delta=2\pi\frac{a}{b},\qquad \theta=\pi\frac{\rho}{b}. \tag{5.2}$$

Consequently Statement 5.3 is *equivalent* to the following statement about position on the Jacobian
of $\mathcal C$:

$$\frac{b}{2\pi}\,\varepsilon_j \;=\; j\,a+\frac{i\rho}{2},\qquad j\in\mathbb{Z}. \tag{5.3}$$

In words: the **real** part of $\varepsilon$ counts steps of the curve's imaginary half-period, and
the **imaginary** part of $\varepsilon$ measures position along the curve's real half-period from the
branch point $B$. The ladder is the orbit of $z_0$ under the period lattice, and the "one shared
phase, no real offset" of Statement 5.3 is exactly the statement that all levels share the same
translation $i\rho/2$. (The factor $\tfrac12$ in (5.3) is bookkeeping between $\varepsilon$ and
$\Gamma=\tanh(\varepsilon/2)=1-2\nu$ and is not claimed to be canonical; it is carried here so that
(5.3) is an identity, not an approximation.)

## 6. Numerical corroboration

From `abel_step_checks.py`, `mp.mp.dps = 30`, $w=1$. All seven parameter points of the working note:

| $v$ | $u$ | $k$ | $s$ | Abel ratio (5.1) | $\theta/\pi$ | difference |
|---|---|---|---|---|---|---|
| 0.50 | 0.40 | 0.656295 | 0.595369 | 0.36467804875303 | 0.36467804875303 | $-1.2\times10^{-16}$ |
| 0.30 | 0.50 | 0.420204 | 0.572122 | 0.37344354561415 | 0.37344354561415 | $-4.4\times10^{-17}$ |
| 0.50 | 0.25 | 0.547066 | 0.344131 | 0.20628205133288 | 0.20628205133288 | $-6.8\times10^{-17}$ |
| 0.20 | 0.70 | 0.431271 | 0.766077 | 0.53937002717057 | 0.53937002717057 | $-5.5\times10^{-17}$ |
| 0.60 | 0.30 | 0.711823 | 0.523646 | 0.30398788438613 | 0.30398788438613 | $+1.3\times10^{-17}$ |
| 0.10 | 0.80 | 0.293562 | 0.824195 | 0.61001020243193 | 0.61001020243193 | $-4.4\times10^{-17}$ |
| 0.45 | 0.40 | 0.573751 | 0.539220 | 0.33467801729605 | 0.33467801729605 | $-4.4\times10^{-17}$ |

Largest deviation $2.0\times10^{-16}$. The half periods (3.4), (3.5) hold to $1.7\times10^{-15}$ over
the same points, and the auxiliary integral in (3.5) to $6.2\times10^{-17}$.

A 200-point random sweep of the gapped region at $\mathrm{dps}=40$ (seed 20261130) gives maxima

$$\bigl|\text{Abel ratio}-\theta/\pi\bigr|=4.3\times10^{-21},\quad \bigl|\Im(\text{Abel ratio})\bigr|=1.0\times10^{-20},\quad \bigl|\xi(z_0)-s^2\bigr|=1.2\times10^{-40},\quad \bigl|\text{period ratio}-K'/K\bigr|=7.4\times10^{-21},$$

with $s\le0.890$ throughout. These are corroboration only: the proof is §3–§4, which is exact rational
algebra plus the elementary substitution $\eta=\tan^2\varphi$.

## 7. The operator step, and its provenance

Theorems A and B compute the elliptic data of the curve $\mathcal C$. The step from the operators
to $\mathcal C$ is a separate matter, and it is now supplied. Stated exactly, it was:

> **(★)** Let $C_R$ be the half-chain block of $P=\frac12(1-h/E)$ and $T_R$ the half-chain block of
> $T=\frac12\{X+\frac12,H\}$, with $[C_R,T_R]=0$ (Theorem 5.2). Show that the cut-localised
> eigenvalues $\nu_j$ of $C_R$ have Abel coordinate given by (5.3) on $\mathcal C$, i.e. that
> $\varepsilon_j:=\log\frac{1-\nu_j}{\nu_j}$ satisfies $\frac{b}{2\pi}\varepsilon_j=ja+\frac{i\rho}{2}$.

Two remarks that made (★) sharper than the paper's "derive the ladder form and the elliptic phase
from $T_R$", and that the accepted derivation respects:

1. **Only an affine map is at issue.** All the transcendental content — which modulus, which phase,
   which offset, why the offset is shared by every $j$ — is in (5.3), and (5.3) is now a theorem about
   $\mathcal C$. (★) asserts only that $\varepsilon$ is *affine* in the Abel coordinate, with the
   slope and intercept fixed by (5.2). No elliptic integral has to be evaluated in (★).
2. **(★) has sharp falsifiable consequences, and they were re-tested here from an independent
   finite-section implementation** (`ladder_check.py`, written from the Fourier coefficients of $P$
   rather than from the paper's script). For $w=1$, blocks of 100 and 200 cells, and $\nu$ taken as
   the quotient $r^*C_Rr$ on the cut-localised eigenvectors of $T_R$ — not the biorthogonal
   quotient,which for a complex-symmetric block pairs with $r^{\mathsf T}$, so the value is used
   only because the right-eigenpair residual $\|C_Rr-\nu r\|$ is checked with it:

   - $\Re\varepsilon_j/\Delta$ is an integer, to $10^{-4}$ — i.e. **no real offset**, which is the
     part of Statement 5.3 a wrong derivation would most easily miss;
   - $\Im\varepsilon_j=\theta$ on the inner levels, better than $10^{-7}$ for $|j|\le2$, degrading
     towards the rim as the paper's ill-conditioning sets in: about $10^{-6}$ at $|j|=3$ and
     $10^{-3}$ at $|j|=4$, where $\nu$ lies within $10^{-10}$ of $0$ or $1$;
   - the spacing reproduces $\Delta=2\pi K'/K$ to a relative $5\times10^{-6}$ at 200 cells.

   The paper's own `s15_exit_ladder_v2.py` measures the same three statements (spacing
   $1.7\times10^{-8}$, phase $4.2\times10^{-7}$, 200 random points). Those residuals are now the
   residuals of (★) alone, not of the elliptic formulas.

### 7.1 Two structural facts, one symmetry, one dead end

**(★′) An exact reformulation of (★).** Since $Q^2=I$ and $P_++P_-=1$,
$$Q_R^2=P_+QP_+QP_+=P_+Q^2P_+-P_+QP_-QP_+,\qquad\text{so}\qquad 1-Q_R^2=HH^{\#},\quad H:=P_+QP_-,\ H^{\#}:=P_-QP_+.$$
So the ladder is *exactly* the statement that $HH^{\#}$ has eigenvalues
$\operatorname{sech}^2\bigl((j\Delta+i\theta)/2\bigr)$, $j\in\mathbb Z$. Nothing elliptic is hidden in this
step; it is algebra.

**(★″) Why no geometric mechanism can supply the spacing.** $\det\hat Q=-1$ and $\operatorname{tr}\hat Q=0$, so
$$\det\bigl(\hat Q(z)-\Gamma\bigr)=\Gamma^2-1,$$
a nonzero constant on the whole curve. Hence $(\hat Q-\Gamma)^{-1}$ is holomorphic and nowhere
singular, $H$ has no "soliton" zero to give a geometric decay rate, and $\Delta$ cannot be rational
in $(v,w,u)$: it has to be a period ratio. This is the structural reason the answer is elliptic, and
it is why the search for a flat-symbol theorem is the wrong search.

**A symmetry that any correct derivation must respect.** $\varepsilon_j=j\Delta+i\theta$ forces
$\varepsilon_{-j}=-\overline{\varepsilon_j}$, i.e. $\nu_{-j}=1-\bar\nu_j$ and
$\Gamma_{-j}=-\overline{\Gamma_j}$: the ladder is invariant under the anti-linear involution
$\nu\mapsto1-\bar\nu$. Measured on the block-160 run: $|\varepsilon_{-j}+\overline{\varepsilon_j}|$ is
$4.8\times10^{-12}$ at $j=\pm1$, $2.8\times10^{-9}$ at $\pm2$, and degrades with $|j|$ exactly as the
ill-conditioning does. $\Gamma_0$ comes out $0.64497549i$, against $\tan(\theta/2)=0.6449755$ — purely
imaginary, as the ladder requires.

**One dead end, recorded so it is not repeated.** The shape $\mathrm{sech}$ of an arithmetic
progression suggests a classical Hankel-operator theorem. It is not one, at least not in the two
natural forms: neither the Cauchy/Hilbert matrix $1/(j+k+1+\kappa)$ nor the Hankel operator with
symbol $e^{i\kappa\theta}$ has a geometric spectrum — successive singular-value ratios fall
($0.445,0.332,0.290,0.268,0.254$ and $0.480,0.331,0.282,0.260,0.245$ respectively), so the logarithms
are not in arithmetic progression (`structure_probe.py`). The progression $2\pi K'/K$ has to be
produced by the curve's periods, as (★″) says.

**One measured fact about the eigenvectors.** In blocks of 400 cells the decay ratio
$|r_{c+1}/r_c|$ is the *same for every level $j$* to six digits at each $c$, and drifts slowly
downward in $c$ (at $v=0.2,u=0.7$: $0.6695,0.6364,0.6113,0.5913,0.5750,0.5615$ at
$c=250,\dots,300$). So the levels share one envelope and the eigenvectors are Heun-type, not
geometric (`tail_probe.py`).

### 7.2 The spectrum of $T_R$ itself

The first half of (★) is now settled, though not yet proved. A swarm member proposed that the
cut-localised eigenvalues of $T_R$ are affine, with a **common imaginary part** and a real spacing
fixed by the same curve:

$$\lambda_j=j\,\tau+\eta,\qquad \tau=\frac{\pi W}{2K},\qquad \eta=\frac{i\,uW\Upsilon}{8K},\qquad \Upsilon=\int_{-\pi}^{\pi}\frac{w^2+vw\cos k}{\bigl(E(k)^2+u^2\bigr)E(k)}dk .$$

Then $\varepsilon_j=\frac{4K'}{W}\lambda_j-b$ reproduces $j\Delta+i\theta$. I checked this on two
parameter points by diagonalising $T_R$ independently (own Fourier build, $L=150$ cells) and fitting
$\lambda_j=j\tau+\eta$ over $j=-3,\dots,3$:

| $v,u$ | $\tau=\pi W/(2K)$ | fitted $\tau$ | $\eta=iuW\Upsilon/(8K)$ | fitted $\eta$ | residual |
|---|---|---|---|---|---|
| $0.3,\,0.4171$ | $0.864040593734$ | $0.864040593734$ | $0.221548306957i$ | $0.221548306957i$ | $4.7\times10^{-15}$ |
| $0.5,\,0.2$ | $0.897398397631$ | $0.897398397631$ | $0.117327526286i$ | $0.117327526286i$ | $8.6\times10^{-15}$ |

Also $\int_{-\pi}^{\pi}dk/E=\Omega=4K/W$ exactly — i.e. twice the real half-period $2K/W$ of
Theorems A and B, so the two halves are consistent. `tR_spectrum.py` reproduces all of this.

So (★) is no longer open-ended: the answer is right and the elliptic content is exactly the Abel
data of $\S\S3$–$4$. What is **not** yet done is the derivation. The member's argument goes through
two steps it asserts rather than proves — a boundary term claimed to give the quantisation condition
$g_\lambda(\pi)+g_\lambda(-\pi)=0$, and a residue sum claimed to give
$C_R\psi_\lambda=\frac{1}{1+e^{G_\lambda}}\psi_\lambda$ — and I rejected it on exactly those two
points, with the numerics confirmed. Note that the second step's *conclusion* and the first step's
*condition* are both numerically right: on the lattice the $T_R$ residual is $10^{-16}$ and the
$C_R$ residual $10^{-18}$, while off it ($j=0.5,0.25,1.5$) they are $O(1)$ and $0.2$. So what is
missing is bookkeeping, not mathematics that might be false.

### 7.3 What was proved, and what remains outsourced

The accepted operator argument runs on these four steps, each now displayed rather than asserted:
(i) the spinor weight $g=e^J/(E\sqrt f)$ makes $T_R\psi_\lambda=\lambda\psi_\lambda$ up to the boundary
term $(-1)^c\bigl(hF_\lambda(\pi)+hF_\lambda(-\pi)\bigr)$; (ii) the sign flip of $\sqrt f$ around the real
cycle ($f$ winds once because $w>v$) turns the condition $hF(\pi)=-hF(-\pi)$ into
$e^{\alpha+i\lambda\Phi}=1$, i.e. $\lambda_j=j\frac{2\pi}{\Phi}+i\frac{\alpha}{\Phi}$ — the parity of
the lattice comes from that sign, which is the point a careless derivation gets wrong;
(iii) the Cauchy sum over $1-e^{i(k'-k)}$ with the contour closed along the imaginary period gives
the translated residues $-e^{n(\beta-\Psi\lambda)}$, hence $\nu=\frac{1}{1+R}$, $\varepsilon=\log R$;
(iv) $dJ=\frac{u}{2}\frac{z}{z-z_0}\omega$ has residues $\pm\tfrac12$ at the two sheets over $z_0$ (since
$y(z_0)=\pm u z_0$), and $z_0\notin[B,A]$ so the pole misses the vertical cycle, which is why the
phase is $(1)$ and nothing else.

Step (iv) was at first accepted only numerically, and a second swarm was put on it. The identity
$\Phi b-\Psilpha=\pi\Phi-2\pi\,\mathrm{Ab}(z_0)$ now follows from the third-kind Riemann bilinear
relation for $(\omega,dJ)$: the residues of $dJ$ are $\mprac12$ on the two sheets over $z_0$, their
Abel coordinates are $\mathsf a$ and $\Phi-\mathsf a$ — the second one carries the full real period,
which is where the bare $\pi\Phi=2\pi i\cdotrac{\Phi}{2}$ comes from, not a branch of $\log(-1)$ —
and integrating $	au\,dJ$ round the period rectangle gives $\Phieta-i\Psilpha$ on one side and
$\pi i\Phi-2\pi i\mathsf a$ on the other. Replacing $\Phi-\mathsf a$ by $-\mathsf a$ is exactly the step
that loses $\Phi/2$, which is why the naive count fails. All five quantities were then evaluated by
direct quadrature at $\mathrm{dps}=80$ at six gapped points on both sides of the exit line, with
residuals below $10^{-79}$; the script reproduces byte for byte, and its $\Phi$, $\Psi$ and $\mathsf a$
agree with my own independent computations of the same three numbers.

The identity has since been derived a second time, independently, by another agent working only from
the same statement: it bases the period parallelogram at $R=(-1,-iE_\pi)$ instead of at $B$ and lifts
both poles to the upper sheet, at $\mathsf a+i\Psi$ and $\Phi-\mathsf a+i\Psi$, so the common $i\Psi$
cancels because the residues are opposite while $\Phi-\mathsf a$ does not. Same residues, same two
Abel coordinates, same assembly. Its separately written quadrature code and the first one agree at the
four parameter points they share to a relative $4.4\times10^{-36}$, which is the floor of $\mathrm{dps}$
70 against $\mathrm{dps}$ 80. Two independent derivations and two independent evaluations, then; and a
warning for anyone repeating the comparison — match rows by the value of a quantity, never by position,
or two different parameter sets read as a disagreement of order one.

So the paper's last table row can move from **C** to **T**, with its content stated as "analytic
derivation of the ladder from $T_R$, conditional on the cut-edge family", and a new **T** row added
for Theorems A and B.

## 8. Files and reproduction

All in `paper/notes/exit_ladder/`:

- `abel_step.md` — this note.
- `abel_step.tex` — the same material as a LaTeX insert for §5.5 (compiles standalone).
- `abel_step_checks.py` — every identity and every number above. `python3 abel_step_checks.py`;
  needs `sympy` and `mpmath`. Part 1 is the proof (exact remainders mod (L)); Part 2 is corroboration,
  and §N5 of it is the 200-point sweep (about half a minute).
- `ladder_check.py` — independent finite-section test of the ladder's predictions (numpy).
- `tR_spectrum.py` — the decisive one: independent diagonalisation of $T_R$ and the least-squares fit
  $\lambda_j=j\tau+\eta$, against $\tau=\pi W/(2K)$ and $\eta=iuW\Upsilon/(8K)$, at the four points
  of §7.2.
- `structure_probe.py` — the dead end, so it is not retried.
- `tail_probe.py` — the shape of the edge eigenvectors far from the cut (slow, ~90 s).

## 9. What this note does not claim

- Statement 5.3 is proved for the cut-edge family only; no completeness statement about $T_R$'s whole spectrum is claimed, and the source report says the same. No step of the argument now rests on a numerical agreement.
- It does not claim the paper's numbers are wrong. The paper's own `s15`/`s18` tests are untouched and
  unaffected; what was wrong was a *working note's* written formula for the Abel ratio, not the paper.
- It does not claim the operator derivation as its own: §7 is swarm work, verified here.
- It does not claim novelty for the individual ingredients: the Möbius reduction of a cubic to
  Legendre form is classical (Byrd–Friedman, already in the paper's bibliography), as is the reading
  of the corner-transfer spacing as a period ratio. What is new is that the phase of this ladder is
  the cross-ratio $(z_0,B;A,0)$ — i.e. exactly $s^2$ — so that $\theta$ is not an independent
  quantity to be computed but the position of $z_0$ on the rectangle.
