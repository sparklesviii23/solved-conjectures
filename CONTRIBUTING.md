# Adding a result

Each result is one folder, `results/<field>/<slug>/`. Use lowercase, hyphenated names, for example `results/rna-structure/three-short-helices/`.

Archive accepted AutoPrize challenge proofs under [challenge-proofs/autoprize](challenge-proofs/autoprize/README.md), not under the research results or in the main evidence ledger. A challenge proof verifies its supplied model, not an open research conjecture.

## Required files

| File | Contents |
|---|---|
| `Proof.lean` | One standalone Lean 4 file. No `sorry`, ends with `#print axioms` for each formalized theorem. |
| `verify.py` | An independent exact checker that shares no code with the proof's own programs. |
| `paper.tex`, `paper.pdf` | The paper. State what is written proof, what is computation, and what is formalized. |
| `meta.json` | Catalog data. Copy the schema of `results/phylogenetics/fischer-k3/meta.json`. |
| `verify.sh` | Replays every check from the files in the folder. It must exit nonzero on any failure. |
| `verification.txt` | Output of `verify.sh`, plus a `<path> SHA256 <hash>` line for every `.lean`, `.py`, `.sh`, `.zip` and `.tex` file. |

Optional: `notes/`, `replay/` (code and data), and `coverage` data in `meta.json`, which draws the figure.

## Checklist

1. Quote the source exactly: authors, venue, DOI or versioned arXiv id, and where the question appears.
2. Write the statement with every quantifier and convention. Do not weaken it silently.
3. Search the literature before calling a result new.
4. Use exact arithmetic. A failed search is never a proof of impossibility.
5. `Proof.lean` contains no `sorry` or `admit`, compiles with `-DwarningAsError=true`, and ends with `#print axioms` for each main theorem.
6. Run `bash results/<field>/<slug>/verify.sh` and save its output in `verification.txt` with the hashes.
7. Add the problem to `frontier.json` while it is open. Mark it solved once the entry lands.
8. Add or change the entry in `LEDGER.md`, then run `python3 scripts/build_ledger_table.py` to update the short table in the root `README.md`. Do not edit that table by hand. Check that the diff preserves existing ledger IDs, entries, and artifact links. The legacy catalog rebuild is disabled.

## Ongoing problem updates

Use one open GitHub issue per research problem. Post substantive updates, including unsuccessful approaches and revised conclusions, as comments on that issue. Link the relevant commit or release, proof or experiment, and logs. State which conclusions are exact and which are numerical. Locate existing threads in the [research issue index](research/ISSUE-INDEX.md).
