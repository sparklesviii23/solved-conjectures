# (c) 2026 Vlad-Andrei Pomirleanu
"""Reconstruct the text, plotting and adversarial checks."""

import copy, re, subprocess
from pathlib import Path
from verify_xi import read, require
from protect import digest
from release_gate import AUTHOR


def public_files():
    for root in Path(".").iterdir():
        if root.name.startswith("."):
            continue
        for p in root.rglob("*") if root.is_dir() else [root]:
            if any(k.startswith(".") or k == "__pycache__" for k in p.parts):
                continue
            if p.is_file():
                yield p


def check_text():
    pattern = re.compile(read("protocol/scan.json")["pattern"])
    vocabulary = re.compile(
        r"(?i)\b(rna|dna|protein|nucleobases?|molecules?|covalent|chiralit(?:y|ies)|nucleotides?|drug|pdb|qm9|rcsb|stems?|biolog\w*)\b"
    )
    authors = []
    hits = []
    for p in public_files():
        if p.suffix in (".pdf", ".png", ".npz"):
            continue
        data = p.read_text()
        if pattern.search(data) or ("src/xi" in p.as_posix() and vocabulary.search(data)):
            hits.append(str(p))
        if p.suffix in (".py", ".cu", ".metal") and AUTHOR not in "\n".join(data.splitlines()[:3]):
            authors.append(str(p))
    if hits or authors:
        raise ValueError(dict(terms=hits, headers=authors))
    return dict(terms=len(hits), headers=len(authors))


def check_plots(folder=Path("figures")):
    from PIL import Image

    out = {}
    pattern = re.compile(read("protocol/scan.json")["pattern"])
    for k in range(1, 5):
        png = sorted(folder.glob(f"fig{k}_xi_*.png"))
        pdf = sorted(folder.glob(f"fig{k}_xi_*_light.pdf"))
        require(len(png) == 2 and len(pdf) == 1)
        require(png[1].with_suffix(".pdf") == pdf[0])
        require(png[0].name.replace("_dark.", "_light.") == png[1].name)
        sizes = set()
        for p in png:
            with Image.open(p) as im:
                sizes.add(im.size)
                require(
                    im.info["Author"] == AUTHOR and all(abs(x - 300) < 0.02 for x in im.info["dpi"])
                )
                require(
                    im.getpixel((1, 1))[:3]
                    == ((20, 22, 24) if "_dark." in p.name else (255, 255, 255))
                )
                im.load()
                out[p.name] = dict(sha256=digest(p), pixels=list(im.size), dpi=list(im.info["dpi"]))
        require(len(sizes) == 1)
        path = pdf[0]

        def output(tool):
            return subprocess.check_output(
                [tool, str(path), *(["-"] if tool == "pdftotext" else [])], text=True
            )

        meta = output("pdfinfo")
        text = output("pdftotext")
        require(AUTHOR in meta and not pattern.search(text + meta))
        fonts = output("pdffonts").splitlines()[2:]
        require(
            fonts
            and all("TrueType" in row and re.search(r"\byes\s+yes\s+yes\s+", row) for row in fonts)
        )
        images = subprocess.check_output(["pdfimages", "-list", str(path)], text=True)
        require(len(images.splitlines()) == 2 and re.search(r"Pages:\s+1\b", meta))
        out[path.name] = dict(sha256=digest(path), embedded_fonts=len(fonts), raster_images=0)
    require(len(out) == 12)
    return out


def injections(complete=True):
    """Mutate copies. Each operation must pass on the corresponding intact record first."""
    import phase, account, partition
    from gate import dense
    from verify_xi import verify_matrix
    import measurements as ms
    from trial import data_for

    names = []

    def inject(label, validator, item, keys, value):
        validator(item)
        v = copy.deepcopy(item)
        parent = v
        for i in keys[:-1]:
            parent = parent[i]
        require(parent[keys[-1]] != value)
        parent[keys[-1]] = value
        try:
            validator(v)
        except (ValueError, RuntimeError, AssertionError, KeyError, TypeError):
            names.append(label)
            return
        raise ValueError(f"Undetected change in {label}")

    cfg = read("protocol/acceptance.json")
    ledger = read("results/modal_ledger.json")
    financial = lambda s: account.verify(s, read("protocol/previous.json"), complete)
    for label, field, value in [
        ("extra worker", "workers", 2),
        ("unclosed container", "containers_after", 1),
        ("reservation change", "reserve", "0.01"),
        ("retry", "retries", 1),
        ("understated charge", "billed_usd", "0"),
    ]:
        inject(label, financial, ledger, ["jobs", 0, field], value)
    inject("resource cost", financial, ledger, ["jobs", 0, "resources", 0, "cost"], "0")
    label = read("protocol/qualified.json")["L4"]
    raw = phase.section(label, "capture")
    validate = lambda r: phase.verify_timing(r, "L4")
    inject("clock sample", validate, raw, ["rows", 0, "graph_ns", 0], -1)
    inject("clock median", validate, raw, ["rows", 1, "graph_ms"], 0.125)
    inject("peak allocation", validate, raw, ["rows", 0, "peak_bytes"], 320 * 2**20)
    inject("incorrect bucket", validate, raw, ["rows", 0, "bucket"], 48)
    inject("eager mismatch", validate, raw, ["rows", 0, "checks", 2], 1e-4)
    for mode, group in [("initial", "val64"), ("fitted", "challenge128")]:
        example = phase.section(label, mode)[group]
        parity = lambda r: phase.verify_case(r, mode, group)
        key = next(iter(example["gradients"]))
        inject(mode + " weight signature", parity, example, ["weights"], "0" * 64)
        inject(mode + " repeated bytes", parity, example, ["signatures", 1], "0" * 64)
        inject(mode + " gradient", parity, example, ["gradients", key], 0.01)
        inject(mode + " output scale", parity, example, ["maxima", "X", 0], 0.0)
        inject(mode + " nonfinite output", parity, example, ["maxima", "X", 1], float("nan"))
    values = phase.section(label, "duality")
    inject("scrambling", phase.verify_duality, values, ["48", "scramble"], False)
    inject("padding", phase.verify_duality, values, ["81", "padding", "X"], 1.0e-6)
    inject("representation", phase.verify_duality, values, ["20", "duality", "X"], 1.0e-6)
    capped = phase.section(label, "gate")["corrected"]
    validate = lambda r: verify_matrix(r, dense()[1])
    inject("capped marginal", validate, capped, ["mass", 0], 1.0)
    inject("capped matrix", validate, capped, ["matrix", 0, 0], 0.85)
    split = read("protocol/scratch.json")
    catalog = read("results/pool.json")
    validate = lambda entry: partition.check(entry, catalog, False)
    inject("split identity", validate, split, ["groups", "test"], split["groups"]["train"])
    inject("stratum boundary", validate, split, ["edges", 1], 81)
    inject("pool signature", validate, split, ["survey"], "0" * 64)
    if complete:
        run = read("results/locked-public-l4/R1_Xi-Net_0.json")["payload"]
        data = data_for("R1", False)
        validate = lambda r: ms.verify_clock(r, cfg, data["train"], data["val"])
        inject("budget", validate, run, ["budget"], 50)
        inject("schedule index", validate, run, ["timeline", 0, 0], -1)
        inject("duration", validate, run, ["timeline", 0, 1], 1)
        inject("selection", validate, run, ["best_step"], 0)
        rows = run["rows"]
        validate = lambda r: ms.verify_rows("R1", r, data["test"])
        inject("coordinate", validate, rows, [0, "coordinates", 0, 0], 1.0e4)
        inject("predicted count", validate, rows, [1, "called"], -1)
        inject("input digest", validate, rows, [0, "input_digest"], "-")
        inject("sheet choice", validate, rows, [0, "sheet"], -1)
        scale = read("results/locked-grid-a100/n256.json")["payload"]
        inject("forward timing", lambda q: ms.verify_grid(q, cfg), scale, ["forward_ns", 0], -1)
    require(len(set(names)) == len(names) >= 12)
    return names
