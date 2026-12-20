# (c) 2026 Vlad-Andrei Pomirleanu
"""Typed transcription of frozen seed arrays and FP32 timings."""

import json
from pathlib import Path
import numpy as np
from protect import base, digest

PREVIOUS = Path("protocol/lineage.json")
NAMES = (
    "Dense",
    "Pairmixer",
    "EGNN",
    "GMT-v1",
    "BMH-Net",
    "KBC-Net",
    "Omega-Net",
    "Omega2-Net",
    "Xi-Net",
)


def build():
    sources = {}

    def read(path):
        root = path.relative_to(base.parent) if path.is_absolute() else path
        sources[str(root)] = digest(path)
        return json.loads(path.read_text())

    e = base / "kbc-net" / "results"
    r = base.parent / "math" / "gauge-multipole-tensor" / "results"
    first = read(base / "omega-net" / "results/omega_summary.json")
    second = read(base / "omega2-net" / "results/combined.json")
    ancestor = read(Path("base/protocol/benchmarks.json"))
    groups = {}

    def copy_fields(d, seeds):
        rows = {str(i): {} for i in seeds}
        for k, field in d.items():
            if not isinstance(field, dict) or "values" not in field:
                continue
            v = field["values"]
            if len(v) != len(seeds) or not all(isinstance(z, (int, float)) for z in v):
                continue
            if field.get("mean") is not None and abs(np.mean(v) - field["mean"]) > 1.0e-8:
                raise ValueError(k)
            for i, z in zip(seeds, v, strict=True):
                rows[str(i)][k] = z
        for row in rows.values():
            if "step_mean_ms" not in row:
                row["step_mean_ms"] = 1000.0 * row["seconds"] / row["steps"]
            if "called" in row:
                row["calls"] = row["called"]
            if "false_positive" in row:
                row["fp"] = row["false_positive"]
        return rows

    for label, models in ancestor.items():
        group = {}
        for name, d in models.items():
            rows = copy_fields(d, d["seeds"])
            if label.endswith("_R1"):
                for s, item in zip(d["seeds"], d["sources"], strict=True):
                    raw = read(e / item)
                    hits = sum(a["hits"] for a in raw["rows"])
                    pairs = sum(a["pairs"] for a in raw["rows"])
                    if hits / pairs != rows[str(s)]["contacts"]:
                        raise ValueError(item)
                    rows[str(s)].update(hits=hits, pairs=pairs, recall=hits / pairs)
            group[name] = rows
        omega = first["runs"][label]
        rows = copy_fields(omega["metrics"], [a["seed"] for a in omega["seeds"]])
        for row in rows.values():
            if "hits" in row:
                row["recall"] = row["contacts"]
        group["Omega-Net"] = rows
        group["Omega2-Net"] = second["groups"][label]["Ω²-Net"]
        groups[label] = group
    grids = {k: {} for k in ("M4", "L4", "A100-80GB")}

    def put(hw, m, n, row):
        series = grids[hw].setdefault(m, {})
        if str(n) in series:
            raise ValueError((hw, m, n))
        fields = ("status", "stage", "ms", "peak_bytes", "step_ms", "step_peak_bytes", "prep_ms")
        series[str(n)] = {k: row[k] for k in fields if k in row}

    for path in sorted(e.glob("scale*_*.json")):
        tag, model, order = path.stem.split("_")
        if tag not in ("scaleM4", "scaleL4", "scale80"):
            continue
        hw = {"scaleM4": "M4", "scaleL4": "L4", "scale80": "A100-80GB"}[tag]
        for data in read(path):
            if data.get("precision") == "FP32":
                if data["N"] != int(order) or data["model"] != model:
                    raise ValueError(path.name)
                put(hw, model, int(order), data)
    for kernel, key in (("GMT-v1", "scaling"), ("BMH-Net", "bmh_scaling")):
        raw = read(r / (key + ".json"))
        for row in raw.get("gmt", raw.get("rows", [])):
            q = row.get("fixed", row)
            put(
                "M4",
                kernel,
                row["N"],
                dict(ms=q["ms"], peak_bytes=q["peak_mb"] * 2**20, status="forward only"),
            )
    for hw, values in first["systems"].items():
        for q in values["rows"]:
            put("A100-80GB" if hw == "A100" else hw, "Omega-Net", q["N"], q)
    for hw, values in second["grids"].items():
        for n, q in values.items():
            put(hw, "Omega2-Net", n, q)
    return dict(
        author="(c) 2026 Vlad-Andrei Pomirleanu", sources=sources, groups=groups, grids=grids
    )


if __name__ == "__main__":
    d = build()
    PREVIOUS.write_text(json.dumps(d, indent=2, sort_keys=True, allow_nan=False) + "\n")
    print("Sources", len(d["sources"]), "groups", len(d["groups"]))
