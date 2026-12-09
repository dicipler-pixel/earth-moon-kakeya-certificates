# How the corpus connects — reading notes, 30 November 2026

## What I actually read

Read in full: `Face_Lab_Ordered_Light_v1.html`, `Sidon_Face_Lab (1)-2.html`, `Shape Ball … v2 standalone`,
`Ramanujan's Gamma Fractions …`, `Neutrinos v5.1 Two-Agent Full Review`, the peel table's lede and
its Walls / Runs / Predicted / Anion sections, the atlas's stratum scheme and its bridge index, and
the exit-line paper (which is my own working text).

Read by extraction and grep only: `VOTKP v3.4A` (481,874 chars of text after stripping 9.2 MB of
embedded fonts) and `Gravity & Light notebook 02` (514,760 chars). I read their openings, their
section 6/8 headings, and the passages named below. **I have not read either end to end** and will
not claim to have. The three `Thanksgiving_Fourier_Package`, `Shape Ball` and `One_Tree_Every_Shape`
zips I listed but did not examine.

## The one object everything is a slice of

Every document in this corpus uses the same chart, and none of them says so:

$$\Gamma=\frac{z-1}{z+1}=\tanh\frac{\tau}{2},\qquad \tau=\log z .$$

| Document | what $z$ is | what $\Gamma$ is |
|---|---|---|
| Peel table v2.6 | $z=\mathrm{IE}_{k+1}/\mathrm{IE}_k$ | the peel / Smith coordinate |
| Shape Ball v2 | $z=$ gap after ÷ gap before, at a prime or a ruler mark | radius of one event on the ball |
| Ramanujan faces | the fraction's own term ratio | face $n$ has $\Gamma=x/\sqrt{x^2+(2n-1)^2}$ exactly |
| Exit line | $e^{\varepsilon_j}$, $\varepsilon_j=j\Delta+i\theta$ | $\Gamma_j=\tanh(\varepsilon_j/2)=1-2\nu_j$ |
| VOTKP | the peel step of an atom or a knot | Theorem 8.1: peel shape is a Smith coordinate |
| Atlas | — | the whole L3 stratum is this circle |

## The wall is a *family*, and one of them is now identified

The corpus has **four** distinguished circles in that one disk, and until today they were treated as
unrelated constants:

- $|\Gamma|=1$ — the rim. Exit line: every ladder level crosses it at once, exactly on the Petermann
  line $(w^2-v^2)^2=2u^2(w^2+v^2)$. Also atlas **B35**, "phase crosses what amplitude cannot".
- $\Gamma^2=\tfrac12$ — the twin wall, $z=3+2\sqrt2=5.828427$. Peel table (eight of 3,570 steps
  outside it, each a first noble-gas-core opening), Shape Ball ("inside is ground, outside is light"),
  Ramanujan (Brouncker's first face at $x=1$ sits on it exactly).
- $\Gamma^2=\tfrac1n$ — Plato's road, $z+1/z=2+4/(n-1)$, whole exactly for $n=2,3,5$:
  $3+2\sqrt2$, $2+\sqrt3$, $\varphi^2$.
- $\Gamma^2=1/(1+\sin\gamma)$ — the arm-angle wall, $z+1/z=2+4/\sin\gamma$; $\gamma=90^\circ$ gives
  the twin wall back, tetrahedron/cube $109.47^\circ$ gives $6.078116$, icosahedron $63.43^\circ$
  gives $6.313752$, dodecahedron $41.81^\circ$ gives $4+\sqrt{15}$.

**The identification (mine, checked by hand, now with a swarm on it).** For $\varepsilon=x+i\theta$,

$$\bigl|\tanh\tfrac{\varepsilon}{2}\bigr|^2=\frac{\cosh x-\cos\theta}{\cosh x+\cos\theta},$$

so the half-power circle meets the exit ladder exactly where $\cosh(j\Delta)=3\cos\theta$. At
$\theta=0$ that is $\cosh\tau=3$, i.e. $z+1/z=6$, $z=3+2\sqrt2$: **the twin wall is the $\theta=0$
slice of the exit ladder's half-power circle.** Likewise $\Gamma^2=1/n$ is
$\cosh(j\Delta)=(n+1)/(n-1)$ at $\theta=0$, which reproduces Plato's road from the ladder's
arithmetic rather than from the peel table's. So the peel's wall and the exit paper's rim are two
circles in one pencil, and $\theta$ (equivalently the distance from the Petermann line) is the knob.

## The connective tissue is the atlas, and it already has a stratum for this

`Operator-First Atlas v4 continuous`: 8 strata, 207 bridges, each carrying route, grade, figure,
worked example. The strata are

`L0 Calibration · L1 Subspace · L2 Spectrum · L3 Wall · L4 Census · L5 Memory · L6 Volume · L7 Realizations`

**L3 "Wall" is a stratum in its own right**, and 25 of the bridges touch it. The ones that matter to
the rest of this corpus:

| bridge | grade | statement | where else it appears |
|---|---|---|---|
| B2 L2→L2 | theorem | Normality is exactly commutation | Directional Transport's $[S,K]=0$ criterion |
| B3 L2→L3 | measured | Rigidity diverges as the fourth power | Directional Transport's $\sigma_{\min}\sim\cos^2\vartheta$, $R\sim\cos^{-4}\vartheta$ |
| B19 L3→L2 | theorem | The wall stiffens as fast as it is stressed | same fourth power, other direction |
| B35 L3→L5 | measured | Phase crosses what amplitude cannot | the exit-line rim crossing |
| B36 L3→L3 | theorem | One fold, read three ways | the peel's loop $2-4(R/T)^2$ |
| B39 L3→L7 | theorem | Past the critical angle nothing gets through | the Face Lab's $\Gamma$ with $\mathrm{Im}\,c_t\ge0$ |
| B100 L7→L3 | theorem | The echo crosses a circle, not a radius cutoff | why the peel wall is a circle and not a threshold |

I read the atlas's index of 103 entries, not its 207 card bodies; the grades above are the index's,
and the atlas's own header counts 149 theorem / 34 measured / 6 derived / 10 conjecture / 8 reading.

## Two mechanisms the peel wall does *not* explain, and one that is genuinely new

- **Shape Ball** puts *primes and Sidon-ruler marks* on the same ball with $z=$ gap-after ÷ gap-before.
  Its own mechanism is different in kind: "checker clocks" — every open slot of 30 inside a gap is
  shut by its least prime factor $q$, a clock of period $q$ on which the prime sits at phase $p\bmod q$,
  and the gap after a prime is where all clocks strike before one slot is left unstruck. That is a
  sieve statement wearing the chart, not a spectral one.
- **Face Lab / Sidon Face Lab** is the geometric converse: a five-mark interval ruler, walls = two
  interval sums colliding, and the exact distance to a wall in gap coordinates at fixed span. The
  adapted 34-face solid has **0% excess** on every one of 12,178 gap vectors, against 4.98% for the
  icosahedron and 14.89% for the tetrahedron. That is the cleanest statement in the corpus about
  *which* directions are walls: the wall normals are exactly the face normals of that solid.
- **Ramanujan**: face $n$ of a gamma fraction has $\Gamma=x/\sqrt{x^2+(2n-1)^2}$ exactly, and
  Brouncker at $x=1$ puts its first face on $\Gamma^2=\tfrac12$. So the wall appears inside a
  continued fraction as an exact algebraic coincidence, not an empirical one.

## Where the pieces do *not* meet

1. The peel table counts steps **outside** $\Gamma^2=\tfrac12$; the exit line counts levels **inside**
   $|\Gamma|=1$. These are different sides of different circles. The dictionary above relates the two
   circles, not the two counts.
2. Shape Ball's $|\Gamma|$ is a per-event ratio; the exit line's is a per-level eigenvalue. Same chart,
   different statistics — nothing in the corpus takes a mean over one and compares it to the other.
3. **Dynamics is missing everywhere.** Every document is a static picture of where points sit. The one
   thing not yet written down is the map that sends one point to the next — which is what "measure,
   map, new point, measure, map" asks for, and what swarm `smx3bzwvk` T4 is now testing. My prior:
   ladder steps are hyperbolic translations, translations commute, so the peel's two-perpendicular-step
   loop closes exactly with trace 2 and the analogy dies there. That would be worth knowing precisely.
4. **VOTKP and Gravity & Light I have skimmed.** VOTKP's §8 (peel shape, depth ladder, ridge census,
   the step as a shell wall plus a screening step) is plainly the periodic table's engine and I have
   not verified any of it. Gravity & Light's central sentence — "the most useful common object is a
   specified operator together with a specified probe; a scalar eigenvalue record discards directional
   information" — is the same thesis as the Directional Transport note's projector argument, and I have
   not checked its "joint derivation" section at all.

## Verdict on the user's instinct

"Weirdly closely related in spirit" understates it. The peel table, the Shape Ball, the Ramanujan faces
and the exit ladder are **four instantiations of one chart**, and the atlas's L3 is the stratum that
was built to hold exactly that. What was missing is the arithmetic tying the peel's wall to the exit
paper's rim, and that is now a two-line computation with a proof obligation attached.
