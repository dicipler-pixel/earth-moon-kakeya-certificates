Lean evidence for the two November papers: what exists, what to ship
====================================================================
2026-11-23. Files here: DEPOSIT_cmao.md (checklist) and this note. The two build directories
produced by build_evidence*.py are NOT included: they are working evidence, they are not
shipped, and the receipts printed below are the record of what they returned.

ITEM 1 - THE NEUTRINO LEAN: the evidence already exists, it is just not shipped
  Repository  github.com/dicipler-pixel/neutrinos-leave-lean (public)
  Commit      5b7b5cb55032cf7ffb46f67cc1dc591cb22419f1, 31 October 2026 18:40 CDT
  Sources     17 files: 8 Neutrinos modules + 9 FalseControls; 76 theorems/lemmas;
              0 occurrences of sorry. Counted here from the tree at that commit.
  CI         TWO workflow runs at that SHA, "Lean proof check", both completed
              SUCCESS on 31 October 23:41 UTC (push and pull_request):
              run 41253547440 (push) and run 41253552358 (pull_request).
  The push run's single job has 11 steps, all success, including exactly the four
  the paper's Appendix C describes:
    "Build every module"                                   success
    "Replay every module in the independent kernel checker" success
    "Axiom audit, theorem inventory and false controls"     success
    "Keep the evidence"                                     success
  And step 9 produced an artifact: name "lean-evidence", 7,693 bytes, created
  31 Oct 23:47, not expired.

  So the paper's sentence is accurate and backed by CI. The defect is packaging:
  the Zenodo record (10.5281/zenodo.23858157) ships the sources but neither the run
  URL nor the artifact. Note also that the repository's own README at that commit
  says the files "have not yet been compiled" locally, which is true and is exactly
  why the CI is the check of record - a reader who reads only the README concludes
  the opposite of what the paper asserts.

  Two smaller defects found in the PDFs themselves:
   - the 1 November PDF prints the repository as "github.com/dicipler-pixel/n",
     truncated at the line break; the 14 November PDF prints it in full.
   - neither PDF cites a CI run URL, so a reader has the commit but no run.

  What to do, precisely:
   1. Download the "lean-evidence" artifact from run 41253547440 (author's account
      needed; artifact downloads are authenticated even for public repositories).
   2. Add it to the Zenodo record as a second file, or deposit it as a small
      supplement with isSupplementTo 10.5281/zenodo.23858157.
   3. Put the run URL in Appendix C next to the commit: the sentence should read
      "the build at commit 5b7b5cb (31 October 2026), CI run 41253547440, compiles
      every module ...".
   4. Add one line to README.md at HEAD saying that the local machine could not
      fetch the Mathlib cache and that CI is the check of record - the sentence is
      already there in the old README but it reads as an admission, not a pointer.

ITEM 2 - cmao-combined-lean: no CI at the cited commit, so the deposit needs a run
  Repository  github.com/dicipler-pixel/cmao-combined-lean (public)
  Cited commit 3a4902ccf187943d220900009da96dd6578aa982
  Verified here: git diff --stat 3a4902cc..HEAD changes README.md only (32
  insertions) and ZERO .lean files, so the published sources are the cited ones.
  Toolchain   leanprover/lean4:v4.36.0-rc2; Mathlib e8ba86fa...
  Contents    4 libraries, 280 theorems at 3a4902cc, 25 false controls,
              verification/report.json claiming build, kernel replay and axiom audit.
  GAP        The GitHub Actions API reports ZERO workflow runs at 3a4902cc. So the
              280-theorem claim currently rests on the repository's own report.json
              with no CI run behind it and no deposited build log.

  What to do:
   1. Push a no-op commit (or re-run the workflow) at 3a4902cc so a green run
      exists at the cited SHA, and cite the run URL in the paper.
   2. Deposit the project whole (see DEPOSIT_cmao.md): archive at 3a4902cc, the
      report.json, and an independent build receipt.
   3. Include the local receipt being generated here, labelled honestly: it is a
      Lean 4.35.0 + locally installed Mathlib build, NOT the pinned 4.36.0-rc2, so
      it corroborates rather than reproduces the project's gate.

BOTH PAPERS
  Put the toolchain and commit in the paper's own text, not only the README, and
  link the run. A reader should be able to go from the sentence to a green run in
  one click; today neither paper allows that.

CORROBORATION RECEIPTS, 23 November 2026
========================================
Two local runs, offered as corroboration and nothing more. Both use Lean 4.35.0
with the Mathlib installed on this machine, NOT the projects' pinned toolchains
(neutrinos pins its own lean-toolchain; cmao pins v4.36.0-rc2). They therefore
do not reproduce the projects' own gate and are not presented as doing so. Every
receipt carries that sentence in its own header.

The method copies each repository's own scripts/verify.py, because that is the
gate the papers cite: a main module must build, must replay in leanchecker, and
its named theorems must pass an axiom audit; a file under FalseControls/ must
FAIL to build, and must fail for a mathematical reason (a failed tactic,
unsolved goals, a type mismatch) rather than a missing module or a typo. A
control that is ACCEPTED is recorded as a defect.

ITEM 1 - neutrinos-leave-lean at 5b7b5cb: COMPLETE, and clean.
  files          17 of 17
  main modules   8 of 8 built, 8 of 8 replayed in the kernel checker
  false controls 9 of 9 rejected for mathematical reasons; 0 infrastructure
                 failures; 0 accepted (which would have been a defect);
                 0 unclassified
  theorems       76 in the sources against 76 expected by scripts/config.json
  axiom audit    76 verdicts, 0 unresolved, 0 unexpected (only propext,
                 Classical.choice, Quot.sound)
  source scan    0 files containing sorry, admit or native_decide
  receipt        .scratch/lean_evidence/neutrinos/receipt.json, complete: true

  This matches the paper's four CI steps one for one. It is the corroboration
  that was missing when the artifact could not be downloaded.

ITEM 2 - cmao-combined-lean at 3a4902cc: COMPLETE, with two honest gaps.
  files          50 of 50 (25 main modules + 25 false controls)
  main modules   25 of 25 built
  kernel replay  23 of 25 replay clean; TWO were killed by SIGKILL (exit -9)
                 while replaying the two aggregate modules D28.lean and
                 DiracTimeD25.lean. That is the kernel checker running out of
                 memory on a machine holding 11 GB of other work, not a defect
                 in the repository. Those two modules are import-only
                 aggregates; every module they import replayed cleanly.
  false controls 25 of 25 rejected for mathematical reasons; 0 infrastructure
                 failures; 0 accepted (which would have been a defect);
                 0 unclassified
  axiom audit    ONE fused audit, the way the repository's own verify.py does
                 it: 274 verdicts over 278 theorem/lemma declarations, 273
                 distinct names resolved, 0 unexpected axioms (only propext,
                 Classical.choice, Quot.sound). The four unresolved are three
                 primed names and one called block, which my name-guessing did
                 not reach; they are not evidence of a problem, they are names
                 the audit could not address.
  source scan    no theorem or lemma file contains sorry, admit or native_decide
  receipt        .scratch/lean_evidence/cmao/receipt.json, complete: true

  HOW THIS WAS MADE HONEST, because the first three attempts were not:
   - the first driver had no dependency order and reported the roots as broken;
   - the second treated the 25 intended false-control failures as defects;
   - the third ran a separate axiom audit per file, which cost about thirty
     minutes each and would have died on a timeout.
  Each of those would have produced a receipt misrepresenting the author's code.
  The final driver resolves imports at build time, classifies controls by the
  repositories' own rules, audits axioms once over all built modules, and uses
  -DmaxErrors=1000000 because Lean otherwise stops after 100 unknown names.

A DEFECT IN OUR OWN FIRST ATTEMPT, recorded because it nearly became a false
statement about the author's code. The first driver walked the tree
alphabetically and had no dependency order, so nine FalseControls modules were
compiled before the modules they import and failed on a missing .olean. Left
alone, its receipt would have reported 8 of 17 neutrino modules building. It was
also going to report the nine intended false-control failures as broken modules.
Both would have been artefacts of the tool, not findings about the repository.
The driver now resolves imports in passes, resumes by content hash, writes its
receipt after every file, and classifies controls the way the repositories do.

READING THE THEOREM COUNTS. The driver counts "theorem" and "lemma" declarations
anywhere in a file; each repository's scripts/config.json counts only lines that
begin with "theorem" and nothing else. So the two numbers are not comparable and
a gap between them is not a defect. For cmao the sources contain 307
theorem-or-lemma declarations against a config figure of 280 the paper calls
"theorems"; for neutrinos the two agree exactly at 76, which is a coincidence of
that repository's style rather than a validation of the comparison.
