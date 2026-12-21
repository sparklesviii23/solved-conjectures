# (c) 2026 Vlad-Andrei Pomirleanu
"""Read-only inventory. Match the historical tree convention, including link targets."""
import hashlib
import os
import stat
from pathlib import Path
from common import AUTHOR, ROOT, LOCK, OUT, read, record, digest

BASE = ROOT.parent
V4 = BASE / "theta-net-v4"
LEGACY = ("planar-trimul-paper", "kbc-net-release", "omega-net", "omega2-net",
          "xi-net", "sigma-net", "theta-net", "theta-net-v2", "theta-net-v3")
PIN = ROOT / "protocol/protected.json"

def pins():
    previous = read(V4 / "protocol/custody.json")["trees"]
    assert set(previous) == set(LEGACY)
    paths = ["results/theta_v4_code_lock/sha256_before_runs.txt", "protocol/data_manifest.sha256"]
    return dict(author=AUTHOR, prior=previous, v4={p:digest(V4 / p) for p in paths},
                v4_scope="All frozen measurement sources, qualification records and registered data",
                previous_root=digest(V4 / "protocol/custody.json"))

def archive(task):
    if task == "Scratch":
        return BASE / "xi-net/.cache/holdout.pkl"
    if task != "R1":
        raise KeyError(task)
    p, = BASE.glob("kbc-*-eval/data/jobs/R1.pkl")
    return p

def roster():
    assert LOCK.exists()
    ids = {}
    for line in (ROOT / "protocol/data_manifest.sha256").read_text().splitlines():
        if line.startswith("#"):
            continue
        ref, path = line.split("  ", 1)
        p = archive(path[1:]) if path.startswith("@") else ROOT / path
        if path in ids or digest(p) != ref:
            raise ValueError(f"Data identity {path}")
        ids[path] = ref
    assert len(ids) == 12
    return ids

def tree(folder, capture=False, historical=False):
    total = links = files = 0
    root = hashlib.sha256()
    members = {}
    whole=hashlib.sha256()
    extra={}
    for base, ds, fs in os.walk(folder):
        ds.sort()
        syms = [s for s in ds if os.path.islink(os.path.join(base,s))]
        for name in sorted(syms + fs):
            path = Path(base) / name
            key = path.relative_to(folder).as_posix()
            raw = key.encode()
            try:
                meta = path.lstat()
                if stat.S_ISLNK(meta.st_mode):
                    val = "L" + hashlib.sha256(os.readlink(path).encode()).hexdigest()
                    links += 1
                elif stat.S_ISREG(meta.st_mode):
                    val = "F" + digest(path)
                    total += meta.st_size
                    files += 1
                else:
                    continue
            except FileNotFoundError:
                if not capture:
                    raise
                continue
            if capture:
                members[key] = (val, meta.st_size)
            encoded=len(raw).to_bytes(4,"big") + raw + val.encode()
            whole.update(encoded)
            if historical and name==".DS_Store" and val.startswith("F"):
                extra[key]=dict(bytes=meta.st_size,sha256=val[1:])
            else:
                root.update(encoded)
    if not files:
        raise ValueError("Empty inventory")
    if historical:
        live=dict(files=files,bytes=total,links=links,sha256=whole.hexdigest(),metadata=extra)
        files-=len(extra)
        total-=sum(v["bytes"] for v in extra.values())
        return dict(files=files,bytes=total,links=links,sha256=root.hexdigest()),live
    return dict(files=files, bytes=total, links=links, sha256=root.hexdigest()), members

def validate(base, item, expected=None):
    f = base / item
    if expected is not None and digest(f) != expected:
        raise ValueError("Prior manifest changed")
    n = 0
    seen = set()
    for entry in f.read_text().splitlines():
        if not entry or entry.startswith("#"):
            continue
        h, name = entry.split(maxsplit=1)
        name = name.removeprefix("*")
        if name in seen or len(h) != 64 or digest(base / name) != h:
            raise ValueError(f"Historical checksum mismatch in {item}")
        seen.add(name)
        n += 1
    if n < 1:
        raise ValueError("No rows checked")
    return n

def verify(tag, store=True):
    assert LOCK.exists() and pins() == read(PIN)
    pin = read(PIN)
    trees = {}
    complete = {}
    previous = OUT/"preflight_stop"
    first=previous/"theta_tok_code_lock/sha256_before_runs.txt"
    if digest(first)!=read(ROOT/"protocol/enrollment_history.json")["lock"]:
        raise ValueError("Stopped enrollment changed")
    for line in first.read_text().splitlines():
        if line.startswith("#"):
            continue
        value,key=line.split("  ",1)
        p=previous/"source"/key
        if key.startswith("results/phase1/"):
            p=previous/key.removeprefix("results/")
        if digest(p if p.exists() else ROOT/key)!=value:
            raise ValueError("Enrollment history mismatch "+key)
    for name, old in pin["prior"].items():
        folder = BASE / name
        snapshot, complete[name] = tree(folder,historical=True)
        if any(old[key] != value for key, value in snapshot.items()):
            raise ValueError(f"Protected bytes changed in {name}")
        counts = []
        for i, item in enumerate(old["inventories"]):
            root = folder
            if name == "kbc-net-release":
                root = folder / ("results/engineering/kbc-net" if not i else "staged/results/engineering/kbc-net")
            count = validate(root, item["manifest"], item["sha256"])
            if count != item["rows"]:
                raise ValueError(f"Prior roster changed in {name}")
            counts.append(count)
        trees[name] = dict(snapshot, manifest_rows=counts)
        print(name, snapshot["files"], snapshot["sha256"][:12], flush=True)
    v4 = {p:validate(V4, p, h) for p, h in pin["v4"].items()}
    public=V4/"RELEASE.sha256"
    public_rows=validate(V4,"RELEASE.sha256") if public.is_file() else 0
    snapshot, members = tree(V4, True)
    ids = roster()
    baseline = ROOT / ".work/v4_before.json"
    if tag == "before" and store:
        record(baseline, dict(members=members))
    delta = {}
    if baseline.is_file():
        orig = read(baseline)["members"]
        keys = set(members) & set(orig)
        changed = [p for p in keys if list(members[p]) != orig[p]]
        delta = dict(new=len(set(members)-set(orig)), removed=len(set(orig)-set(members)),
                     changed=len(changed), changed_file_bytes=sum(members[k][1] for k in changed))
    ans = dict(trees=trees, complete=complete, v4_locked=v4, v4_full=snapshot, v4_concurrent=delta,
               v4_public_rows=public_rows, v4_public=digest(public) if public_rows else None,
               protected_changed_bytes=0, data_entries=len(ids), lock=digest(LOCK))
    if store:
        record(OUT / "custody" / (tag + ".json"), ans)
    print("Frozen inventories verified", v4, delta, flush=True)
    return ans
