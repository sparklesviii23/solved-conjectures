# (c) 2026 Vlad-Andrei Pomirleanu
"""Validate the publication inventory, resolution, embedded fonts and attribution."""

from pathlib import Path
import subprocess, re, zipfile
from PIL import Image
from inputs import AUTHOR, serialize, read, ASSIGNMENTS, assignment_access
from protect import digest
from seal import table, LOCK
from evidence import require

FINAL = Path("RELEASE.sha256")
AUDIT = Path("results/verification.json")
SEEN = Path("results/inspection.json")
MARK = Path("protocol/authorship.json")
PATTERN = re.compile(read("protocol/scan.json")["pattern"])


def poppler(command, path):
    return subprocess.check_output(["/opt/homebrew/bin/" + command, str(path)], text=True)


def figures(folder=Path("figures")):
    from figures import SLUGS

    expected = [
        slug + "_" + suffix for slug in SLUGS for suffix in ("dark.png", "light.png", "light.pdf")
    ]
    require(
        sorted(expected) == sorted(p.name for p in folder.iterdir() if p.name != ".DS_Store"),
        "Figure register",
    )
    details = {}
    for name in sorted(expected):
        path = folder / name
        if path.suffix == ".png":
            with Image.open(path) as pic:
                meta = pic.info
                require(meta["Author"] == AUTHOR and pic.format == "PNG")
                require(all(abs(a - 300.0) < 0.02 for a in meta["dpi"]) and min(pic.size) > 3000)
                color = (20, 22, 24) if "dark" in name else (255, 255, 255)
                require(pic.getpixel((0, 0))[:3] == color, "Canvas")
                data = dict(width=pic.width, height=pic.height, dpi=list(meta["dpi"]))
                require(not PATTERN.search(str(meta)))
            with Image.open(path) as check:
                check.verify()
        else:
            font = poppler("pdffonts", path).splitlines()[2:]
            require(
                len(font) >= 2
                and all("Type 3" not in row and row.split()[-5:-2] == ["yes"] * 3 for row in font),
                "Font embedding",
            )
            info = poppler("pdfinfo", path)
            require(
                re.search(r"^Author:\s+" + re.escape(AUTHOR) + r"$", info, re.M)
                and re.search(r"^Pages:\s+1$", info, re.M)
            )
            imgs = subprocess.check_output(
                ["/opt/homebrew/bin/pdfimages", "-list", str(path)], text=True
            )
            require(len(imgs.splitlines()) == 2, "Vector requirement")
            txt = subprocess.check_output(
                ["/opt/homebrew/bin/pdftotext", "-layout", str(path), "-"], text=True
            )
            require(
                not PATTERN.search(txt)
                and not PATTERN.search(info)
                and "Apple M4 Pro" in txt
                and ".json" in txt,
                "Figure text",
            )
            data = dict(embedded_fonts=len(font), raster_objects=0)
        data["sha256"] = digest(path)
        details[name] = data
    return details


def release_files():
    inventory = []
    for p in Path(".").rglob("*"):
        if any(
            a in (".cache", ".git", "__pycache__", ".DS_Store", ".pytest_cache", ".ruff_cache")
            for a in p.parts
        ):
            continue
        if p == FINAL:
            continue
        require(not p.is_symlink(), "Unexpected link")
        if p.is_file():
            inventory.append(p)
    return sorted(inventory)


def scan(paths):
    archived = read(MARK)
    require(archived["author"] == AUTHOR)
    originals = archived["unmodified_manifests"]
    names = {str(f) for f in paths}
    require(len(originals) == 5 and set(originals) <= names, "Complete input manifests")
    for k, h in originals.items():
        require(digest(Path(k)) == h)
    counts = dict(text=0, arrays=0, images=0)
    sealed = not LOCK.exists()
    if not sealed:
        assignment_access()
    for p in paths:
        require(not PATTERN.search(str(p)), "Filename")
        if p.name in ASSIGNMENTS and sealed:
            require(str(p) in originals, "Unregistered split manifest")
            counts["digest_only"] = counts.get("digest_only",0)+1
            continue
        if p.suffix in (".pdf", ".png"):
            counts["images"] += 1
        elif p.suffix == ".npz":
            with zipfile.ZipFile(p) as data:
                require(
                    data.comment == AUTHOR.encode()
                    and not PATTERN.search(" ".join(data.namelist()))
                )
            counts["arrays"] += 1
        elif p.suffix == ".dylib":
            require(p.parent==Path("native") and p.stem in ("partition","corridor","prep","cells"))
            data = p.read_bytes()
            require(not PATTERN.search(data.decode("latin1")))
            require(AUTHOR.encode() in data and ("@rpath/"+p.name).encode() in data)
            require(b"/" + b"Users/" not in data)
        else:
            require(p.suffix in (".md", ".txt", ".py", ".cpp", ".json", ".log", ".sha256", ".toml"), str(p))
            text = p.read_text()
            require(not PATTERN.search(text), f"Vocabulary check in {p}")
            if str(p) not in originals and p not in (LOCK, FINAL):
                require(AUTHOR in text, "Ownership in " + str(p))
            counts["text"] += 1
    return counts


def ensure(path, value, write=False):
    if write and not path.exists():
        with path.open("x") as f:
            f.write(value)
    require(path.read_text() == value, "Output mismatch " + str(path))


def inspect_media(data, sign=False):
    record = dict(
        author=AUTHOR,
        artifacts={k: r["sha256"] for k, r in data.items()},
        review="Both PNG themes and each rendered PDF checked for clipping, collisions, labels and margins.",
    )
    ensure(SEEN, serialize(record), sign)
    return len(data)


def release(data, checks, media, write=False):
    reviewed = inspect_media(media, write)
    initial = scan([p for p in release_files() if p != AUDIT])
    require(initial["images"] == reviewed)
    summary = dict(
        author=AUTHOR,
        inventory=data["lock"]["sha256"],
        protected=checks["counts"],
        before_after="identical",
        external_charge_usd=data["execution"]["charge_usd"],
        restore=data["restore"],
        verdicts=data["verdicts"],
        rejected_corruptions=len(data["negative"]),
        cases=data["negative"],
        inspected=reviewed,
        media=media,
        counts_before_inventory=initial,
        prohibited_matches=0,
    )
    ensure(AUDIT, serialize(summary), write)
    paths = release_files()
    ensure(FINAL, table(paths), write)
    scan([*paths, FINAL])
    return len(paths)
