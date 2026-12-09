Deposit checklist: cmao-combined-lean as a Zenodo record
========================================================
Why: *Count Me as One* (10.5281/zenodo.24403983) names theorems from
cmao-combined-lean but the project is only on GitHub. A reader cannot re-elaborate
the [T] claims from the deposit alone. This makes the Lean a first-class deposit.

FACTS ESTABLISHED HERE
  repository   github.com/dicipler-pixel/cmao-combined-lean (public)
  cited commit 3a4902ccf187943d220900009da96dd6578aa982
  check that nothing moved: git diff --stat 3a4902cc..HEAD reports README.md only
   (32 insertions) and ZERO changed .lean files. So the sources at HEAD are the
   sources the paper cites.
  toolchain    leanprover/lean4:v4.36.0-rc2; Mathlib e8ba86fa9744dd8d90f48c1752bc735f61a4ca81
   (pinned in lakefile.toml and lake-manifest.json)
  contents     4 libraries: FigureEightAnchors (80 theorems, core Lean, no Mathlib),
   DiracTimeD25 (38 + 76), CMaOBridge (7), D28 (79); 25 false controls; 280 theorems
   at 3a4902cc; verification/report.json ships a build/kernel/axiom report.

WHAT TO UPLOAD (one record, software type)
  1. A source archive of the repository at 3a4902cc, produced by
       git archive --format=tar.gz --prefix=cmao-combined-lean-3a4902cc/ 3a4902cc
     Do not upload the .git directory. Include lakefile.toml, lake-manifest.json,
     lean-toolchain, scripts/, verification/ and RELATIONS.json.
  2. The independent build receipt generated here: receipt.json, per-file build
     logs, per-file leanchecker logs and axiom logs. State in the description that
     these were produced on Lean 4.35.0 with the locally installed Mathlib, NOT
     under the pinned 4.36.0-rc2 toolchain, so they corroborate rather than
     reproduce the project's own gate.
  3. The project's own verification/report.json, unchanged.
  4. A short README stating the scope the paper already states: BHL Eqs. (1.5)/(1.7)
     exactly through q^48 with an all-degree parity reduction of (1.5); the WRT
     Laplace link not formalized; external and analogy-only edges recorded, not
     proved.

METADATA
  title       cmao-combined-lean: Lean 4 sources for the [T] theorems of Count Me as One v4
  creators    Beasley, Jeromie (ORCID 0009-0006-4645-5643 - add it; the 24403983
              record is missing it, which is why the ORCID inventory missed that paper)
  type        Software
  licence     MIT for sources, CC-BY-4.0 for documentation, matching the repository
  related     isSupplementTo 10.5281/zenodo.24403983
  version     v4 (commit 3a4902cc)
  keywords    Lean 4, Mathlib, figure-eight knot, Thurston gluing equation, BHL,
              Alexander polynomial, formal verification

REPRODUCTION COMMANDS FOR THE DESCRIPTION
  git clone https://github.com/dicipler-pixel/cmao-combined-lean
  git checkout 3a4902ccf187943d220900009da96dd6578aa982
  lake exe cache get && lake build && python3 scripts/verify.py    # ALL CHECKS PASS

ADDENDUM 2026-11-23: CI STATUS, WHICH CHANGES THE SEQUENCE
  The GitHub Actions API reports ZERO workflow runs at commit 3a4902cc. The repo's
  verification/report.json therefore stands without a CI run behind it and without
  a deposited build log. Before depositing, either re-run the workflow at that SHA
  (an empty commit will not reproduce the SHA, so use "Re-run all jobs" on any run
  whose head is 3a4902cc, or tag the commit and run on the tag) and cite the run
  URL, or rely on the independent receipt being produced locally and say so
  explicitly. The first is stronger and takes one click in the Actions UI.
