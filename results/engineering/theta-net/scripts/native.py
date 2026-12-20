# (c) 2026 Vlad-Andrei Pomirleanu
"""Build the four local libraries before recording the arithmetic environment."""

from bootstrap import start
if __name__=="__main__":
    start()
import fcntl
import subprocess
from pathlib import Path
from protect import digest
from seal import LOCK

UNITS = ("partition","corridor","prep","cells")


def build():
    if LOCK.exists():
        raise ValueError("A frozen executable is already registered")
    for stem in UNITS:
        root = Path("src/theta" if stem=="partition" else "native")
        src = root/(stem+".cpp")
        out = Path("native")/(stem+".dylib")
        subprocess.run(["/usr/bin/clang++","-std=c++17","-O3","-mcpu=native","-ffp-contract=fast",
                        "-dynamiclib","-Wl,-install_name,@rpath/"+out.name,str(src),"-o",str(out)],
                       check=True)
        print(digest(out),out.name)


if __name__=="__main__":
    with open(".cache/device.lock","a+") as guard:
        fcntl.flock(guard,fcntl.LOCK_EX|fcntl.LOCK_NB)
        build()
