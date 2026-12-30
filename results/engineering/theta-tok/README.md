(c) 2026 Vlad-Andrei Pomirleanu

# Θ-Tok

Θ-Tok converts a sequence into coarse descriptors and a lossless residual tape. The native codec accepts bytes, signed 16-bit PCM, 32-bit words and signed 32-bit coordinate triples. Separate experiments measure prediction, rate-constrained speech and geometric reconstruction with Θ-Net.

**Scope of the result.** The modular transform is invertible. A universal shift-equivariance guarantee with strictly bounded gaps is impossible on constant inputs. One CRT tuple does not encode every 24-digit product, and exact comparison requires a range convention. The enrolled compact speech table left one label unused in one seed. The original geometric pipeline reduced graph storage on the large cases but did not reduce total inference time. External SM75 execution remains unmeasured.

[Results and exceptions](RESULTS_THETA_TOK.md) · [Proofs and counterexamples](MATHEMATICS_THETA_TOK.md) · [Experimental design](research.md) · [Reproduction and custody](handoff.md)

## Read the evidence

| Question | Record |
|---|---|
| Which bytes were measured and how were partitions formed? | [Input identities](results/inputs.json) and [protocol](protocol/schedule.json) |
| What was fixed before scoring? | [Measurement roster](results/theta_tok_code_lock/sha256_before_runs.txt) and [qualification](results/phase1/qualification.json) |
| Which claims survived the tests? | [Aggregate results](results/summary.json) and [gate ledger](RESULTS_THETA_TOK.md#gate-ledger) |
| What changed in older directories? | [Initial inventory](results/custody/before.json), [final inventory](results/custody/after.json) and [preflight history](protocol/enrollment_history.json) |
| Which files belong to this edition? | [Publication roster](RELEASE.sha256) |

## Verify

From the project directory, the first command verifies the public files and recomputes the tables using the Python 3.11 or newer and its standard library. The other commands require the registered local M4 Pro environment, numerical libraries, read-only predecessor directories and private input cache.

```sh
python3 -E -S -B verify_published.py
./verify_release.py --precheck
./verify_release.py --replay
```

The `-S` option prevents a system startup module from shadowing the local offline policy. The same standalone check is available as `./publication/verify.sh`.

Replay repeats qualification and scoring, including the three 100-million-byte steps. It restores the enrolled tokenizer and acoustic states and the 15 saved language models. It does not repeat wall-clock training. Success means that the recorded experiment was reproduced, including failed scientific criteria. See [handoff.md](handoff.md) for per-case replay, resource accounting and secondary comparisons.

## Use the file codec

The following example encodes and decodes the text of this file using the byte rANS profile. Output names must be new and below `.work`. The file interface builds the native library on first use in the registered environment.

```sh
./theta_tok.py encode README.md .work/example.tt --type bytes --ans
./theta_tok.py decode .work/example.tt .work/example.txt
cmp README.md .work/example.txt
```

| Input profile | Site layout | Routing | Residual code |
|---|---|---|---|
| `bytes` | One unsigned byte | Causal | Rice or `--ans` |
| `words` | One little-endian 32-bit word | Causal | Rice |
| `wave` | One little-endian signed 16-bit sample | Symmetric | Rice |
| `xyz` | Three little-endian signed 32-bit coordinates | Intrinsic | Rice |

The decoder reads the schema from the container. Every frame restarts routing and is bounded to 262,144 sites. The outer checksum covers the original bytes and schema. A low-level single-frame interface is available in [src/codec.py](src/codec.py). Files with an incomplete site, a malformed frame or a failed integrity check are rejected. No lossy operation occurs in this interface.

## Implementation map

| Location | Function |
|---|---|
| [native/lifting.hpp](native/lifting.hpp), [codec.cpp](native/codec.cpp), [entropy.cpp](native/entropy.cpp) | Modular lifting, finite-state routing, signed codes and inverse |
| [native/engine.metal](native/engine.metal), [engine.mm](native/engine.mm) | Integer bank, parallel prefix composition, compact leaves and split half products |
| [native/causal.cpp](native/causal.cpp), [src/causal.py](src/causal.py) | Prefix restriction and all-stream analytical update |
| [scripts/language.py](scripts/language.py), [native/subwords.cpp](native/subwords.cpp) | Equal-budget causal comparison and masking |
| [src/acoustic.py](src/acoustic.py), [scripts/speech.py](scripts/speech.py) | Streaming waveform codecs and spectral metrics |
| [src/motifs.py](src/motifs.py), [scripts/spatial.py](scripts/spatial.py), [scripts/words_eval.py](scripts/words_eval.py) | Coarse graphs, frame transport and proper alignment |
| [native/sm75.cu](native/sm75.cu), [verify_rtx2060.py](verify_rtx2060.py) | Portable host and external SM75 checks |
| [extensions](extensions) | Additional shift coverage, balanced speech coding, paired spatial timings and full dense Metal training |
| [output/pdf](output/pdf) | Four vector plates with 300 dpi light and dark rasters |

A compact row count measures how often the trunk runs. The serialized byte count also includes the information needed to reconstruct the fine sites. Prediction loss, tape rate and geometric RMSD have different denominators and are reported separately.

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
