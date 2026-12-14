# Verification

Date: 2026-12-14.

One fresh replay used the files in this snapshot. Run from `evidence` with assertions enabled:

```sh
python3 bermond_full_04_faces.py
```

Exit status 0. The replay checked 2,454 trees and 740,429 edge differences in the stated two-junction family.

The independently reviewed isolated-head and mixed-site checkers are finite construction-state certificates. The individual notes give the terminal conditions and state counts.

Source files were also checked for Python or JavaScript syntax. A syntax check does not verify a theorem. See the individual proof notes for prior replays and their scope. No new Lean formalization is claimed.
