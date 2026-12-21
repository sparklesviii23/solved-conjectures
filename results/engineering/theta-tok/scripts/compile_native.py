# (c) 2026 Vlad-Andrei Pomirleanu
import subprocess
from common import BUILD, ROOT, reserve, digest

def build():
    reserve(110_000_000)
    sources=sorted(p for p in (ROOT/"native").iterdir() if p.suffix in (".cpp",".mm"))
    build=BUILD / "libtok.dylib"
    args="clang++ -std=c++20 -DACCELERATE_NEW_LAPACK -O3 -mcpu=apple-m4 -ffp-contract=off -fno-fast-math -Wall -Wextra -Werror -fobjc-arc -dynamiclib -framework Accelerate -framework Foundation -framework Metal".split()
    subprocess.run(args + [str(p.relative_to(ROOT)) for p in sources] + ["-o",str(build)],check=True)
    print("C++20 build",digest(build)[:16],flush=True)
    # Compile the exact predecessor sources in place. All outputs stay local.
    previous=ROOT.parent/"theta-net-v4"
    source=sorted((previous/"native").glob("*.mm"))+sorted((previous/"native").glob("*.cpp"))
    args="clang++ -O3 -std=c++20 -mcpu=apple-m4 -ffp-contract=off -fobjc-arc -framework Metal -framework Foundation -framework Accelerate -lz -dynamiclib".split()
    subprocess.run(args+[str(p.relative_to(previous)) for p in source]+["-o",str(BUILD/"atlas.dylib")],
                   cwd=previous,check=True)
    print("Geometric build",digest(BUILD/"atlas.dylib")[:16],flush=True)

if __name__=="__main__":
    build()
