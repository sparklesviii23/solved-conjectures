# (c) 2026 Vlad-Andrei Pomirleanu
"""Independent acceptance from unrounded errors, signatures, test logs and device timings."""

from pathlib import Path
import math, re
import numpy as np
from compare import signature
from gate import dense
from verify_xi import verify_matrix, read, require
from protect import digest
from xi.model import initialize, count

ROOT = Path("results")
CASES = {s + str(n) for n in (64, 128, 256) for s in ("val", "challenge")}
LOCAL = ("cpu", "mlx", "metal")


def sources():
    return {str(p): digest(p) for p in Path("src/xi").glob("*.py")}


def section(label, key):
    if label in LOCAL:
        if key in ("legacy", "components"):
            path = ROOT / ("inherited" if key == "legacy" else "components") / (label + ".log")
            return path.read_text()
        return read(ROOT / f"{key}_{label}.json")
    result = read(ROOT / label / (key + ".json"))
    require(result["key"] == key and result["duration_ns"] > 0 and result["status"] == "complete")
    return result["output"] if key in ("legacy", "components") else result["payload"]


def test_count(log):
    m = re.findall(r"(\d+) passed", log)
    require(len(m) == 1 and not re.search(r"\b(error|failed|skipped|xfailed|xpassed)\b", log, re.I))
    return int(m[0])


def verify_case(report, mode, name, local=False):
    ref = dict(np.load(ROOT / f"{mode}_{name}.npz"))
    weights = (
        initialize(int(name.startswith("challenge")))
        if mode == "initial"
        else dict(np.load(ROOT / "fitted.npz"))
    )
    require(report["weights"] == signature(weights) and report["reference"] == signature(ref))
    require(len(report["signatures"]) == 3 and len(set(report["signatures"])) == 1)
    require(bool(re.fullmatch(r"[a-f0-9]{64}", report["signatures"][0])))
    if local:
        require(report["reference"] == report["signatures"][0])
    require(report["repeat"] == [True, True] and report["pass_strict"])
    require(not report["failed_outputs"] and not report["failed_gradients"])
    require(set(report["maxima"]) == set(ref) and set(report["gradients"]) == set(weights))
    require(set(report["outputs"]) == {k for k in ref if not k.startswith("g_")})
    for key, v in ref.items():
        scale, difference = report["maxima"][key]
        require(math.isfinite(difference) and difference >= 0 and np.isfinite(v).all())
        require(float(np.max(np.abs(v))) == scale)
        if not scale or np.issubdtype(v.dtype, np.integer):
            require(difference == 0.0)
            err = 0.0
        else:
            err = difference / scale
        recorded = report["gradients"][key[2:]] if key.startswith("g_") else report["outputs"][key]
        require(err == recorded and err < 1.0e-5)
        if local:
            require(err == 0.0)
    require(report["max_gradient"] == max(report["gradients"].values()))
    return dict(output=max(report["outputs"].values()), gradient=report["max_gradient"])


def verify_timing(r, device):
    require(device.split("-")[0] in r["device"]["device"] and r["device"]["precision"] == "FP32")
    require(r["parameters"] == count(initialize()) and r["arena_bytes"] > 0)
    require([(v["n"], v["bucket"]) for v in r["rows"]] == [(20, 32), (48, 64)])
    times = {}
    for x in r["rows"]:
        require(
            len(x["checks"]) == 5 and all(math.isfinite(y) and 0 <= y < 1e-6 for y in x["checks"])
        )
        require(x["max_abs"] == max(x["checks"]) and x["buckets"] in (1, 2))
        for mode, length in (("eager", 5), ("graph", 41)):
            raw = x[mode + "_ns"]
            require(len(raw) == length and all(isinstance(t, int) and t > 0 for t in raw))
            require(x[mode + "_ms"] == float(np.median(raw) * 1.0e-6))
        if device == "L4":
            require(x["graph_ms"] < 8.0 and 0 < x["peak_bytes"] < 320 * 2**20)
        times[str(x["n"])] = dict(
            eager=x["eager_ms"],
            replay=x["graph_ms"],
            high=max(x["graph_ns"]) * 1.0e-6,
            p95=float(np.quantile(x["graph_ns"], 0.95) * 1.0e-6),
            peak=x["peak_bytes"] / 2**20,
            absolute=x["max_abs"],
        )
    return times


def verify_duality(data):
    require(set(data) == {"20", "32", "48", "57", "81"})
    out = {}
    for n, r in data.items():
        require(r["scramble"] is True)
        row = {}
        for key in ("duality", "padding") if int(n) <= 64 else ("padding",):
            z = r[key]
            require(set(z) == set(dict(np.load(ROOT / "initial_val64.npz"))))
            require(all(0 <= v < 1.0e-6 and math.isfinite(v) for v in z.values()))
            row[key] = dict(
                gradient=max(v for k, v in z.items() if k.startswith("g_")),
                output=max(v for k, v in z.items() if not k.startswith("g_")),
            )
        out[n] = row
    return out


def evaluate(label, device):
    expected = read("protocol/acceptance.json")
    reference = sources()
    if label in LOCAL:
        require(label == device and read(ROOT / "components" / (label + ".json")) == reference)
    else:
        require(
            read(ROOT / label / "source.json") == reference
            and read(ROOT / label / "plan.json")["gpu"] == device
        )
    legacy = test_count(section(label, "legacy"))
    components = test_count(section(label, "components"))
    require(legacy == 85 and components == expected["tests"])
    raw, capped = dense()
    gate = section(label, "gate")
    a, b = verify_matrix(gate["literal"], raw)
    c, d = verify_matrix(gate["corrected"], capped)
    require(b > 0.5198 and d <= 0.500001)
    result = dict(
        label=label,
        legacy=legacy,
        components=components,
        literal=b,
        capped=d,
        literal_error=a,
        capped_error=c,
        duality=verify_duality(section(label, "duality")),
    )
    for mode in ("initial", "fitted"):
        group = section(label, mode)
        require(set(group) == CASES)
        result[mode] = {k: verify_case(group[k], mode, k, device == "metal") for k in sorted(group)}
    if label not in LOCAL:
        result["timings"] = verify_timing(section(label, "capture"), device)
    return result


def accepted():
    labels = read("protocol/qualified.json")
    require(set(labels) == {*LOCAL, "L4", "A100-80GB"} and len(set(labels.values())) == 5)
    require(740000 <= count(initialize()) <= 765000)
    return {device: evaluate(label, device) for device, label in labels.items()}
