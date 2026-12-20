# (c) 2026 Vlad-Andrei Pomirleanu
import hashlib, json, os, sys
from pathlib import Path
from protect import digest, check

LOCK = Path("results/omega2_code_lock/sha256_before_runs.txt")


def files():
    paths = []
    for root in (
        "src",
        "scripts",
        "tests",
        "protocol",
        "base/src",
        "base/tests",
        "base/protocol",
        "controls",
    ):
        paths.extend(
            p
            for p in Path(root).rglob("*")
            if p.is_file() and p.suffix in (".py", ".json", ".sha256", ".cu")
        )
    paths.extend(Path("results").glob("*.npz"))
    return sorted(paths)


def manifest():
    return "".join(f"{digest(p)}  {p.as_posix()}\n" for p in files())


def verify():
    if manifest() != LOCK.read_text():
        raise RuntimeError("Source or input change")
    return digest(LOCK)


def verify_local():
    stamp = verify()
    if check() != json.loads(Path("results/start.json").read_text()):
        raise RuntimeError("Reference change")
    return stamp


def lock():
    from phase import evaluate
    from account import verify as account

    def read(name):
        return json.loads(Path(name).read_text())

    account(read("results/modal_ledger.json"), read("protocol/previous.json"))
    devices = read("protocol/qualified.json")
    if len(devices) != 5:
        raise ValueError("coverage")
    sources = {str(p): digest(p) for p in Path("src/omega2").glob("*.py")}
    for d, label in devices.items():
        if label in ("cpu", "mlx", "metal"):
            if d != label:
                raise ValueError("local path")
        else:
            folder = Path("results", d)
            if (
                read(folder / "plan.json")["gpu"] != label
                or read(folder / "source.json") != sources
            ):
                raise ValueError("qualification source or hardware")
        if not evaluate(d)["passed"]:
            raise ValueError(d)
    if set(read("protocol/qualified.json").values()) != {"cpu", "mlx", "metal", "L4", "A100-80GB"}:
        raise ValueError("coverage")
    LOCK.parent.mkdir(parents=True, exist_ok=True)
    with LOCK.open("x") as f:
        f.write(manifest())
    print(verify_local())


if __name__ == "__main__":
    if sys.argv[1:] == ["freeze"]:
        lock()
    else:
        print(verify_local())
