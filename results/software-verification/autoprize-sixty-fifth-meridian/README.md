# The Sixty-Fifth Meridian

**Proved for the AutoPrize model.** In the 65-times-epoch plus sequence encoding, every later epoch ranks higher if the earlier sequence is at most 64. At earlier sequence 65, adjacent epochs can tie.

[Original challenge](https://autoprize.org/challenges/n2-tcp-ip-tcp-3way-hs-epoch-lex-order) (AutoPrize: hard) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Replay

Run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original statement, checks its SHA-256, and compiles the solution. This is a proof of the standalone challenge model, not verification of deployed software. Developed with AI assistance.
