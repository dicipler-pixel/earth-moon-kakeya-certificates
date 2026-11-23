The 240 prior arbitrary-initial-T certificates
==============================================
Provenance.  These files are the original compound-eye-0.4 release
certificates, recovered from the public repository

    github.com/dicipler-pixel/operator-first
    commit 5d06509713bb9348b4b63f9fe5877f3945537bcb  (17 September 2026)
    tools/compound-eye/preserved/original_modular_release/preserved/
        compound-eye-0.4/frontier/certificates/random/000.json .. 239.json

They were missed when legacy_dag moved into this repository: verify_engine.py
here is byte-identical to the one in that release, but the frontier/ folder was
never copied across.  The script looked for them, found nothing, and said
nothing, which is why a suite of eleven passing controls was read as covering
more than it did until 23 November 2026.

They are input data, not outputs of the current engine.  verify_engine.py
rebuilds each case's forcing closure with the present engine and asserts it
equals the recorded forced_vertices, so this is a regression against earlier
outputs and not a comparison of the engine with itself.

Check it with

    AK_REQUIRE_RANDOM=1 python3 repro/legacy_dag/verify_engine.py

which prints and records "CHECKED 240 of 240".  Without the directory the same
command refuses to report a passing suite at all.

Integrity: SHA256SUMS.txt beside this file lists all 240.
