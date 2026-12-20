# (c) 2026 Vlad-Andrei Pomirleanu
import hashlib, json, sys
from pathlib import Path

base = Path(__file__).resolve().parents[2]
old = base / "omega-net"


def digest(path):
    with path.open("rb") as f:
        return hashlib.file_digest(f, "sha256").hexdigest()


def previous():
    records = {}
    for file, folder, count in [
        (old / "SHA256SUMS", old, 558),
        (
            old / "protocol/protected.sha256",
            base.parent / "math/gauge-multipole-tensor",
            101,
        ),
    ]:
        rows = dict(line.split("  ", 1)[::-1] for line in file.read_text().splitlines())
        if len(rows) != count:
            raise ValueError(file.name)
        for key, h in rows.items():
            if digest(folder / key) != h:
                raise ValueError(key)
        records[file.name] = [len(rows), digest(file)]
    for task in ("A", "D", "R1", "R2"):
        actual = digest(base / "kbc-net/data/jobs" / (task + ".pkl"))
        if (
            actual
            != json.loads(
                (
                    old / "protocol" / ("public.json" if task.startswith("R") else "design.json")
                ).read_text()
            )[task]
        ):
            raise ValueError(task)
        records[task] = actual
    root = base / "omega2-net"
    if records != json.loads((root / "results/start.json").read_text()) or records != json.loads(
        (root / "results/end.json").read_text()
    ):
        raise ValueError("Reference set changed")
    lock = root / "results/omega2_code_lock/sha256_before_runs.txt"
    if digest(lock) != "8fde77b23a6aa68d17d20e8743af47ce1c047062b8b764fc59091042389a25db":
        raise ValueError("Reference lock")
    for line in lock.read_text().splitlines():
        h, key = line.split("  ", 1)
        if digest(root / key) != h:
            raise ValueError(key)
    records["omega2"] = {
        str(p.relative_to(root)): digest(p)
        for p in sorted(root.rglob("*"))
        if p.is_file()
        and ".cache" not in p.parts
        and "__pycache__" not in p.parts
        and p.name != ".DS_Store"
    }
    return records


AUTHOR = "(c) 2026 Vlad-Andrei Pomirleanu"
XI = base / "xi-net"
SOURCE = base / "kbc-net"
LOCK = XI / "results/xi_code_lock/sha256_before_runs.txt"
ARCHIVE = XI / "RELEASE.sha256"


def verify_list(file, root, expected, size):
    if digest(file) != expected:
        raise ValueError("Reference inventory mismatch")
    rows = [line.split("  ", 1) for line in file.read_text().splitlines()]
    if len(set(k for _, k in rows)) != len(rows) or len(rows) != size:
        raise ValueError("Reference count")
    for h, k in rows:
        if digest(root / k) != h:
            raise ValueError(k)
    return dict(count=len(rows), sha256=expected)


def check(full=True):
    lock = verify_list(
        LOCK, XI, "9529b61591b925fbe6afebc7831daf98861d2ec129f7d45cb8f059a8a1743db8", 158
    )
    if full:
        verify_list(
            ARCHIVE, XI, "40c3383529c4e8bc151735f132204ad8fa131842c8a4bd5df93cf59311b246da", 809
        )
    ref = previous()
    if len(ref["omega2"]) != 487:
        raise ValueError("Preceding release count")
    for name in ("start", "end"):
        if json.loads((XI / "results" / (name + ".json")).read_text()) != ref:
            raise ValueError("Reference change")
    return dict(
        author=AUTHOR, earlier=ref, xi=lock, release=digest(ARCHIVE), counts=[663, 487, 158]
    )


if __name__ == "__main__":
    r = check()
    print("Verified", r["counts"], "and 809 release entries")
    if len(sys.argv) > 1:
        with Path(sys.argv[1]).open("x") as f:
            json.dump(r, f, indent=2, sort_keys=True)
