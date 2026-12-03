"""Build the standalone exact verifier with a byte-for-byte frozen prior archive."""

from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo


HERE = Path(__file__).resolve().parent
OUTPUT = HERE / "verify_star_joint_0715.pyz"


def build():
    entries = {
        "__main__.py": (HERE / "main.py").read_bytes(),
        "prior.pyz": (HERE.parent / "qutrit-moment-profile/verify_moment_profile.pyz").read_bytes(),
        "geometry_rows.py": (HERE / "geometry/geometry_rows.py").read_bytes(),
        "regular_eight.py": (HERE / "geometry/outlier/outlier.py").read_bytes(),
        "geometry/outlier/certified.json": (HERE / "geometry/outlier/certified.json").read_bytes(),
        "ten_slot.py": (HERE / "geometry/outlier/refinement.py").read_bytes(),
        "geometry/outlier/ten.json": (HERE / "geometry/outlier/ten.json").read_bytes(),
        "virtual_measure.py": (HERE / "obstruction/verify_virtual.py").read_bytes(),
        "virtual_dual.py": (HERE / "obstruction/verify_dual.py").read_bytes(),
        "cluster.py": (HERE / "obstruction/cluster.py").read_bytes(),
        "fivefold.py": (HERE / "obstruction/fivefold.py").read_bytes(),
        "bands/__init__.py": b"",
    }
    for name in ("joint_kernel.py", "inherited.py"):
        entries[name] = (HERE / "joint" / name).read_bytes()
    for name in ("bands/replay.py", "bands/band_checker.py", "bands/gate.py"):
        entries[name] = (HERE / name).read_bytes()
    for path in (HERE / "bands/cert").rglob("*.json"):
        entries[path.relative_to(HERE).as_posix()] = path.read_bytes()
    for name in ("geometry/Geometry.md", "geometry/outlier/Outliers.md", "joint/Star-pair-kernel.md",
                 "bands/Gap-0715.md", "obstruction/Obstruction.md", "obstruction/Finite-LP.md",
                 "obstruction/Fivefold.md"):
        if (HERE / name).is_file():
            entries["notes/" + name] = (HERE / name).read_bytes()

    with TemporaryDirectory(dir=HERE) as tmp:
        staged = Path(tmp) / OUTPUT.name
        with ZipFile(staged, "w") as archive:
            for name, data in sorted(entries.items()):
                archive.writestr(ZipInfo(name, (2026, 1, 1, 0, 0, 0)), data,
                                 compress_type=ZIP_DEFLATED)
        staged.replace(OUTPUT)


if __name__ == "__main__":
    build()
