"""Snapshot the compact archived inputs used by the standalone weighted replay."""

import gzip
import hashlib
import json
from pathlib import Path
from rationalize_finalists import load_named, load_recovered


def collect():
    here = Path(__file__).resolve().parent
    archive = here.parent.parent / "qutrit-075-direct"
    sources = {}
    fixtures = {}
    scores = {}
    for path in sorted((archive / "fixture").glob("*.json")):
        raw_data = path.read_bytes()
        fixture = json.loads(raw_data)
        if "rays" in fixture:
            sources[str(path.relative_to(archive))] = hashlib.sha256(raw_data).hexdigest()
            fixtures[path.stem] = {key: fixture[key] for key in ("rays", "factors", "polar")}
    for path in sorted((archive / "search").glob("*.trials.json.gz")):
        raw_data = path.read_bytes()
        rows = json.loads(gzip.decompress(raw_data), parse_float=str)
        sources[str(path.relative_to(archive))] = hashlib.sha256(raw_data).hexdigest()
        scores[path.name.split(".")[0]] = [
            {key: value for key, value in row.items() if key in ("trial", "b1", "frame", "cost")}
            for row in rows
        ]
    shared_proposals = json.loads((here / "shared_proposals.json").read_bytes())
    data = dict(fixtures=fixtures, scores=scores, sha256=sources, shared_proposals=shared_proposals,
                named=load_named(), recovered={run: load_recovered(run) for run in ("polar", "full")})
    (here / "weighted_data.json.gz").write_bytes(
        gzip.compress(json.dumps(data, separators=(",", ":")).encode(), mtime=0)
    )


if __name__ == "__main__":
    collect()
