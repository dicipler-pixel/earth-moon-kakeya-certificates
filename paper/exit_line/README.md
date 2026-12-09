# The Weight Between and the Exit Line — code and proofs (v6)

Jeromie Beasley, 4 November 2026; revised 1 December 2026.

This archive holds everything behind the numbers and the machine-checked steps of the paper
*The Weight Between and the Exit Line*. The paper itself (PDF) accompanies this archive and is
deposited beside it when the archive is released; UPLOAD_STEPS.txt gives those steps. This
archive carries no HTML edition; the PDF is the deliverable.

**What is new in v6.** A referee read of v5 found two defects, and the consolidation was added.
(1) Equation (3) was missing the $(d\xi)^2$ in the numerator; it is restored. (2) Lemma 5.8 now
defines $\psi_\lambda$, the half-chain vector whose Fourier kernel is $F_\lambda$, which v5 used
without definition. (3) Section 5.6 now names the two steps that were asserted without proof in the
first version of the argument. (4) A new Section 5.7 states what the derivation closes and what it
does not: it answers Statement 26.1 of the companion VOTKP manuscript, and the question in that
manuscript's Section 29.1, for the cut-edge family; it does not identify those levels with a measured
peel ladder, and it does not claim completeness. (5) The same section records that the branch-exchange
identity $\Gamma\Gamma'=\tfrac12$ is a relation in the chart (VOTKP Section 25.1) and is *not*
realised by the measured peel archive: of 3,570 steps to $Z=85$, the eight outside the wall have no
partner in their own element, closest miss 8.4 per cent. (6) A bibliography entry for the VOTKP
manuscript, recording that the deposited version 2.9 contains neither the exit line nor the Petermann
factor, so the citations are to version 3.4A.

**What was new in v5.** The paper's one open step is closed. §5.6 now derives the entanglement
ladder from $T_R$: the Schwarz--Christoffel rectangle of the hidden-band curve (Lemma 5.5), the
biorthogonal Bloch mode (5.6), its endpoint quantisation (5.7), the half-chain Cauchy sum giving the
level of $C_R$ (5.8), and the third-kind period identity that fixes the phase as the Abel image of
$z_0=-v/w$ (Theorem 5.9). `scripts/s19_period_identity.py` evaluates the five period quantities by
direct quadrature at six gapped points and checks the identity in both forms. `notes/exit_ladder/`
holds the working note behind §5.6 with every identity and number, including a check script that
independent code reproduces. No statement about the ladder now rests on a numerical agreement; the
finite-block census exit remains a numerical result, with the controls the status table records.
The remaining scope statement — the argument covers the cut-edge family, not the whole spectrum of
$T_R$ — is carried in the paper's scope subsection.

## Layout

| Folder | What it holds |
| :--- | :--- |
| `paper/` | LaTeX source of the paper (`weight_between_exit_line_v4.tex`; `v4/literate.tex` is a listings helper it inputs). Compile from `paper/` with `pdflatex` twice. |
| `scripts/` | The Python scripts quoted in the paper. Run each from inside `scripts/`; they write to `../outputs/` and `../figures/`. |
| `external/gpt_formal_20261103/review/` | The imported endpoint-filter audit `incoming_exit_filter.py` with its protocol file, prepared with OpenAI tools and kept as imported. Run it from inside that folder. |
| `outputs/` | The printed results of the scripts from the reference run quoted in the paper. |
| `figures/` | Figure `fig09_exit_ladder_v2` (PNG and PDF) used by the paper, made by `scripts/fig09_exit_ladder_v2.py`; `fig09_exit_ladder` is the earlier figure, made by `scripts/fig09_exit_ladder.py`. |
| `lean/votkp/` | The author's Lean file `VOTKP/MatterDisk.lean` (Lean 4 v4.34.1, Mathlib v4.34.1). Build with `lake build` inside `lean/votkp/`. |
| `notes/mirror_test.py`, `notes/mirror_test.md`, `notes/peel_v1_1.json` | The branch-exchange test and the peel data it runs on. The data file is the element table of the deposited peel table v1.1 (doi:10.5281/zenodo.24432624), extracted verbatim from its embedded JSON, elements to $Z=85$ only; `python3 notes/mirror_test.py` runs from the package root and needs nothing outside it. |
| `notes/exit_ladder/` | The working note behind §5.6 (`abel_step.md`, `.tex`, `.pdf`) with `abel_step_checks.py` (the exact algebraic proof, plus a 200-point sweep), `tR_spectrum.py` (independent diagonalisation of $T_R$ and the four-point check of $\lambda_j=j\tau+i\eta$), `ladder_check.py`, `structure_probe.py` (a recorded dead end) and `tail_probe.py`. |
| `lean/formal_suite/` | The imported formal suite `MatterGas` (matrix-block theorems for the weight between), prepared with OpenAI tools for the formal development of *Matter, Then On Down* and kept as imported. Build with `lake build` inside `lean/formal_suite/`. Its `formalization_status.md` refers to audit files that are not in this archive; see `lean/formal_suite/AUDIT_ARTIFACTS_NOT_INCLUDED.md`. |

## Running the scripts

Python 3 with `numpy`, `scipy`, `mpmath`, `sympy` and `matplotlib`.

| Script | What it checks | Run time |
| :--- | :--- | :--- |
| `s15_exit_ladder_v2.py` | Eigenvector residual of `C_R` on the selected edge eigenvectors of `T_R` (600 levels, three per point, asserted), the ladder spacing (400 pairs) and phase at 200 random points, the in/out verdict, the dimer limit, the exit line, the maximum of s at the test points | about 15 s |
| `s16_weight_between_checks_v2.py` | On 400 random contractions: the defect identity, the two order diagnostics, the positive-spectrum agreement, the ordered-eigenvalue comparison and the norm-stability estimate. On 64 interior covariances: the two information inequalities. Also the sharp family, 100 orthogonal projectors (pure Slater states) and the saturating pair | about 2 s |
| `s17_exit_converse_sympy.py` | The symbolic factorisation behind Theorem 5.4(b), both directions | about 10 s |
| `s19_period_identity.py` | The third-kind period identity behind Theorem 5.9: $\Phi$, $\Psi$, $\alpha$, $b$ and $\mathrm{Ab}(z_0)$ by direct quadrature at six gapped points, three on each side of the exit line, both forms checked to about $10^{-79}$ | about 1 s |
| `s18_census_rotation_vs_abel.py` | Plain finite blocks, no commuting operator: the census rotation against the Abel phase at nine points | about 1 s |
| `s05b_predict_exit.py` | Exits predicted from mean Petermann factor 2 before the run, then measured on a 40-cell block (uses `s05a_exit_line.py`) | about 75 s |
| `s06_second_model_exit_law.py` | The massive band, where the census exits far earlier | about 60 s |
| `s11_exit_quarter_turn_v2.py` | Census rotation against the quarter-turn continuation at nine points (uses `nhssh_lib_and_s03a_occupations.py`); convergence judged as non-increase within an absolute slack of 1e-9 | about 60 s |
| `incoming_exit_filter.py` | Exit against the endpoint filter, massless and massive | about 2 s |
| `fig09_exit_ladder_v2.py` | The paper's figure (reuses the functions of `s15_exit_ladder_v2`); the on-the-rim trace uses the exact root of `(1 − v²)/√(2(1 + v²)) = u` at u = 0.5 | about 15 s |

The quoted numbers come from a reference run. A fixed random seed fixes the input sample, but eigensolvers and BLAS builds differ between environments, so a rerun elsewhere agrees with the saved outputs to within ordinary floating-point variation, not bit for bit. As an example, an independent rerun on Python 3.12.14, NumPy 2.3.5, SciPy 1.17.0 gave a spacing error of 1.43e-8 (reference 1.67e-8), a phase error of 3.69e-7 (reference 4.21e-7), a largest normalized phase difference in `s18` of 5.84e-7 (reference 7.21e-7), and `s05b` exit differences of +3.97e-8, −5.06e-10, −4.19e-8; every verdict and count was the same.

The outputs of `s15_exit_ladder_v2`, `s16_weight_between_checks_v2` and `s11_exit_quarter_turn_v2` are from the reference run of 4 November 2026 (`*_v2.txt`). The outputs of `s05b`, `s06` and the filter audit are the reruns of 4 November 2026, saved as `*_rerun_20261104.txt`. The earlier scripts `s15_exit_ladder.py`, `s16_weight_between_checks.py`, `s11_exit_quarter_turn.py` and `fig09_exit_ladder.py` and their outputs are kept so that the v3 listings stay reproducible.

Reference environment: Python 3.13.18, NumPy 2.5.3, SciPy 1.18.1, SymPy 1.14.0, mpmath 1.3.0, Matplotlib 3.11.2, on Linux x86_64 (glibc 2.39); BLAS is scipy-openblas (OpenBLAS 0.3.34) with `OPENBLAS_NUM_THREADS=1`.

## Where each Lean grade lives

| Paper result | Lean theorem | File |
| :--- | :--- | :--- |
| Bridge, `Γ = 1 − 2ν` | `bridge` | `lean/votkp/VOTKP/MatterDisk.lean` |
| `ν(1 − ν) = (1 − Γ²)/4` | `census_square` | same |
| Cayley domain, real cases (outside the rim, rim distance, the pole) | `outside_rim`, `rim_distance`, `cayley_pole` | same |
| Positive ratios land inside the disk | `gamma_bounds` | `lean/formal_suite/MatterGas/Scalar.lean` |
| Theorem 3.1(1), defect split | `block_defect_identity`; `topleft_sq` | `MatterGas/Boundary.lean`; `MatterDisk.lean` |
| Theorem 3.1(1), idempotent case with no Hermiticity | `idempotent_cross` | `MatterDisk.lean` |
| Theorem 3.1(2), order and size | `boundary_bounds`, `boundary_le_local_defect`, `local_defect_le_quarter` | `MatterGas/Boundary.lean` |
| Theorem 3.1(5), trace zero iff no cross block | `boundary_trace_zero_iff` | `MatterGas/Boundary.lean` |
| Not stated as a paper theorem: every square block is the compression of an idempotent (a supporting lemma, stronger than what the paper needs) | `arbitrary_block_idempotent` | `MatterGas/Boundary.lean` |
| Proposition 4.2, final equivalence `1 + u²/p = 2 ⇔ p = u²` | `exit_line` | `MatterDisk.lean` |

The Cayley domain for complex ratios, the commuting operator (Theorem 5.2) and the exit-ladder
theorem (Theorem 5.4) are proved in the paper and are not yet in Lean. Neither Lean folder
contains `sorry`. The audit logs and verifier named in `lean/formal_suite/formalization_status.md`
are not in this archive (`lean/formal_suite/AUDIT_ARTIFACTS_NOT_INCLUDED.md`).

## Status of the claims

Proved: the weight-between theorems, the offset speed limit, the Petermann line, the hidden
Hermitian band, the entrywise commuting operator, the conditional crossing (any ladder of the
stated form crosses the rim all at once), the exact crossing of the proposed phase on the
Petermann line (both directions), the domain lemma 0 < s < 1, the dimer limit, and the ladder form
`ε_j = jΔ + iθ` with its elliptic spacing and Abel phase for the cut-edge family (Theorem 5.9),
which is the derivation that Statement 26.1 of the VOTKP manuscript leaves open. Measured on
low-index edge levels at 200 sampled points (600 selected levels) as an independent check: the same
ladder; and, independently, the census rotation of plain blocks against that phase. Verified for the
peel archive: that no outside-wall step has a branch-exchange partner (`notes/mirror_test.py`).
Not claimed: completeness of the cut-edge family inside the spectrum of $T_R$, and the identification
of these levels with a measured peel ladder.

## Licence

Code, Lean files and generated outputs: MIT (`LICENSE-MIT`). Paper text and this README:
CC BY 4.0 (`LICENSE-CC-BY-4.0.md`). Copyright (c) 2026 Jeromie Beasley.

Prepared with AI assistance (Claude, Anthropic; and OpenAI tools for parts of the formal
development); the ideas and research direction are the author's.
