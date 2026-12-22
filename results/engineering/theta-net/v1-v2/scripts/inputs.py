# (c) 2026 Vlad-Andrei Pomirleanu
"""Read only the requested partition from a digest-checked archive."""

import json, pickle, hashlib
from pathlib import Path
from protect import AUTHOR, XI, SOURCE, digest
import numpy as np
from omega.guards import install

install()

SETS = ("A", "D", "R1", "Scratch", "R2")
REGISTER = Path("protocol/inputs.json")
ARCHIVES = {k: SOURCE / "data/jobs" / (k + ".pkl") for k in SETS if k != "Scratch"} | {
    "Scratch": XI / ".cache/holdout.pkl"
}


ASSIGNMENTS = frozenset(("scratch.json","pdb_rna_splits.json","mol3d_splits.json"))


def assignment_access():
    from seal import LOCK,verify
    if not LOCK.is_file():
        raise ValueError("Assignment manifest requires the verified source inventory")
    return verify()


def read(p):
    if Path(p).name in ASSIGNMENTS:
        assignment_access()

    def invalid(_):
        raise ValueError("Nonfinite JSON")

    def unique(entries):
        result = dict(entries)
        if len(result) != len(entries):
            raise ValueError("Repeated key")
        return result

    return json.loads(Path(p).read_text(), parse_constant=invalid, object_pairs_hook=unique)


def serialize(data):
    return json.dumps(data, indent=2, sort_keys=True, allow_nan=False) + "\n"


def manifest():
    frozen = read(XI / "results/holdout.json")
    if digest(Path("protocol/scratch.json")) != frozen["manifest"]:
        raise ValueError("Scratch assignment")
    entries = {}
    for task, p in ARCHIVES.items():
        key = digest(p)
        if task == "Scratch":
            good = frozen["sha256"]
        else:
            good = read("protocol/" + ("design" if task in ("A", "D") else "public") + ".json")[
                task
            ]
        if key != good:
            raise ValueError(task)
        entries[task] = key
    return dict(
        author=AUTHOR,
        archives=entries,
        scratch=frozen["manifest"],
        public={p.name: digest(p) for p in Path("core/protocol").glob("*splits.json")},
    )


# Byte offsets below apply only to the registered digests. Cut each stream before
# the first held-out record. The reversed R2 layout needs only shared schema symbols.
_PREFIX = {
    "A": (39962625, 39962681),
    "D": (16720031, 16720087),
    "R1": (18326114, 18330901),
    "Scratch": (8407389, 8462205),
}


def development_stream(task, file):
    import io, struct

    if task == "R2":
        file.seek(10210706)
        body = file.read()
        if not body.startswith(b"\x8c\x03val"):
            raise ValueError("Invalid archive boundary")
        reader = pickle._Unpickler(io.BytesIO(b"\x80\x04}(" + body))
        reader.memo = dict.fromkeys(range(15532))
        reader.memo.update(
            {
                4: "N",
                5: "feats",
                8: np._core.multiarray._reconstruct,
                11: np.ndarray,
                13: b"b",
                21: np.dtype("<f4"),
                26: "M",
                33: "X",
                40: "chords",
                47: np.dtype("<i8"),
                51: "matching",
                58: np.dtype("<i8"),
                62: "id",
            }
        )
        return reader.load()
    frame, end = _PREFIX[task]
    body = bytearray(file.read(end))
    if len(body) != end or body[frame] != 0x95:
        raise ValueError("Archive frame")
    struct.pack_into("<Q", body, frame + 1, end - frame - 9 + 2)
    return pickle.loads(body + b"u.")


def dataset(task, include_test=False):
    if include_test:
        from seal import verify

        verify()
    with ARCHIVES[task].open("rb") as f:
        if hashlib.file_digest(f, "sha256").hexdigest() != read(REGISTER)["archives"][task]:
            raise ValueError("Archive changed")
        f.seek(0)
        if include_test:
            parts = pickle.load(f)
            return {k: parts[k] for k in ("train", "val", "test")}
        parts = development_stream(task, f)
    if set(parts) != {"train", "val"}:
        raise ValueError("Partition boundary")
    return parts


def observed(e, task):
    if task in ("R1", "Scratch"):
        return dict(feats=np.ascontiguousarray(e["feats"][:, :4]))
    return {k: e[k] for k in ("feats", "M", "chords")}


def signature(e, task):
    h = hashlib.sha256()
    for k, v in sorted(observed(e, task).items()):
        z = np.ascontiguousarray(v)
        h.update(k.encode() + str((z.shape, z.dtype)).encode() + z.tobytes())
    return h.hexdigest()


if __name__ == "__main__":
    with REGISTER.open("x") as f:
        f.write(serialize(manifest()))
