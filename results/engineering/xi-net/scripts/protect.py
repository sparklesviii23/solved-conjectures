# (c) 2026 Vlad-Andrei Pomirleanu
import hashlib, json, sys
from pathlib import Path

base = Path(__file__).resolve().parents[2]
old = base / "omega-net"


def digest(path):
    with path.open("rb") as f:
        return hashlib.file_digest(f, "sha256").hexdigest()


def check():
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


if __name__ == "__main__":
    data = check()
    print("663 original digests,", len(data["omega2"]), "second revision files verified")
    if len(sys.argv) > 1:
        with Path(sys.argv[1]).open("x") as out:
            json.dump(data, out, indent=2)
