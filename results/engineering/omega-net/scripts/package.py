"""Write a reproducible local ZIP file and replay all publication checks."""

import argparse
import os
import subprocess
import sys
import tempfile
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

from collect import require
from lock import digest
from verify import files

MANIFEST = Path("SHA256SUMS")
PREFIX = "omega-net/"


def manifest():
    return "".join(f"{digest(p)}  {p.as_posix()}\n" for p in files())


def validate(folder, pattern, check_numerics=False):
    command = [sys.executable, "-B", "scripts/verify.py"]
    if pattern:
        command += ["--reject", pattern]
    env = dict(
        os.environ,
        PYTHONPATH="src:protocol",
        PYTHONDONTWRITEBYTECODE="1",
        OMP_NUM_THREADS="2",
        OPENBLAS_NUM_THREADS="1",
        VECLIB_MAXIMUM_THREADS="2",
        MKL_NUM_THREADS="1",
    )
    env.pop("OMEGA_INPUT", None)
    subprocess.run(command, cwd=folder, env=env, check=True)
    if check_numerics:
        for args in [
            ["-m", "pytest", "-q", "--engine", "cpu"],
            ["scripts/evidence_tests.py"],
            ["scripts/replay.py", "--engine", "cpu"],
            ["scripts/check_example.py"],
        ]:
            subprocess.run([sys.executable, "-B", *args], cwd=folder, env=env, check=True)
        with tempfile.TemporaryDirectory() as work:
            stage = Path(work) / "revision"
            subprocess.run(
                [sys.executable, "-B", "scripts/revision.py", "export", "--to", str(stage)],
                cwd=folder,
                env=env,
                check=True,
            )
            subprocess.run(
                [sys.executable, "-B", "-m", "pytest", "-q", "--engine", "cpu"],
                cwd=stage,
                env=env,
                check=True,
            )
            from distribution import EXPECTED

            library = Path(work) / "library"
            with ZipFile(folder / EXPECTED) as wheel:
                wheel.extractall(library)
            subprocess.run(
                [sys.executable, "-B", "scripts/check_example.py", "--installed"],
                cwd=folder,
                env=dict(env, PYTHONPATH=str(library)),
                check=True,
            )


def write_archive(dest):
    paths = [*files(), MANIFEST]
    with ZipFile(dest, "w", compression=ZIP_DEFLATED, compresslevel=8) as z:
        for path in sorted(paths):
            info = ZipInfo(PREFIX + path.as_posix(), date_time=(1980, 1, 1, 0, 0, 0))
            info.create_system = 3
            info.external_attr = 0o100644 << 16
            z.writestr(info, path.read_bytes(), compress_type=ZIP_DEFLATED, compresslevel=8)


def check_archive(dest, pattern, cpu):
    with tempfile.TemporaryDirectory() as work:
        with ZipFile(dest, "r") as z:
            require(z.testzip() is None, "archive CRC")
            expected = {PREFIX + path.as_posix() for path in [*files(), MANIFEST]}
            names = z.namelist()
            require(set(names) == expected and len(names) == len(expected), "archive inventory")
            z.extractall(work)
        folder = Path(work) / PREFIX
        content = (folder / MANIFEST).read_text()
        require(content == manifest(), "archive manifest")
        for line in content.splitlines():
            h, name = line.split("  ", 1)
            require(digest(folder / name) == h, "archive " + name)
        validate(folder, pattern, check_numerics=cpu)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--reject")
    parser.add_argument("--cpu", action="store_true")
    parser.add_argument("--check", action="store_true")
    parser.add_argument("--output", type=Path, default=Path("../omega-net.zip"))
    args = parser.parse_args()
    dest = args.output.resolve()
    require(dest.suffix == ".zip", "ZIP filename")
    side = dest.with_suffix(".zip.sha256")
    if args.check:
        require(MANIFEST.read_text() == manifest(), "working manifest")
        require(side.read_text() == f"{digest(dest)}  {dest.name}\n", "outer checksum")
        check_archive(dest, args.reject, args.cpu)
        print(dest.name, digest(dest))
        return
    if dest.exists():
        require(
            side.exists() and side.read_text() == f"{digest(dest)}  {dest.name}\n",
            "existing archive has no matching checksum",
        )
    validate(Path.cwd(), args.reject)
    MANIFEST.write_text(manifest())
    with tempfile.TemporaryDirectory(dir=dest.parent) as temp:
        path = Path(temp) / dest.name
        write_archive(path)
        check_archive(path, args.reject, args.cpu)
        sha = digest(path)
        checksum = Path(temp) / side.name
        checksum.write_text(f"{sha}  {dest.name}\n")
        os.replace(path, dest)
        os.replace(checksum, side)
    print(dest.name, sha, dest.stat().st_size, "bytes")


if __name__ == "__main__":
    main()
