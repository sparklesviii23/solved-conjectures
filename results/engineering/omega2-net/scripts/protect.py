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
                    old
                    / "protocol"
                    / ("public.json" if task.startswith("R") else "design.json")
                ).read_text()
            )[task]
        ):
            raise ValueError(task)
        records[task] = actual
    return records


if __name__ == "__main__":
    data = check()
    print(data)
    if len(sys.argv) > 1:
        with Path(sys.argv[1]).open("x") as out:
            json.dump(data, out, indent=2)
