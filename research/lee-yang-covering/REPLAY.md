# Replaying the exact certificates

Use Node.js 18 or later. Run an individual verifier from this directory, e.g.:

```sh
node replay/lyj10-matched-pentagon-covers.js
node replay/lee-yang-petersen-branching-replay.js
node replay/petersen-local-fixtures.js
```

Files are named so their scopes match the write-ups in `research/`. The last fixture script covers both the deleted-edge and deleted-vertex double towers. This list reports local process outcomes only, not a formal verification of analytic proofs. No full-conjecture Lean formalization is claimed.

## Replay outcomes for this archive
- `replay/lee-yang-petersen-branching-replay.js`: passed
- `replay/lyg07-majority-decimation.js`: passed
- `replay/lyh03-middepth-LT.js`: passed
- `replay/lyh04-two-port-discriminant-verifier.js`: passed
- `replay/lyj01-petersen-triples.js`: passed
- `replay/lyj02-k34-local-replay.js`: passed
- `replay/lyj02-petersen-all-sheet-replay.js`: passed
- `replay/lyj03-petersen-all-covers.js`: passed
- `replay/lyj03-petersen-edgewise-box.js`: passed
- `replay/lyj04-petersen-field-correlations.js`: passed
- `replay/lyj04-petersen-temperature-19-over-5.js`: passed
- `replay/lyj07-petersen-alltemperatures.js`: passed
- `replay/lyj08-petersen-edgewise-box-independent.js`: passed
- `replay/lyj08-petersen-independent-audit.js`: passed
- `replay/lyj08-petersen-positive-halfline.js`: passed
- `replay/lyj09-petersen-temperatures.js`: passed
- `replay/lyj10-matched-pentagon-covers.js`: passed
- `replay/petersen-local-fixtures.js`: passed
