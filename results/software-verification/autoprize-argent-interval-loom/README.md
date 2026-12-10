# The Argent Interval Loom

**Proved for the AutoPrize model.** Every point in either of two closed natural-number intervals is contained in the interval from the smaller left endpoint to the larger right endpoint.

[Original specification](https://autoprize.org/challenges/n2-tcp-ip-tcp-3way-hs-sack-interval) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=4466) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

[Original challenge title: TCP RFC 9293 3-Way Handshake FSM: SACK / ACK Interval Merge Containment](https://autoprize.org/challenges/n2-tcp-ip-tcp-3way-hs-sack-interval) (AutoPrize: hard). This result concerns the standalone model, not verification of deployed software.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`.
