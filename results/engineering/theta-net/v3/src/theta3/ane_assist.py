# (c) 2026 Vlad-Andrei Pomirleanu
"""Local Core ML graph for a single pointwise 16 by 16 orthogonal embedding.

Build the binary specification from length-delimited fields. No external
conversion tools or downloaded coefficients are required.
"""
import struct
from pathlib import Path
CREDIT="(c) 2026 Vlad-Andrei Pomirleanu"
def integer(x):
    if x<0: raise ValueError("Unsigned field")
    return bytes([x]) if x<128 else bytes([128|(x&127)])+integer(x>>7)
def field(number,payload):
    if isinstance(payload,int):return integer(number<<3)+integer(payload)
    if isinstance(payload,str):payload=payload.encode()
    return integer((number<<3)+2)+integer(len(payload))+payload

def specification(width=4096):
    # The neural array shape mapper preserves (1,C,1,B).
    def port(name):
        shape=b"".join(integer(v) for v in (1,16,1,width))
        tensor=field(1,shape)+field(2,65568)
        return field(1,name)+field(3,field(5,tensor))
    metadata=field(1,"Walsh pointwise embedding")+field(2,"3.0")+field(3,CREDIT)+field(4,CREDIT)
    description=field(1,port("section"))+field(10,port("lift"))+field(100,metadata)
    data=b"".join(struct.pack("<e",(-.25 if (i&j).bit_count()%2 else .25))
                  for i in range(16) for j in range(16))
    conv=(field(1,16)+field(2,16)+field(10,1)+field(20,b"\1\1")+field(30,b"\1\1")+
          field(40,b"\1\1")+field(50,b"")+field(90,field(2,data)))
    layer=field(1,"orthogonal")+field(2,"section")+field(3,"lift")+field(100,conv)
    return field(1,5)+field(2,description)+field(500,field(1,layer)+field(5,1))

def export(path):
    path=Path(path)
    path.write_bytes(specification())
    if CREDIT.encode() not in path.read_bytes(): raise ArithmeticError("Metadata")
    return path

if __name__=="__main__":
    export("native/section.mlmodel")
