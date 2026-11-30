# Audit artifacts not included in this archive

`formalization_status.md` in this folder is kept verbatim as imported. It refers to the
following files, none of which are in this archive:

- `logs/verification.json`
- `logs/axioms.log`
- `theorem_manifest.json`
- `lake-manifest.json`
- a verifier
- `tools/self_exe_compat.c`

The verification statements in `formalization_status.md` describe the original imported
package. They cannot be reproduced from this archive.

What can be done from this archive is `lake build` inside `lean/formal_suite/` and inside
`lean/votkp/`.

The five false controls in `lean/formal_suite/FalseControls/` are excluded from the ordinary
build. Their intended failure is not demonstrated by this archive.
