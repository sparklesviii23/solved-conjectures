# The Sixty-Fifth Meridian

**Proved for the AutoPrize model.** In the 65-times-epoch plus sequence encoding, every later epoch ranks higher if the earlier sequence is at most 64. At earlier sequence 65, adjacent epochs can tie.

[Original specification](https://autoprize.org/challenges/n2-tcp-ip-tcp-3way-hs-epoch-lex-order) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=4465) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

[Original challenge title: TCP RFC 9293 3-Way Handshake FSM: Epoch-Sequence Lexicographic Ordering](https://autoprize.org/challenges/n2-tcp-ip-tcp-3way-hs-epoch-lex-order) (AutoPrize: hard). This result concerns the standalone model, not verification of deployed software.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`.
