The prior-certificate check in verify_engine.py
===============================================
What it is, why it can fail to run, and how to make it run.

WHAT THE CHECK DOES
  verify_engine.py looks for a directory of certificate JSON files, one per
  case, each containing a "problem" (tower dimensions, label set X, levels,
  initial_known, generators) and a "forced_vertices" list.  For each file it
  strips the generators, rebuilds the forcing closure from the initial known
  set with the current engine, and asserts the result equals the recorded
  forced_vertices.  It is a regression test of the engine against outputs
  produced earlier, and it is the only check in the suite that compares the
  engine with anything but itself.

WHERE IT LOOKS
  1. the directory named by the environment variable AK_RANDOM_CERT_DIR, if set;
  2. repro/frontier/certificates/random, the location the original run used.

WHY IT MAY NOT RUN
  The certificates are input data, not outputs.  They are not in this
  repository, not in the Zenodo v2 public supplement (whose 210 entry_*.json.gz
  files are decision-DAG search records, not per-case certificates), and not in
  the Drive snapshot of the working archive.  When the directory is absent the
  check cannot run, and an earlier version of this script silently skipped it
  and reported zero — which is how a suite of eleven passing controls came to be
  read as covering more than it did.

WHAT IT DOES NOW
  If the directory is absent it prints a WARNING naming the expected path and
  the expected count, and records in results/engine_verification.json:
      "random_existing_certificates_status": "MISSING: ... this check did NOT run"
      "random_existing_certificates_expected": 240
  If the directory is present it checks every file and records
      "random_existing_certificates_status": "CHECKED n of 240"
  and appends "(SHORT: ...)" when fewer than 240 are found.
  With AK_REQUIRE_RANDOM=1 (or --require-random) the script refuses to report a
  passing suite when the check cannot run.

HOW TO MAKE IT RUN FOR REAL
  Put the 240 certificate files in repro/frontier/certificates/random/, or point
  AK_RANDOM_CERT_DIR at wherever they live, then run

      python3 repro/legacy_dag/verify_engine.py

  and read random_existing_certificates_checked in the JSON.  Nothing else in
  the suite depends on this directory, and the release check does not read it,
  so restoring the directory cannot break any other check.
