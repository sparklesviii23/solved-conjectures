# Verification

Date: 2026-12-14.

One fresh replay used the files in this snapshot. Run from `evidence` with assertions enabled:

```sh
python3 dec14-gordon-dictionary.py
```

Exit status 0. The replay checked 432 contact cases, 4 sumset cases, 1 double collision and 1 single collision.

This replay checks examples of the counterplay. The written proof supplies the strategy obstruction. No opening minimax claim follows.

Source files were also checked for Python or JavaScript syntax. A syntax check does not verify a theorem. See the individual proof notes for prior replays and their scope. No new Lean formalization is claimed.
