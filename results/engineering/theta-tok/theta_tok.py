#!/usr/bin/env python3
# (c) 2026 Vlad-Andrei Pomirleanu
"""Bounded file interface. All frames are self-delimiting and independently decodable."""
import argparse
from pathlib import Path
import struct
import sys
import zlib

MAGIC=b"TTF1"
FORMATS={"bytes":("u1",1,0),"wave":("<i2",1,1),"xyz":("<i4",3,2),"words":("<u4",1,0)}
BLOCK=1<<18

def compress(source,dest,kind="bytes",entropy=False):
    import numpy as np
    import codec
    dt,d,mode=FORMATS[kind]
    if entropy and kind!="bytes":
        raise ValueError("The entropy profile is defined on bytes")
    size=np.dtype(dt).itemsize*d
    tag=list(FORMATS).index(kind)+(int(entropy)<<8)
    header=struct.pack("<4sI",MAGIC,tag)
    dest.write(header)
    crc=zlib.crc32(header)
    while True:
        raw=source.read(BLOCK*size)
        if not raw:
            break
        if len(raw)%size:
            raise ValueError("Incomplete site")
        x=np.frombuffer(raw,dt).reshape(-1,d)
        tape=codec.ans_encode(raw) if entropy else codec.encode(x,mode)
        crc=zlib.crc32(raw,crc)
        dest.write(struct.pack("<I",len(tape)))
        dest.write(tape)
    dest.write(struct.pack("<II",0,crc))

def decompress(source,dest):
    import codec
    def exact(n):
        b=source.read(n)
        if len(b)!=n:
            raise ValueError("Truncated stream")
        return b
    header=exact(8)
    magic,tag=struct.unpack("<4sI",header)
    if magic!=MAGIC or tag not in (*range(len(FORMATS)),256):
        raise ValueError("Unknown format")
    dt,d,mode=list(FORMATS.values())[tag&255]
    crc=zlib.crc32(header)
    while True:
        size,=struct.unpack("<I",exact(4))
        if not size:
            break
        if size>BLOCK*(d*8+2)+65536:
            raise ValueError("Frame too large")
        buf=exact(size)
        x=codec.ans_decode(buf,BLOCK) if tag==256 else codec.decode(buf,dt,mode=mode,max_words=BLOCK*d)
        if not 0<len(x)<=BLOCK or x.size!=len(x)*d:
            raise ValueError("Frame layout")
        raw=x.tobytes()
        dest.write(raw)
        crc=zlib.crc32(raw,crc)
    if crc!=struct.unpack("<I",exact(4))[0] or source.read(1):
        raise ValueError("File closure")

def main():
    from bootstrap import bind
    bind()
    from common import BUILD, ROOT, reserve
    cmd=argparse.ArgumentParser(description="Encode or decode an independently framed site stream")
    cmd.add_argument("op",choices=("encode","decode"))
    cmd.add_argument("input",type=Path)
    cmd.add_argument("output",type=Path)
    cmd.add_argument("--type",choices=tuple(FORMATS),default="bytes")
    cmd.add_argument("--ans",action="store_true",help="Use byte rANS")
    args=cmd.parse_args()
    if not (BUILD/"libtok.dylib").is_file():
        from compile_native import build
        build()
    if args.output.exists() or args.output.is_symlink():
        raise FileExistsError("Output must be new")
    dest=args.output.resolve()
    if not dest.is_relative_to(ROOT/".work"):
        raise ValueError("Use a new file under .work for local output")
    reserve(8<<20)
    partial=dest.with_name(dest.name+".part")
    if partial.exists():
        raise FileExistsError("Incomplete destination")
    class Writer:
        def __init__(self,f):
            self.f=f
            self.until=0
        def write(self,raw):
            if self.until<len(raw):
                reserve(16<<20)
                self.until=8<<20
            self.f.write(raw)
            self.until-=len(raw)
    import os
    try:
        with args.input.open("rb") as src,partial.open("xb") as f:
            if args.op=="encode":
                compress(src,Writer(f),args.type,args.ans)
            else:
                decompress(src,Writer(f))
        os.link(partial,dest)
    finally:
        partial.unlink(missing_ok=True)

if __name__=="__main__":
    main()
