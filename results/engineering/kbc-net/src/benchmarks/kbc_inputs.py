"""Collect the locked reference values. Vlad-Andrei Pomirleanu."""
import ast
import json
from pathlib import Path
import re
from gmt import guard
from kbc import train

res = Path(__file__).resolve().parents[2] / "results"
names = ("bench_ab", "bmh_ab", "scaling", "bmh_scaling", "falsifier", "bmh_falsifier", "bmh_invariants")
refs = {name: json.loads((res / f"{name}.json").read_text()) for name in names}
(res / "kbc_references.json").write_text(json.dumps(refs, indent=1, allow_nan=False))
log = (res / "kbc_code_lock/development.txt").read_text()
info = ast.literal_eval(next(line for line in log.splitlines() if line.startswith("{'steps'")))
rows = re.findall(r"t=\s*(\d+)s step=\s*(\d+).*?val_agreement=([.\d]+) val_rmsd=([.\d]+)", log)
dev = dict(steps=info["steps"], best_step=info["best_step"], agreement=info["best_val_agreement"],
           validation=[list(map(float, row)) for row in rows], ema=train.EMA, warmup=train.WARMUP,
           final_fraction=train.LR_END, limit=guard.LIMIT_GB, cache=guard.CACHE_GB)
(res / "kbc_dev_log.json").write_text(json.dumps(dev, indent=1, allow_nan=False))
