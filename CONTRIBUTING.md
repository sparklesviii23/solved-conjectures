# Adding a result

Each result is one folder, `results/<field>/<slug>/`. Use lowercase, hyphenated names, for example `results/rna-structure/three-short-helices/`.

## Required files

| File | Contents |
|---|---|
| `paper.tex`, `paper.pdf` | The paper. State what is written proof, what is computation, and what is formalized. |
| `meta.json` | Catalog data. Copy the schema of `results/phylogenetics/fischer-k3/meta.json`. |
| `verify.sh` | Replays every check from the files in the folder. It must exit nonzero on any failure. |
| `verification.txt` | Output of `verify.sh`, plus a `<path> SHA256 <hash>` line for every `.lean`, `.sh`, `.zip` and `.tex` file. |

Optional: `lean/`, `notes/`, `replay/` (code and data), and `coverage` data in `meta.json`, which draws the figure.

## Checklist

1. Quote the source exactly: authors, venue, DOI or versioned arXiv id, and where the question appears.
2. Write the statement with every quantifier and convention. Do not weaken it silently.
3. Search the literature before calling a result new.
4. Use exact arithmetic. A failed search is never a proof of impossibility.
5. Lean files contain no `sorry` or `admit`, compile with `-DwarningAsError=true`, and end with `#print axioms` for each main theorem.
6. Run `bash results/<field>/<slug>/verify.sh` and save its output in `verification.txt` with the hashes.
7. Add the problem to `frontier.json` while it is open. Mark it solved once the entry lands.
8. Run `python3 scripts/build_site.py`, check the page in light and dark mode, then commit.
