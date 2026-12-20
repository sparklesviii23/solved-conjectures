"""Verify the publication against immutable inputs and individual job results."""

import argparse
import re
import subprocess
from pathlib import Path
from urllib.parse import unquote, urlsplit

from collect import PLAN, ROOT, collect, read, require
from decisions import derive
from lock import digest, originals, verify
from PIL import Image, ImageChops, ImageColor
from report import build

ART = Path("figures")
NAMES = ("benchmark", "public", "scaling", "systems")
DOCUMENTS = ("MATHEMATICS.md", "README.md", "RESULTS_OMEGA.md", "handoff.md", "research.md")
FIXED = ("pyproject.toml", ".gitignore", *DOCUMENTS)
FOLDERS = (
    "figures",
    "protocol",
    "references",
    "results",
    "scripts",
    "src",
    "tests",
    "range_study",
    "example",
    "precision",
    "dist",
)
EXTENSIONS = {".json", ".md", ".toml", ".py", ".pdf", ".png", ".npz", ".sha256", ".whl"}
IGNORE = {"__pycache__", ".DS_Store", ".pytest_cache", ".ruff_cache"}
BUILD_METADATA = Path("src/omega_net_geometry.egg-info")


def files():
    paths = set(map(Path, FIXED))
    for root in FOLDERS:
        for path in Path(root).rglob("*"):
            if IGNORE.intersection(path.parts) or path.is_relative_to(BUILD_METADATA):
                continue
            require(not path.is_symlink(), "no links in publication")
            if path.is_file():
                require(path.suffix in EXTENSIONS, "unexpected publication file " + str(path))
                paths.add(path)
    return sorted(paths)


def references(original, evaluation):
    if original:
        original = original.resolve()
        require(originals(original) == read(ROOT / "lock/before.json")["protected"], "protection")
        for record, key in [
            (PLAN / "kbc_summary.json", "source_sha256"),
            (ROOT / "legacy/tests.json", "sources"),
        ]:
            for path, h in read(record)[key].items():
                require(digest(original / path) == h, "source " + path)
        print("Original models, reports and legacy tests verified")
    if evaluation:
        evaluation = evaluation.resolve()
        for name in (
            "benchmarks",
            "design",
            "scaling",
            "public",
            "modal_ledger",
            "pdb_rna_splits",
            "mol3d_splits",
        ):
            folder = "data" if name.endswith("_splits") else "results"
            require(
                digest(evaluation / folder / (name + ".json")) == digest(PLAN / (name + ".json")),
                name,
            )
        for path, h in read(PLAN / "kbc_parity.json")["source_sha256"].items():
            require(digest(evaluation / "results" / path) == h, "archived parity " + path)
        for task in ("A", "D", "R1", "R2"):
            expected = read(PLAN / ("public.json" if task.startswith("R") else "design.json"))[task]
            require(digest(evaluation / "data/jobs" / (task + ".pkl")) == expected, "input " + task)
        print("Archived controls, split records, parity and inputs verified")


def pdf_text(file):
    return subprocess.check_output(["pdftotext", "-enc", "UTF-8", str(file), "-"], text=True)


def figures(directory, names=NAMES):
    for slug in names:
        stem = directory / ("omega_" + slug)
        dims = set()
        for theme, bg in (("dark", "#141618"), ("light", "#FFFFFF")):
            file = Path(str(stem) + "_" + theme + ".png")
            with Image.open(file) as im:
                im.verify()
            with Image.open(file) as im:
                require(im.format == "PNG", file)
                rgb = im.convert("RGB")
                require(all(abs(v - 300) < 0.01 for v in im.info["dpi"]), str(file) + " DPI")
                require(rgb.width >= 3500 and rgb.height >= 2500, "canvas dimensions")
                dims.add(rgb.size)
                bg = ImageColor.getrgb(bg)
                bounds = ImageChops.difference(rgb, Image.new("RGB", rgb.size, bg)).getbbox()
                require(bounds is not None, "visible ink")
                l, t, r, b = bounds
                require(min(l, t, rgb.width - r, rgb.height - b) > 26, str(file) + " margins")
                require(rgb.getpixel((1, 1)) == bg, str(file) + " background")
                require("Author" not in im.info, str(file) + " metadata")
                palette = {color for _, color in rgb.getcolors(1 << 19)}
                colors = ["#9363F6", "#2E86FF", "#E83E8C", "#FF6B2B", "#00C49A"]
                for color in colors:
                    require(ImageColor.getrgb(color) in palette, str(file) + " " + color)
                require(len(palette) >= 100, "nontrivial rendering")
        require(len(dims) == 1, "matching PNG geometry")
        pdf = Path(str(stem) + "_light.pdf")
        raw = pdf.read_bytes()
        require(raw.startswith(b"%PDF-") and b"/Subtype /Image" not in raw, "vector " + slug)
        require(len(re.findall(rb"/Type\s*/Page\b", raw)) == 1, "one page " + slug)
        content = pdf_text(pdf)
        require("omega_summary.json" in content and "Ω-Net" in content, "source and title " + slug)
        fonts = subprocess.check_output(["pdffonts", str(pdf)], text=True).splitlines()[2:]
        require(
            fonts and all(re.search(r"\byes\s+yes\s+yes\b", l) for l in fonts), "embedded fonts"
        )
        print(slug, next(iter(dims)), "300 DPI, paired themes, single vector page")


def content_check(paths, pattern=None, partial=False):
    text_files = 0
    links = 0
    author = read(PLAN / "acceptance.json")["author"]
    strict = re.compile(pattern, re.I) if pattern else None
    local = re.compile(r"(?i)(?:file:" + r"/{2,}|/(?:Users|home)/[^/\s]+/|[A-Z]:\\Users\\)")
    for file in paths:
        require(file.is_file() and not file.is_symlink(), str(file) + " regular file")
        if file.suffix == ".whl":
            from distribution import EXPECTED, verify_wheel

            require(file == EXPECTED, "wheel name")
            verify_wheel(file, strict)
            continue
        if file.suffix in {".npz", ".png"}:
            continue
        if file.suffix == ".json":
            read(file)
        text = pdf_text(file) if file.suffix == ".pdf" else file.read_text()
        text_files += 1
        require(not local.search(text), str(file) + " absolute location")
        if strict:
            require(not strict.search(text), str(file) + " excluded term")
        if file.suffix == ".md":
            require(author in text, str(file) + " author")
            for m in re.finditer(r"\]\(([^)]+)\)", text):
                url = urlsplit(m[1])
                if url.scheme:
                    require(url.scheme == "https", str(file) + " protocol")
                elif url.path or url.fragment:
                    p = (file.parent / unquote(url.path)).resolve() if url.path else file.resolve()
                    if partial and p.is_relative_to(Path.cwd()) and not p.is_file():
                        print("Pending", m[1])
                        continue
                    require(
                        p.is_relative_to(Path.cwd()) and p.is_file(), str(file) + " link " + m[1]
                    )
                    if url.fragment:
                        require(p.suffix == ".md", "heading target " + m[1])
                        headings = re.findall(r"^#{1,6} +(.+)$", p.read_text(), re.M)
                        slugs = {
                            re.sub(r"[^\w -]", "", h.lower()).replace(" ", "-") for h in headings
                        }
                        require(unquote(url.fragment) in slugs, str(file) + " heading " + m[1])
                    links += 1
    print(text_files, "text or vector records,", links, "internal links checked")


def rederive():
    summary = collect()
    import json

    summary = json.loads(json.dumps(summary, allow_nan=False))
    require(summary == read(ROOT / "omega_summary.json"), "recomputed summary")
    choices = derive(summary)
    require(choices == read(ROOT / "omega_decisions.json"), "recomputed comparisons")
    require(Path("RESULTS_OMEGA.md").read_text() == build(summary, choices), "regenerated report")
    from record import update

    update(summary, choices, check=True)
    require(
        summary["ledger"]["containers"] == 0 and not summary["ledger"]["pending"], "final resources"
    )
    expected = set()
    for name in NAMES:
        expected.update(
            ART / ("omega_" + name + "_" + tail) for tail in ("dark.png", "light.png", "light.pdf")
        )
    require(expected == set(p for p in ART.iterdir() if p.name not in IGNORE), "figure list")
    fileset = files()
    from distribution import EXPECTED

    require(EXPECTED in fileset, "wheel file")
    require(
        {p for p in fileset if p.suffix == ".npz"}
        == {Path("references") / name for name in summary["certificate"]["references"]}
        | {Path("example/references") / name for name in summary["certificate"]["references"]}
        | {
            Path("example/weights.npz"),
            Path("references") / summary["certificate"]["observations"]["name"],
        },
        "published reference inventory",
    )
    print("Recomputed summaries from raw records and", len(choices["checks"]), "numerical checks")
    return fileset


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--original", type=Path)
    parser.add_argument("--evaluation", type=Path)
    parser.add_argument("--reject")
    parser.add_argument("--partial", action="store_true")
    args = parser.parse_args()
    print("Code lock", verify())
    references(args.original, args.evaluation)
    if args.partial:
        collect(True)
        directory = Path(".cache/figures")
        figures(
            directory,
            [name for name in NAMES if (directory / ("omega_" + name + "_light.pdf")).exists()],
        )
        targets = [p for p in files() if p.is_file()]
    else:
        targets = rederive()
        figures(ART)
    content_check(targets, args.reject, args.partial)
    print("Verified", len(targets), "files")


if __name__ == "__main__":
    main()
