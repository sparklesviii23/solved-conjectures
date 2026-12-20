# (c) 2026 Vlad-Andrei Pomirleanu
"""Screen sequence and site identifiers before access to positions."""

import gzip, json, os
from pathlib import Path
import gemmi
from Bio.Align import PairwiseAligner
from protect import digest

DIR = Path(os.environ["OMEGA_INPUT"]).parent
RAW = DIR / "raw/pdb"
OLD = DIR / "pdb_rna_splits.json"


def read(path):
    return json.loads(Path(path).read_text())


def metadata(path):
    with gzip.open(path, "rt") as f:
        lines = []
        for line in f:
            if line.startswith("_atom_site."):
                break
            lines.append(line)
        if lines[-1].strip() == "loop_":
            lines.pop()
        block = gemmi.cif.read_string("".join(lines)).sole_block()
        vals = list(block.find_values("_entity_poly.pdbx_seq_one_letter_code_can"))
        if len(vals) != 1:
            raise ValueError(path.stem)
        seq = "".join(gemmi.cif.as_string(vals[0]).split()).upper()
        names = []
        while line.startswith("_atom_site."):
            names.append(line.strip().split(".")[1])
            line = next(f)
        ia, ic, ii = [names.index(k) for k in ("label_atom_id", "label_asym_id", "label_seq_id")]
        assert max(ia, ic, ii) < names.index("Cartn_x")
        sites = {"C4'": set(), "C1'": set()}
        chains = set()
        while line and line.strip() and not line.startswith(("#", "_", "loop_")):
            prefix = line.split(None, ii + 1)[: ii + 1]
            if prefix[ii].isdigit():
                chains.add(prefix[ic])
                a = prefix[ia].strip('"')
                if a in sites:
                    sites[a].add(int(prefix[ii]))
            line = next(f, "")
    missing = {k: sorted(set(range(1, len(seq) + 1)) - v) for k, v in sites.items()}
    return dict(
        seq=seq,
        missing=missing,
        chains=sorted(chains),
        complete=len(chains) == 1 and not any(missing.values()),
        file=digest(path),
    )


aligner = PairwiseAligner(
    mode="global", match_score=2, mismatch_score=-1, open_gap_score=-8, extend_gap_score=-1
)


def ratio(a, b):
    if a == b:
        return (len(a), len(a))
    a, b = sorted((a, b))
    h = aligner.align(a, b)[0]
    return int(h.counts().identities), int(h.length)


def survey():
    q = read("results/archive_query.json")["result"]
    ids = sorted({x["identifier"] for x in q["result_set"]})
    assert len(ids) == q["total_count"]
    entries = {k: metadata(RAW / (k + ".cif.gz")) for k in ids}
    old = {e["id"].upper(): e["seq"] for group in read(OLD).values() for e in group}
    assert len(old) == 189
    seqs = sorted(set(e["seq"] for e in entries.values() if e["complete"]) | set(old.values()))
    print(
        "complete",
        sum(e["complete"] for e in entries.values()),
        "unique and old",
        len(seqs),
        "alphabet",
        set("".join(seqs)),
        flush=True,
    )
    threshold = []
    for i, a in enumerate(seqs):
        for j in range(i):
            match, n = ratio(a, seqs[j])
            if 5 * match > 2 * n:
                threshold.append([i, j, match, n])
    previous = {seqs.index(s) for s in old.values()}
    blocked = set(previous)
    for i, j, *_ in threshold:
        if i in previous:
            blocked.add(j)
        if j in previous:
            blocked.add(i)
    eligible = sorted(set(range(len(seqs))) - blocked)
    record = dict(
        query=digest(Path("results/archive_query.json")),
        old_sha=digest(OLD),
        entries=entries,
        old=old,
        sequences=seqs,
        conflicts=threshold,
        eligible=eligible,
    )
    print("fresh", len(eligible), "pairs above 40%", len(threshold), flush=True)
    return record


if __name__ == "__main__":
    Path("results/pool.json").write_text(json.dumps(survey(), indent=2, sort_keys=True))
