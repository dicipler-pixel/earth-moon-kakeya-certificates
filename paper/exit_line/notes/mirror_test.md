# The mirror test: $\Gamma\Gamma'=\tfrac12$ against the peel archive

30 November 2026. Script: `paper/exit_line/notes/mirror_test.py`, beside this note. Data: the deposited peel table v1.1
(Zenodo `24432624`), whose HTML carries the full JSON — 85 elements, 3,570 steps, and the
$\Gamma^2$ of each step. **The Z ≤ 85 restriction travels with every count below**: the table
itself notes that over all 118 elements the step count is 5,714, not 3,570.

This was the last untested item on the VOTKP list (`votkp_relations.md` §6(b)). Result:
**decisive negative, and the negative is structural, not chemical.**

## 1. The algebra, exactly (sympy, `algebra()` in the script)

With $\Gamma(z)=(z-1)/(z+1)$ and $z=e^{\eta}$ the ratio of two successive removal energies,

$$\Gamma(z)\,\Gamma(z')=\tfrac12 \iff z'=\frac{3z-1}{z-3}.$$

- The map is an **involution**: $(3z'-1)/(z'-3)=z$ identically.
- Its fixed points are $z=3\pm2\sqrt2$ **exactly** — that is the wall, $\Gamma^2=\tfrac12$.
- So on step ratios the mirror is the order-two Möbius map with the wall as its fixed set,
  i.e. the wall is the mirror line and nothing else is.

## 2. What that map is in the corpus's own dictionary

VOTKP §25.1 gives $K=\dfrac{1}{1-2\Gamma^2}$ and $\cos^2(\alpha/2)=2\Gamma^2$ below the wall,
and $K=\dfrac{2\Gamma^2}{2\Gamma^2-1}$, $\cos^2(\alpha/2)=\dfrac{1}{2\Gamma^2}$ above it. Put
$x=\Gamma^2$ and $x'=1/(4x)$. Then, identically,

$$K_{\text{above}}(x')=K_{\text{below}}(x),\qquad \cos^2(\alpha'/2)=\cos^2(\alpha/2).$$

So **the mirror exchanges the two branches of §25.1 at fixed Petermann factor and fixed
obliqueness angle**: it takes a *turning* step to a *running* step with the same $K$. It is not a
symmetry of the ladder. The ladder's own symmetries are the translation
$\varepsilon\mapsto\varepsilon+\Delta$ (a scaling $z\mapsto e^{\Delta}z$) and the reflection
$\varepsilon\mapsto-\bar\varepsilon$ ($z\mapsto1/z$, $\Gamma\mapsto-\bar\Gamma$). The mirror is
odd, $m(1/z)=1/m(z)$, so it commutes with the reflection; it does **not** commute with the
translation ($m(e^{\Delta}z)\ne e^{\Delta}m(z)$, checked for $\Delta=0.4,1,2$ at three ratios),
so it cannot be a symmetry of the rung spacing, only of the ratio inversion.

Two exact consequences, both of which close open items on the earlier list:

- $K=2$ sits at $x=\tfrac14$ (the exit line: $z=3$, $\Gamma=\tfrac12$) **and** at $x=1$
  ($z\to\infty$, the rim). These two are the mirror images of each other. So there is no separate
  "second $K=2$ crossing" to hunt beyond the exceptional point: the second one is the rim, and
  the mirror proves it is the same point of the dictionary, not a second event.
- $\Gamma=\tfrac1{\sqrt2}$ (the wall) is the mirror's fixed point, so it pairs only with itself;
  the wall is $K=\infty$ on both branches.

## 3. The test the handover asked for

For each of the eight outside-wall steps, the required partner ratio $z'=(3z-1)/(z-3)$ lies in
$(3,\,3+2\sqrt2)$; the partner must be a step *inside* the wall with the same $K$.

| element | $z$ | $\Gamma$ | $\Gamma^2$ | $K$ (run branch) | required $z'$ | required $\Gamma'$ | nearest step in the same element | miss |
|---|---|---|---|---|---|---|---|---|
| Li | 14.02895 | 0.86692 | 0.7515564 | 2.988 | 3.72536 | 0.57675 | k=2, $z$=1.61891 | −56.5% |
| Be | 8.450658 | 0.78837 | 0.6215344 | 5.114 | 4.46771 | 0.63422 | k=1, $z$=1.95342 | −56.3% |
| B | 6.838132 | 0.74484 | 0.5547824 | 10.127 | 5.08435 | 0.67129 | k=1, $z$=3.03143 | −40.4% |
| C | 6.079534 | 0.71750 | 0.5147998 | 34.784 | 5.59780 | 0.69687 | k=1, $z$=2.16541 | −61.3% |
| Na | 9.201333 | 0.80395 | 0.6463311 | 4.417 | 4.29005 | 0.62193 | k=9, $z$=4.88601 | +13.9% |
| K | 7.285752 | 0.75862 | 0.5755070 | 7.622 | 4.86665 | 0.65909 | k=17, $z$=4.45686 | −8.4% |
| Rb | 6.533087 | 0.73450 | 0.5394970 | 13.659 | 5.26431 | 0.68073 | k=35, $z$=4.20162 | −20.2% |
| Cs | 5.947101 | 0.71211 | 0.5071008 | 71.415 | 5.71453 | 0.70214 | k=53, $z$=4.10050 | −28.2% |

**No partner exists in the element's own ladder.** The closest miss is K's, 8.4%; the widest is
61.3%. The archived ratios are quoted to about $10^{-6}$ (e.g. 122.4544 eV), so every miss is
four to six orders of magnitude beyond the data's precision. Note also how close Cs sits to the
wall: $K=71.4$, a run just outside it (the loop trace is $2-4(R/T)^2=-2.23$, just below $-2$).

Three other readings of "partner", all negative:

- **Any pair of steps in the same element** (not tied to the opening): the closest among
  all same-element pairs in the archive is K's own k=1 with k=17, product 0.480578 —
  off by $1.9\times10^{-2}$.
- **Anion rung against the opening**, in the same element: $\Gamma_0\Gamma_{\text{op}}$ runs
  0.558 (Cs) to 0.696 (B); Be has no scored affinity.
- **Along a strand** (same noble-gas core, one element on): 0.40 (Cs→Ba) to 0.68 (Li→Be).

## 4. The trap, recorded so nobody chases it

The helium strand crosses the wall between carbon (6.07953) and nitrogen (5.63966), and
$\Gamma_C\Gamma_N=0.5014$ — 0.28% from $\tfrac12$, which looks like a hit. It is not. Any two
steps that straddle the wall closely have a product close to $\Gamma_{\text{wall}}^2=\tfrac12$;
both ratios here are within 4.3% of $3+2\sqrt2$. The mirror condition is an *exact* pair at fixed
$K$, and near the wall it degenerates into "both are near the wall". A pairing claimed from such
a bracket would be a restatement of the crossing, not a partner.

## 5. Verdict, and what it settles

**The wall is a threshold, not a symmetry of the measured ladders.** The eight outside-wall steps
are isolated: no element carries a step at the same obliqueness on the other side. And that is
what the algebra says it must be — the mirror is the branch exchange of the corpus's own §25.1
dictionary, so a pairing would have been a coincidence of one element's spectrum, not a structure
of the chart.

Consequences:

1. **Kill the lead.** `votkp_relations.md` §6(b) is closed: no paper result here, and no
   "symmetry of the ladder" to claim. The honest sentence for any paper is the negative one —
   the wall is where the loop stops turning, and the eight steps that sit beyond it are single
   steps, unpaired.
2. **Item (c) of the same list is closed analytically**: the second $K=2$ is $\Gamma=1$, the rim,
   and it is the mirror image of the exit line at $\Gamma=\tfrac12$. No numerical hunt needed.
3. One sentence is worth keeping for the synthesis paper: *the mirror $\Gamma\Gamma'=\tfrac12$
   is exact, and it is the identity of the two branches of the dictionary at fixed $K$ and fixed
   $\alpha$ — not a symmetry the data has to obey.* That is a cleaner statement than the
   speculative "pairs steps" reading it replaces.
