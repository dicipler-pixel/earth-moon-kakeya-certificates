# VOTKP v3.4A — full read notes and relations, 30 November 2026

Appended to `corpus_connections.md`. Marked throughout: **[V]** verified by me this session,
**[VOTKP]** the paper's own claim with its own check, **[SPEC]** my speculation, authorised as loose.

## 1. The single most important relation: the paper's own open problem

VOTKP §26.1 carries **Statement 26.1 (conditional)**: if the edge levels form a ladder
$\varepsilon_j=j\Delta+i\theta$ with $\Delta=2\pi K'/K$ and $\theta=\pi F(\arcsin s|k)/K$,
$s=uw/(w^2-v'^2)$, then the whole ladder crosses the rim at once, with $\theta=\pi/2$ exactly on
$\langle K\rangle=2$. It ends: **"the derivation of the ladder itself is open"**. And §29.1 lists as an
open question: **"Can the ladder of Statement 26.1 be derived?"**

That is precisely what was proved on 30 November and folded into the exit-line paper's §5.5
(Theorem 5.9: the third-kind differential $dJ=\frac u2\frac{z}{z-z_0}\omega$, residues $\pm\frac12$,
the period identity $\Phi b-\Psi\alpha=\pi\Phi-2\pi\,\mathrm{Ab}(z_0)$, hence $\varepsilon_j=j\Delta+i\theta$).
**So the exit-line work is the missing lemma for VOTKP §26.1**, and VOTKP's open list shrinks by one
entry. This is the spine of the paper to write.

## 2. The peel coordinate of the chain, per momentum — the bridge, with the algebra supplied

VOTKP §26.1 asserts, and checks to $10^{-59}$ at thirteen ratios, that the loop and the chain are one
matrix: it writes $\frac{u}{E}=\sinh\eta=\frac{\sqrt2\,\Gamma}{\sqrt{1-2\Gamma^2}}$ and
$K_h=1+\frac{u^2}{E^2}=K_W=\cosh^2\eta$. Inverting gives a closed formula VOTKP does not state:

$$\boxed{\ \Gamma(k)=\frac{u}{\sqrt2\,\lvert v+we^{ik}\rvert}\ }$$

because $1-2\Gamma^2=\dfrac{\lvert q\rvert^2-u^2}{\lvert q\rvert^2}=\dfrac{E^2}{\lvert q\rvert^2}$ with
$q=v+we^{ik}$, whence

$$\frac{1}{1-2\Gamma^2}=\frac{\lvert v+we^{ik}\rvert^2}{E^2}=1+\frac{u^2}{E^2}=K(k).$$

**[V]** checked on 2,000 random gapped points and random $k$: relative agreement $4.4\times10^{-15}$,
$|(1-2\Gamma^2)-E^2/|q|^2|=3.9\times10^{-16}$. So VOTKP's "the two are one matrix" has a one-line proof,
and the peel step of a chain parameter point is
$z=\frac{1+\Gamma}{1-\Gamma}$ at $\Gamma=u/(\sqrt2|v+we^{ik}|)$.

Level sets, which are the whole story:

| locus | condition | what happens |
|---|---|---|
| $\Gamma^2=\tfrac12$ | $u=\lvert v+we^{ik}\rvert$ | $E=0$: the exceptional point, the gap closes, $K=\infty$ |
| $\Gamma=\tfrac12$ | $u^2=\tfrac12\lvert q\rvert^2$, i.e. $u=E$ | $K=2$: **the exit line** |
| $\Gamma\to1$ | $u\ll\lvert q\rvert$ | $K\to2$ again from above; the rim |

**[V]** In the gapped region $u<w-v\le\lvert q\rvert$ for every $k$, so the wall is never reached
inside the band — which is exactly why the band is gapped. The wall is the boundary of the gapped
region, not a locus inside it.

## 3. Two $\Gamma$s, one wall — and why the atomic chart has no phase

VOTKP §8.1 is explicit: because every $z_k>1$, every atomic $\Gamma_k$ is on the **positive real
radius**, "so the atomic reflection chart has no phase". The exit ladder's $\Gamma_j=\tanh(\varepsilon_j/2)$
is complex, with $\Gamma_{-j}=-\overline{\Gamma_j}$ and $\operatorname{Im}\Gamma_j\ne0$ for every $j$.

**[SPEC]** So the periodic table is the $\theta=0$ slice of the chain's chart, and **the phase is the
non-Hermiticity**. That is a clean sentence for the paper, and it predicts something: whatever an atom's
"$\theta$" would be, it is the imaginary part of a complex ionisation ratio — a quantity nobody measures.
Worth stating as a limitation, not a claim.

## 4. VOTKP §25.1 is a complete dictionary between the wall and the Petermann factor

Proposition 25.1 (anatomy of the loop), for $W=B_iB_jB_i^{-1}B_j^{-1}$, $R=\Gamma^2$, $T=1-R$:

- $\operatorname{tr}W=2-4(R/T)^2$; a turn below the wall, one Jordan block at it, a run beyond.
- $\cos(\theta/2)=1-2(R/T)^2$, centre of turn at $\rho^2=(1-s)/(1+s)$, $s=\sqrt{1-2\Gamma^2}$.
- **obliqueness $K=\dfrac{1}{1-2\Gamma^2}=\dfrac{1}{T-R}=\cosh^2\eta$** below the wall;
  $K=\dfrac{2\Gamma^2}{2\Gamma^2-1}$ above it; and $K=1/\sin^2(\alpha/2)$ on both sides.
- $\cos^2(\alpha/2)=2\Gamma^2$ below, $1/(2\Gamma^2)$ above.

The paper's own scale table, which is the most useful single page in the corpus:

| step $z$ | $\Gamma^2$ | turn per pass | $K$ | landmark |
|---|---|---|---|---|
| 3 | 1/4 | 77.88° | **2** | $\rho=\sqrt2-1$; $\rho\oplus\rho=1/\sqrt2$ |
| 5 | 4/9 | 212.52° | 9 | $\rho^2=1/2$, point $(3,2,2,0)$, distance $\ln(3+2\sqrt2)$ |
| $3+2\sqrt2$ | 1/2 | full turn | $\infty$ | one Jordan block: **the wall** |
| 7 | 9/16 | none, run | 9 | $\cosh(\lambda/4)=9/7$ |

**[V]** Two consequences worth their own line. (i) $K=2$ occurs at **two** places: $\Gamma^2=1/4$
($z=3$) below the wall and $\Gamma\to1$ (the rim) above it — the exit value of the Petermann factor is
attained on both sides of the lock. (ii) The mirror $\Gamma\Gamma'=1/2\iff PP'=1$ pairs steps across
the wall, and the paper's example is exact: $\Gamma(5)=2/3$, $\Gamma(7)=3/4$, product $1/2$. The wall
is the fixed set of that mirror, since $\Gamma^2=1/2$ pairs with itself.

## 5. What VOTKP already contains of the exit-line paper

- §22.5 states the weight-between bounds verbatim — $0\le X_A\le F_A\le\frac14 I$,
  $\operatorname{Tr}X_A=\|B\|_F^2$, $4\operatorname{Tr}X_A\le I_G$, Lean `MatterGas/Boundary.lean`,
  64 cases least margin $9.1\times10^{-6}$ — and adds the sentence the exit paper is built on: for an
  oblique idempotent the defect is $BE$ and not $BB^\dagger$.
- §26.1 carries the Petermann line, $\langle K\rangle=1+\gamma^2$ with $\gamma=u/\sqrt{E(0)E(\pi)}$
  (worst error $2.8\times10^{-14}$ on 20,000 parameters), the continued endpoint
  $\tau_{\text{end}}=2i\arctan\gamma$, $\Gamma_{\text{end}}=i\gamma$, and the rim crossing at $\gamma=1$.
- §26.2 gives the rim a **Lean-checked application**: for a nucleus unbound by $s$ with next separation
  energy $S_{\text{next}}$, $z=-S_{\text{next}}/s$ and $\lvert\Gamma\rvert-1=2s/(S_{\text{next}}-s)$,
  giving 1.074, 1.220, 1.025 for $^5$He, $^5$Li, $^8$Be [Lean `rim_distance`, `outside_rim`,
  `cayley_pole`]. Only $z=-1$ is the pole.
- §22.5 also carries the "two books": $E_-=\frac18\|[H,H^*]\|_F^2$, $E_+=\frac18\|H^2-H^{*2}\|_F^2$, and
  on a holonomy eigenvalue the books are $\lvert1-\lambda\rvert^2$ and $\lvert1+\lambda\rvert^2$ with
  **sum 4**. That object is atlas B2 (*normality is exactly commutation*) and is the same commutator
  defect as the Directional Transport $K$.

## 6. Ideas for the paper — loose, marked as such

**[SPEC] (a) One chart, five circles, five degenerations.** Write the paper as: $\Gamma=\tanh(\tau/2)$
is the only chart in the corpus, and each distinguished $\Gamma^2$ is where a *different* structure
degenerates:
$\Gamma^2=1$ the pole / binding threshold ($z=-1$; Lean-checked on nuclei);
$\Gamma^2=\frac12$ the loop locks (Jordan block) = the exceptional point of the chain;
$\Gamma^2=\frac14$ the exit line $K=2$ (below the wall);
$\Gamma^2=\frac1n$ integrality (Plato: $n=2,3,5$) ;
$\Gamma^2=1/(1+\sin\gamma)$ the crystal arm angle. That is a genuine unifying frame, and every one of
the five has a proof or a Lean check attached somewhere in the corpus.

**[SPEC] (b) The mirror test.** $\Gamma\Gamma'=\frac12$ pairs steps. The peel table's eight outside-wall
steps should each have a partner. **Testable now**: take each of the eight (Li, Be, B, C, Na, K, Rb, Cs
first core openings) and look for the ionisation step in the same element whose $\Gamma$ is
$1/(2\Gamma)$. If a partner exists systematically, the wall is a symmetry of the ladder, not just a
threshold, and that is a paper result. If it does not, the eight are isolated and the wall is a boundary
only. Cheap to compute, decisive either way.

**[SPEC] (c) The second crossing.** $K=2$ at $\Gamma^2=1/4$ and again at the rim. So a chain whose
parameter is pushed past the wall should meet $K=2$ twice. §25.1(d) already has the run dynamics
($w\mapsto e^{-\lambda}w$, $\cosh(\lambda/4)=R/T$) to describe the second. Predicts: a second exit,
of a different character, beyond the exceptional point. Worth a numerical hunt — this is the kind of
"try shit" that either produces a figure or a null.

**[SPEC] (d) $\theta$ as the atom's missing phase.** The table is the $\theta=0$ slice. The ladder
supplies the deformation. A paper section "what the phase would mean for an atom" is honest if it stays
a statement about the chart and does not invent a measurement.

**[SPEC] (e) The finite completeness result.** The Face Lab's adapted 34-face solid has 0% excess on all
12,178 gap vectors — i.e. for five-mark interval rulers, **the set of walls is exactly the face normals
of one polytope**. That is the only place in the corpus where the walls are provably complete rather
than sampled. If the paper wants a theorem with no sampling in it, that is the one.

## 7. What I have not read

§§1–5, 7, 9–10, 12, 14, 16–18, 20–21, 24, 27–28, 30–31, 33–37, 39 and Appendices A–G. I read the map,
every heading above, and in full: the abstract, §8.1, §22.5, §25.1, §26.1, §26.2, §29.1. That is roughly
a fifth of 76,585 words. Anything I have said about the rest rests on its heading, not its content.

---

# 8. The periodic table, read in full (30 Nov) — and three corrections to my own notes

I had read this table's *views* (the Walls page summary) but not its **Theorems** section, which is at
the end and which contains four proved theorems with full proofs. That changes three things I had
written above. Corrections first, in the order of how wrong they were.

## Correction 1 — the wall and the rim are NOT in one pencil  [m5, and it is mine to own]

I wrote, twice, that "the peel's wall and the exit paper's rim are two circles in one pencil". That is
false. The ladder's arcs $\Gamma(x,\theta)=\tanh((x+i\theta)/2)$ run on circles **through the base
points $\pm1$**; that pencil contains the rim, as its $\theta=\pi/2$ member (centre $0$, radius 1),
and does **not** contain the wall $\Gamma^2=\tfrac12$, which is a circle **centred at $0$**. Rim and
wall are related only as two members of the separate concentric family of radius $\sqrt q$.

The honest relation is: **one chart, one pencil, and the dictionary between rim and wall is radial
(equal $|\Gamma|$), not circular.** Weaker, and true.

## Correction 2 — the arm-angle wall was already a theorem of the table

I framed T3 as though the arm-angle wall's ladder counterpart were open. The table's **Theorem 1**
proves, for two steps of the same ratio $z=e^\eta$ on arms at angle $\gamma$,

$$\operatorname{tr}(ABA^{-1}B^{-1})=2-4\sinh^4(\eta/2)\sin^2\gamma=2-4\,(R/T)^2\sin^2\gamma,$$

by the Fricke identity, checked on 2,000 random pairs to $4\times10^{-15}$. **Corollary 1.2** then gives
the wall at $\sinh^2(\eta/2)\sin\gamma=1$, i.e. $\Gamma^2=1/(1+\sin\gamma)$ — and reads the three
regimes correctly: below the wall a turn, on it a **parabolic slide**, beyond it a hyperbolic step with
the arms no longer closing. I verified both the trace formula and the equivalence
$\Gamma^2=1/(1+\sin\gamma)\iff (R/T)\sin\gamma=1$.

So what the swarm added on T3 is **not** the wall but the ladder-side dictionary: existence of a phase
putting a rung on that wall is $C\le 1+2/s$, with $\theta=\arccos\!\big(sC/(s+2)\big)$, and the result
that for $0<\theta<\pi$ no rung lies on a *positive real* peel wall at all, because
$\operatorname{Im}\Gamma=\sin\theta/(C+\cos\theta)>0$ forces $\theta=0$. That is new; the wall is not.

## Correction 3 — the "Plato's road" ambiguity is not an ambiguity in the theorems

I told a swarm member their finding was an erratum to the table. It is not. The table's **Theorem 3**
says "is an algebraic **unit** exactly when $n$ is 2, 3 or 5", proves it by noting that
$z+1/z=2+4/(n-1)$ is **rational** and that a rational algebraic integer is a whole number, so the
condition is $n-1\mid4$. That proof is correct as written. What holds for $n=4$ and $n=9$ as well is
the weaker property *algebraic integrality* of $z$ (there $z=3$ and $z=2$, rational integers whose
reciprocals are not integral, so neither is a unit). The table's box uses the colloquial word "whole"
once in the summary line; the theorem governs, and the theorem is right.

**Verdict: a terminology note, not an erratum.** Recorded so that neither I nor a member repeats the
stronger claim. The numbers $3+2\sqrt2$, $2+\sqrt3$, $\varphi^2$ stand.

## The rest of what the table actually proves, which I had not credited

- **Theorem 2 (unit at any wall)**: $z+1/z=2+4/\sin\gamma$; $z$ is a unit iff $4/\sin\gamma$ is an
  algebraic integer. Platonic arms give $4$, $3\sqrt2$, $2\sqrt5$, $6$ — all integral, so all five
  walls are units. Controls: $\sin\gamma=3/4$ not a unit, $\sin\gamma=\tfrac12$ a unit.
- **Theorem 4 (two and three steps decide every window)**: every $w\ge2$ is a sum of 2s and 3s, and a
  window's mean log ratio is the step-weighted average of its pieces, so the largest mean over all
  windows is attained at $w=2$ or $w=3$. Consequence: the archive's largest are 4.76566745 (lithium)
  and 3.15005083 (boron), both below the wall — "a single step can cross the wall, and eight do, but
  no stretch of the ladder does on average."
- **The anion rung is a chemistry dictionary, not a coincidence**: $\Gamma_0=(IE-EA)/(IE+EA)=\eta/\chi$
  with $\eta$ Pearson hardness and $\chi$ Mulliken electronegativity; Parr's $\omega=\chi^2/2\eta$ gives
  $\omega/\eta=1/(2\Gamma_0^2)$, so the wall $\Gamma_0^2=\tfrac12$ **is** $\omega=\eta$, and
  $\Delta N_{\max}=\chi/\eta=\sqrt2$ there. Empirically the wall is bracketed by **silver (5.8079)
  inside and silicon (5.8665) outside**: every cut between them sorts all 65 rungs the same way.
- **The tree.** The edge of the tree is a step of ratio 5, $\Gamma=2/3$, $\Gamma^2=4/9$ — below the
  wall — and the table states "**the wall of the table and the turning line of the tree are one
  line**". The $p+1$ arms for $p=2,5,7,11$ are 3, 6, 8, 12 and are exactly the neighbour lines of the
  cubic lattices (90°; 70.53°/109.47°; 60°/90°/120°), with a control $p=13$ giving 6 arms of 14 as
  predicted beforehand. The table is honest that this is "a counting fact about small numbers, not a
  law for every $p$" — $p$ minus the largest square below it is 1, 3, 2 for $p=5,7,11$, the first three
  cubic shells.
- **Hyperbolic honeycombs, and a fired kill line.** For a compact regular honeycomb with faces at
  height $h$, the step across a face is $z=(1+h)/(1-h)$, so $h$ *is* the peel coordinate $\Gamma$ of the
  join. Values: $\{4,3,5\}$ cube $\sqrt5-2$, $z=2.890054$; $\{5,3,4\}$ dodecahedron $1/\sqrt5$,
  $5.037559$; $\{5,3,5\}$ dodecahedron $8/\sqrt5-3$, $7.335819$; $\{3,5,3\}$ icosahedron
  $2\sqrt5/3-1$, $5.677983$; each an algebraic unit of degree 4. **And then the kill line fires:
  measured ladders do not pile up at any of these steps** (5,737 steps counted). That is the single
  most useful negative in the table.
- **The moment ladder** $S(k)=\sum f_m\Delta_m^k$, $Q=\tfrac12S(-3)$: hydrogen rungs $4/3,2/3,1,2,9/2,
  43/4,319/12,9673/144,297541/1728$, and $Q=43/8$ exactly. Plain light reads only even rungs, so it can
  go silent at its tune-out while $Q$ stays finite; rubidium-87's plain and handed parts cancel at
  785.1535 nm against a measured 785.1522(3).
- **What one site shares**: $\sum_{j\ne i}\lVert P_{ij}\rVert^2=\operatorname{Tr}(C_i-C_i^2)$, the
  variance of the electron count; a half-filled chain puts exactly $8/\pi^2=0.8106$ of it on the
  nearest shell, Rb (metal) 0.478, solid Kr (insulator) 0.991. That is the same object as the exit
  paper's $X_A=C_{AB}C_{BA}$ at a single site — $\operatorname{Tr}(C_i-C_i^2)$ is the diagonal case of
  $\operatorname{Tr}X_A\le\operatorname{Tr}F_A$.
- **Last two electrons**: $S=(h-b)/Z$, $\sigma=Z-\sqrt{2b}$, with $Z(S-\sigma)=(h-Z^2/2)-\sigma^2/2$
  exactly; without relativity $S$ stays below $5/8$ and $\sigma$ above it, and the Dirac term
  $\alpha^2Z^4/8$ puts the crossing at $Z^*=(4\sigma^2/\alpha^2)^{1/4}=13.0$.

## What this does to the paper plan

The earlier idea list stands, with two adjustments. (a) The "one chart, five circles" frame is now
**supported by four proved theorems of yours**, so it is a synthesis, not a proposal — that is much
stronger than I thought when I wrote §6. (b) The mirror test $\Gamma\Gamma'=\tfrac12$ is still
untested and still cheap, and it is now the *only* item on my list that neither of us has done.

The one line I would put on the first page: **the wall is where the loop stops turning (§25.1,
Theorem 1, Corollary 1.2), where a step stops being a unit (Theorem 2), where $n-1$ stops dividing 4
(Theorem 3), and where the chain's gap closes; and the rim is where the ladder crosses at once.** Four
degenerations, one circle each, one chart.

---

# 9. Two of the guesses closed (30 November, late)

§6(b) and §6(c) are now settled; neither gives a paper result. Record: `paper/exit_line/notes/mirror_test.md` and
`mirror_test.py` (moved into the paper they serve).

- **(b) The mirror test is negative, and structurally so.** The map $z\mapsto(3z-1)/(z-3)$ is an
  involution whose fixed set is *exactly* the wall $z=3\pm2\sqrt2$. In the §25.1 dictionary
  ($x=\Gamma^2$, $x'=1/(4x)$) it exchanges the two branches at fixed $K$ and fixed $\alpha$ — it
  is the identity of the two branches, not a symmetry the ladder has to obey. Empirically: none of
  the eight outside-wall steps has a partner in its own element (closest miss 8.4%, against ratios
  quoted to $10^{-6}$). The apparent near-hit on the helium strand (C, N: product 0.5014) is the
  trivial consequence of two ratios bracketing the wall by 4%, and is recorded as a trap.
- **(c) The second $K=2$ is the rim.** $K=2$ at $\Gamma^2=\tfrac14$ (the exit line, $z=3$) and at
  $\Gamma^2=1$ ($z\to\infty$, the rim); those two are mirror images of each other, so the "second
  crossing" is the same point of the dictionary seen from the other branch, not a second event to
  hunt numerically.
