"""Build and validate the optional pure Python distribution of the numerical revision."""

import argparse
import base64
import csv
import hashlib
import io
import os
import shutil
import subprocess
import sys
import tempfile
import tomllib
from datetime import datetime
from email.parser import BytesParser
from pathlib import Path
from zipfile import ZipFile

from collect import read, require
from lock import digest
from revision import LOCAL, VERSION, check, files, materialize

NAME = "omega_net_geometry"
EXPECTED = Path("dist") / f"{NAME}-{VERSION}-py3-none-any.whl"


def verify_wheel(path=EXPECTED, reject=None):
    check(full=False)
    sources = files()
    project = tomllib.loads(sources["pyproject.toml"].decode())["project"]
    code = {p.removeprefix("src/"): v for p, v in sources.items() if p.startswith("src/omega/")}
    info = f"{NAME}-{VERSION}.dist-info/"
    metadata = {info + k for k in ("METADATA", "WHEEL", "top_level.txt", "RECORD")}
    with ZipFile(path) as z:
        names = z.namelist()
        require(z.testzip() is None and len(names) == len(set(names)), "wheel integrity")
        require(set(names) == set(code) | metadata, "wheel inventory")
        for p, body in code.items():
            require(z.read(p) == body, "wheel source " + p)
        msg = BytesParser().parsebytes(z.read(info + "METADATA"))
        require(
            msg.get_all("Author") == [project["authors"][0]["name"]]
            and msg["Version"] == VERSION
            and msg["Name"] == project["name"],
            "wheel version and author",
        )
        require("Root-Is-Purelib: true" in z.read(info + "WHEEL").decode(), "pure Python wheel")
        records = list(csv.reader(io.StringIO(z.read(info + "RECORD").decode())))
        require(
            len(records) == len(names) and {row[0] for row in records} == set(names),
            "record coverage",
        )
        for name, checksum, size in records:
            if name == info + "RECORD":
                require(not checksum and not size, "record footer")
                continue
            data = z.read(name)
            if reject is not None:
                require(not reject.search(data.decode()), "wheel text " + name)
            h = base64.urlsafe_b64encode(hashlib.sha256(data).digest()).decode().rstrip("=")
            require(checksum == "sha256=" + h and int(size) == len(data), "wheel record " + name)
    print(path.name, len(code), "modules", digest(path))


def build():
    stamp = int(datetime.fromisoformat(read(LOCAL / "before.json")["utc"]).timestamp())
    env = dict(os.environ, SOURCE_DATE_EPOCH=str(stamp), PYTHONPATH="", PYTHONDONTWRITEBYTECODE="1")
    with tempfile.TemporaryDirectory() as work:
        source = Path(work) / "tree"
        output = Path(work) / "dist"
        materialize(source)
        subprocess.run(
            [
                "uv",
                "build",
                "--offline",
                "--wheel",
                "--python",
                sys.executable,
                "--out-dir",
                str(output),
                str(source),
            ],
            env=env,
            check=True,
        )
        generated = output / EXPECTED.name
        verify_wheel(generated)
        EXPECTED.parent.mkdir(exist_ok=True)
        if EXPECTED.exists():
            require(digest(EXPECTED) == digest(generated), "byte-for-byte rebuild")
        else:
            shutil.copyfile(generated, EXPECTED)


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--build", action="store_true")
    if p.parse_args().build:
        build()
    verify_wheel()
