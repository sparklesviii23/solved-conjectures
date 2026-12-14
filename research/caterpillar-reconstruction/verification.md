# Verification

Date: 2026-12-14.

One fresh replay used the files in this snapshot. Run from `evidence` with assertions enabled:

```sh
python3 dec14-caterpillar-three.py
```

Exit status 0. The replay checked 512, 744 and 316 rank-two cases at spine sizes six, seven and eight. Each survivor was forced up to reversal and had full derivative rank.

This check supplements the arbitrary-spine argument. It does not settle the cases with three or more independent near relations.

Source files were also checked for Python or JavaScript syntax. A syntax check does not verify a theorem. See the individual proof notes for prior replays and their scope. No new Lean formalization is claimed.
