# (c) 2026 Vlad-Andrei Pomirleanu
"""Generated qualification only. No observation archives are read here."""
from collections import Counter
import ctypes as C
import itertools
from pathlib import Path
import math
import os
import struct
import time
import numpy as np
from common import AUTHOR, ROOT, budget, checksum, record, read, ptr, digest
import acoustic
import causal
import codec
import device
import cotangent
import integers
import motifs
import subwords
from byte_bench import overlap
from verify_rtx2060 import check as external

def streams(seed=1801):
    rng=np.random.default_rng(seed)
    alphabet=np.frombuffer("Θ λ – गणित 𝄞 עברית 模式\n\\sum_{k=1}^N e^{ikx}\x00".encode(),"u1")
    lengths=[0,1,2,3,7,13,16,17,31,32,37,61,63,64,65,67,113,127,128,129,257,509,521,1031,2053,4099]
    for j in range(1501):
        m=lengths[j%len(lengths)] if j%3==0 else int(rng.integers(1,768))
        yield "utf8",np.resize(np.roll(alphabet,j%len(alphabet)),m),0
        yield "byte",rng.integers(256,size=m,dtype="u1"),0
        yield "symbols",np.array([65,67,71,84,85],"u1")[rng.integers(5,size=m)],0
        words=rng.integers(1<<23,size=m,dtype="u4")
        words[::2]|=np.uint32(0x80000000)
        if m>=6:
            words[:6]=[0,0x80000000,0x7f800000,0xff800000,0x7fc00001,0x7fa00003]
        yield "ieee32",words.view("f"),0
        yield "wave",rng.integers(-32768,32768,size=m,dtype="i2"),1
        xyz=rng.integers(0,2**32,size=(m,3),dtype="u4")
        if j%2==0:
            xyz[::7]=[0,2**31,2**32-1]
        yield "points",xyz.view("i4"),2
        d=1+(j*17)%64
        yield "fields",rng.integers(0,2**32,size=(min(m,137),d),dtype="u4"),0

def roundtrips():
    groups=Counter()
    words=bytes_in=bytes_out=0
    for family,x,mode in streams():
        tape=codec.encode(x,mode)
        y=codec.decode(tape,x.dtype,mode=mode,shape=x.shape)
        if y.tobytes()!=x.tobytes():
            raise AssertionError((family,groups[family]))
        ix=codec.starts(x,mode)
        gaps=np.diff(ix)
        assert ix[0]==0 and ix[-1]==len(x)
        assert (gaps[:-1]>=2).all() and (gaps<=(32 if mode==1 else 16)).all()
        assert len(gaps)==struct.unpack_from("<I",tape,16)[0]
        if mode==0 and x.itemsize==1:
            raw=codec.ans_encode(x)
            assert np.array_equal(codec.ans_decode(raw),x)
        groups[family]+=1
        words+=x.size
        bytes_in+=x.nbytes;bytes_out+=len(tape)
    for dtype in ("f2","u2","i1","i4","u4"):
        test=np.arange(4096,dtype="u4").astype(dtype)
        raw=codec.encode(test)
        assert codec.decode(raw,dtype=dtype).tobytes()==test.tobytes()
        groups["other"]+=1
    return dict(cases=sum(groups.values()),groups=dict(groups),primary_words=words,
                primary_bytes=bytes_in,tape_bytes=bytes_out,changed_bits=0)

def corruption():
    rng=np.random.default_rng(99)
    data=rng.bytes(8191)
    rice=codec.encode(data)
    ans=codec.ans_encode(data)
    labels=[]
    def expect(name,fn,*args,**kw):
        try:
            fn(*args,**kw)
        except (ValueError,TypeError):
            labels.append(name)
            return
        raise AssertionError(name)
    for mode,fn,raw in (("rice",codec.decode,rice),("ans",codec.ans_decode,ans)):
        for i,k in enumerate(rng.choice(len(raw)*8,size=192,replace=False)):
            a=bytearray(raw)
            a[k//8]^=1<<(int(k)%8)
            expect(f"{mode}.flip.{int(k)}",fn,a)
        for k in (0,1,2,7,16,31,32,33,40,43,44,72,133,152,len(raw)//2,len(raw)-1):
            expect(f"{mode}.truncate.{k}",fn,raw[:k])
        for k in range(1,17):
            expect(f"{mode}.suffix.{k}",fn,raw+bytes(k))
        expect(mode+".limit",fn,raw,max_words=8190)
    def crc(buf):
        array=np.frombuffer(buf,"u1")
        struct.pack_into("<I",buf,len(buf)-4,codec.lib().tk_crc(ptr(array),len(buf)-4))
        return buf
    for i,v in enumerate((0,1,2**31-1,2**32-1)):
        a=bytearray(rice);struct.pack_into("<I",a,16,v)
        expect(f"rice.count.{i}",codec.decode,crc(a))
        a=bytearray(ans);struct.pack_into("<I",a,12,v)
        expect(f"ans.count.{i}",codec.ans_decode,crc(a))
    for k in range(8):
        a=bytearray(rice);a[-12+k]=1
        expect(f"rice.padding.{k}",codec.decode,crc(a))
    for val in (257,1024,32768,65535):
        a=bytearray(ans);struct.pack_into("<H",a,16,val)
        expect(f"ans.oversize.{val}",codec.ans_decode,crc(a))
    for order in range(17,33):
        a=bytearray(rice);a[32]=(a[32]&224)|(order-1)
        expect(f"rice.gap.{order}",codec.decode,crc(a))
    for k in range(8):
        r=[0]*8;r[k]=codec.PRIMES[k]
        expect(f"crt.high.{k}",codec.reconstruct,r)
        r[k]=-1;expect(f"crt.low.{k}",codec.reconstruct,r)
    expect("shape.reject",codec.decode,rice,shape=(len(data),2))
    expect("mode.reject",codec.decode,rice,mode=2)
    expect("fields.reject",codec.encode,np.ones((3,65),"u4"))
    expect("width.reject",codec.encode,np.ones(1,"f8"))
    expect("dimension.reject",codec.encode,np.ones((4,4,4),"i4"))
    import schedule
    sample=dict(author=AUTHOR,stage="inputs",lock="a",products={"x":"y"},offline=True,
                samples=2,tree_rss=25,device_and_cache=1,combined=26,workspace=100,
                free_min=8*2**30,elapsed=1.)
    schedule.validate_receipt(("inputs",),"a",sample,sample["products"])
    for key,value in (("stage","wrong"),("lock","b"),("products",{}),("combined",25),("elapsed",-1)):
        expect("receipt."+key,schedule.validate_receipt,("inputs",),"a",dict(sample,**{key:value}),sample["products"])
    from theta_tok import compress,decompress
    from io import BytesIO
    for kind in ("bytes","wave","words","xyz"):
        raw=rng.bytes(12*401)
        f=BytesIO()
        compress(BytesIO(raw),f,kind)
        g=BytesIO()
        decompress(BytesIO(f.getvalue()),g)
        assert raw==g.getvalue()
        expect("container."+kind,decompress,BytesIO(f.getvalue()[:-1]),BytesIO())
    assert len(set(labels)) == len(labels)
    assert len(labels)>=350
    return labels

def discrete():
    rng=np.random.default_rng(1307)
    bank=device.bank()
    assert np.array_equal(bank,device.bank(False))
    domains=Counter()
    sizes=[0,1,2,7,8,15,16,17,23,29,37,63,64,65,67,127,128,257,509,1021]
    total=0
    for i in range(2048):
        n=sizes[i%len(sizes)]+(i//len(sizes))*3
        if not i%127:
            n=262144+int(rng.integers(-36,37))
        if i%4==0:
            x=rng.bytes(n)
        elif i%4==1:
            x=(b"13.0947217765-9973315: a\xff"*int(1+n//10))[:n]
        elif i%4==2:
            x=bytes([i%256])*n
        else:
            x=rng.integers(48,58,n,dtype="u1").tobytes()
        g,ix=codec.germs(x)
        gg,jj=device.compact(x)
        assert np.array_equal(g,gg) and np.array_equal(ix,jj)
        assert not gg.reshape(-1,64)[len(ix)-1:].any()
        assert np.array_equal(ix,codec.starts(x))
        domains["Metal"]+=1
        for array in ("MLX","PyTorch"):
            other=cotangent.array_starts(x,array)
            assert np.array_equal(ix,other),(array,i)
            domains[array]+=1
        total+=len(ix)-1
    return dict(cases=dict(domains),cuts=total,changed_cuts=0,changed_germ_bytes=0,
                contraction_entries=bank.size,bank=checksum(bank),ragged_leaf_dispatches=0)

def strict():
    rng=np.random.default_rng(342)
    checked=0
    train_steps=0
    for i in range(1024):
        n=int(rng.integers(2,4096))
        data=rng.bytes(n)
        split=int(rng.integers(1,n))
        alt=data[:split]+rng.bytes(n-split)
        original=codec.prefix(data)
        assert np.array_equal(original[:split],codec.prefix(alt)[:split])
        assert np.array_equal(original[:split],codec.prefix(data[:split]))
        checked+=split
        if i<32:
            _,(a,_,_,_,_,_,ix)=causal.step(data,trace=True)
            _,(b,_,_,_,_,_,iy)=causal.step(alt,trace=True)
            z=int(np.count_nonzero(ix<split))
            assert np.array_equal(ix[:z],iy[:z]) and np.array_equal(a[:z],b[:z])
            train_steps+=1
    models=[]
    train=rng.integers(32,112,size=350000,dtype="u1")
    for k in range(5):
        model=subwords.Model(k,train,8)
        x=rng.bytes(1200)
        ref=model.features(x)
        for s in (0,1,2,3,7,13,31,63,127,509,771,1199):
            pert=x[:s]+rng.bytes(len(x)-s)
            assert np.array_equal(ref[:s+1],model.features(pert)[:s+1])
            assert np.array_equal(ref[s:s+1],model.features(x[:s],True))
        models.append(dict(name=model.name,cases=12,changed_bits=0))
    return dict(cases=1024,checked_words=4*checked,stream_pairs=train_steps,changed_bits=0,models=models)

def shifts():
    rng=np.random.default_rng(140)
    n=8192
    table={}
    for name,x in (("random",rng.bytes(n)),("constant",bytes(n)),
                   ("periodic",(b"ababab"*2000)[:n]),
                   ("numeric",(b"0379456858924 "*1000)[:n]),
                   ("runs",np.repeat(rng.integers(0,256,256,dtype="u1"),32).tobytes())):
        base=codec.starts(x)
        rows=[]
        for shift in range(1,38):
            for move,z in (("prefix",rng.bytes(shift)+x),("cyclic",x[-shift:]+x[:-shift])):
                r=overlap(base,codec.starts(z),shift,n,40)
                rows.append(dict(r,kind=move))
        table[name]=rows
    witness=table["constant"][1]
    assert witness["shift"]==1 and witness["fraction"]==0 and witness["boundary_symdiff"]>0
    failures=sum(bool(row["boundary_symdiff"]) for rows in table.values() for row in rows)
    return dict(examples=table,universal=False,witness=witness,failed=failures,trials=len(table)*74)

def rotations():
    rng=np.random.default_rng(3109)
    x=rng.integers(-15000,15000,(4099,3),dtype="i4")
    base=codec.starts(x,2)
    checked=0
    for order in itertools.permutations(range(3)):
        for signs in itertools.product((1,-1),repeat=3):
            r=np.eye(3,dtype="i4")[list(order)]*np.array(signs,dtype="i4")[:,None]
            if np.linalg.det(r)<0:
                continue
            y=x@r+np.array([147,931,1031],"i4")
            assert np.array_equal(codec.starts(y,2),base)
            checked+=1
    continuous=motifs.parity()
    assert continuous["max_abs"]<1.e-8 and continuous["changed_words"]==0
    r,_=np.linalg.qr(rng.standard_normal((3,3)))
    r[:,2]*=np.linalg.det(r)
    idx,round_error=codec.intrinsic(x@r)
    assert np.array_equal(idx,base)
    loss=overlap(base,codec.starts(np.rint(x@r).astype("i4"),2),0,len(x),40)
    return dict(max_product_roundoff=round_error,lattice_rotations=checked,changed_cuts=0,continuous=continuous,requantized=loss)

def arithmetic():
    assert math.prod(codec.PRIMES)==codec.MODULUS
    assert all(math.gcd(a,b)==1 for a,b in itertools.combinations(codec.PRIMES,2))
    rng=np.random.default_rng(773)
    for n in range(1,129):
        digits=rng.integers(48,58,n,dtype="u1").tobytes()
        r,sz,mag=codec.crt(b"x"+digits+b" ")
        assert not sz[-1] and np.array_equal(sz[1:-1],np.arange(1,n+1))
        assert codec.reconstruct(r[-2])==int(digits)%codec.MODULUS
        assert abs(float(mag[-2])-math.log10(max(1,int(digits))))<2.e-5
        for k in (1,2,3,5,7,13,31):
            assert np.array_equal(codec.crt(b"z"*k+digits)[0][k:],r[1:-1])
    control=integers.audit(13,512)
    assert all(d["cases"]==d["correct"] for d in control.values())
    assert control["*"]["single_word_overflow"]==512
    return dict(coprime=True,product=codec.MODULUS,span_lengths=128,control=control)

def archive_packet(path):
    rng=np.random.default_rng(7741)
    stream=b"941320759180"+rng.bytes(65537-12)
    ix=codec.starts(stream)
    bank=device.bank()
    a,b,w=cotangent.example()
    fitted,_=cotangent.fit(a,b,w)
    pairs=[]
    for params in (w,fitted):
        s,r=cotangent.forward(a,b,params)
        ds,dr=rng.standard_normal((2,64,64),dtype="f")
        for words,weight,cot in ((a,params[0],dr),(r,params[1],ds)):
            features=cotangent.input_basis(words).astype("f")/64
            kernel=cotangent.quantize(weight).astype("f")/256
            pairs.extend([(features,kernel),(features.T,cot),(cot,kernel.T),
                          (cot@kernel.T,cotangent.H.astype("f")/8)])
    with Path(path).open("wb") as file:
        file.write(AUTHOR.encode().ljust(64,b"\0"))
        file.write(struct.pack("<4I",len(stream),len(ix)-1,len(pairs),bank.size))
        file.write(stream)
        file.write(ix.tobytes());file.write(bank.tobytes())
        for x,y in pairs:
            file.write(x.tobytes());file.write(y.tobytes())
            file.write(device.mm(x,y,True).tobytes())
    return external(True,path)

def generated_frames():
    rng=np.random.default_rng(150)
    x=rng.integers(-32768,32768,(4099,16),dtype="i4")
    assert np.array_equal(acoustic.lift(acoustic.lift(x),True),x)
    from speech import learn,evaluate
    wave=x.astype("i2")
    state,trace=learn(29,wave[:2800],wave[2800:3300],True)
    obs=evaluate(29,[(1,"generated",wave[3300:].ravel())],state)
    assert obs["rows"][0]["changed_bits"]==0
    assert len(set(r["bits"] for r in obs["rows"][1:]))==1
    v=motifs.patches(128,np.arange(127),np.arange(1,128),8)
    assert np.array_equal(v,np.arange(128)//8)
    return dict(audio=4099,connected=16,methods=len(obs["rows"]))

def run(folder):
    import sitecustomize
    folder=Path(folder)
    folder.mkdir(exist_ok=True,parents=True)
    data={}
    for key,fn in (("roundtrip",roundtrips),("corruption",corruption),("discrete",discrete),
                   ("causal",strict),("shifts",shifts),("rotations",rotations),("arithmetic",arithmetic),
                   ("parity",cotangent.parity),("gradient",causal.reference),("acoustic",generated_frames),
                   ("host",lambda: archive_packet(folder/"interop.bin"))):
        t=time.perf_counter()
        data[key]=fn()
        print(key,round(time.perf_counter()-t,3),"s",flush=True)
    if data["parity"]["peak_ppm"]>=10 or max(data["gradient"][k] for k in ("grad_ppm","adam_ppm"))>=10:
        raise ArithmeticError("Numerical tolerance")
    assert sitecustomize.OFFLINE and not sitecustomize.REJECTED
    data["tests"]=data["roundtrip"]["cases"]+len(data["corruption"])+sum(data["discrete"]["cases"].values())+data["causal"]["cases"]
    data["universal_shift_gate"]=False
    data["offline"]=True
    data["packet_sha256"]=digest(folder/"interop.bin")
    record(folder/"qualification.json",data,replace=True)
    print("Assertions",data["tests"],"counterexamples",data["shifts"]["failed"],"ppm",data["parity"]["peak_ppm"],flush=True)
    return data

if __name__=="__main__":
    run(ROOT/".work/qualification")
