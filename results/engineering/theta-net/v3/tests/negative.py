# (c) 2026 Vlad-Andrei Pomirleanu
"""Mutation tests for the publication validators. Inputs never leave memory."""
from copy import deepcopy
from functools import partial
from pathlib import Path
import math
from seal import ROOT,NOTICE,require,validate_list,identity
from checks import memory,scalar_cases,ring,subnormal,section,direction,parity
from inputs import read,AUTHOR

def corruptions(first,second=None):
    labels=[]
    rejected=[]
    def case(name,fn):
        labels.append(name)
        try:fn()
        except (ValueError,TypeError,KeyError,IndexError,OverflowError,UnicodeDecodeError):
            rejected.append(name)
        else:raise ArithmeticError("Accepted corruption "+name)
    def mutate(name,r,validator,path,bad):
        value=deepcopy(r)
        u=value
        for key in path[:-1]:u=u[key]
        u[path[-1]]=bad
        case(name,lambda:validator(value))
    def fields(prefix,r,validator,pairs):
        validator(r)
        for k,bad in pairs.items():
            idx=k if isinstance(k,tuple) else (k,)
            mutate(prefix+"/"+".".join(map(str,idx)),r,validator,idx,bad)
    if second is None:second=first
    for mode in ("initial","fitted"):
        a=read(second/(mode+".json"))
        fields("parity/"+mode,a,partial(parity,mode=mode),
               {"passed":False,"checks":83,"mode":"invalid","repeat_mismatch":["X"],
                "worst_gradient":-1,"worst_output":-1,("cases",0,"label"):a["cases"][1]["label"]})
        for i,r in enumerate(a["cases"]):
            label=r["label"]
            attr="gradients" if i%2 else "outputs"
            key=sorted(r[attr])[i%len(r[attr])]
            changed=deepcopy(r)
            changed[attr][key]=1.e-5
            changed["max_"+attr[:-1]]=1.e-5
            case("bound/"+label+"/"+attr+"/"+key,lambda:direction(changed,mode,label))
    for backend in ("metal","mlx","cpu"):
        fetch=lambda part:read(first/(part+"_"+backend+".json"))
        fields("units/"+backend,fetch("cases"),scalar_cases,{"count":539,"mirror_pairs":71,
              "expected_pairs":0,"failures":[1],("labels",1):fetch("cases")["labels"][0],
              "integer_digest":"zz",("maximum","mixed matrix"):2.e-6,("maximum","left derivative"):None,
              ("maximum","right derivative"):-1.})
        fields("inversion/"+backend,fetch("ring"),ring,{"params":765001,"integer_changes":1,
              "gauge":1.e-6,("positive_range","headroom"):-1,("sinkhorn","unit"):10**29,
              ("sinkhorn","capped_rows",3,1):10**200,("positive_range","spacing_bits"):23})
        fields("bits/"+backend,fetch("subnormal"),subnormal,{"count":16777213,"sha256":"0",
               "band_count":24,"bit_errors":1})
    for n in (4160,8255):
        d=read(first/f"section{n}.json")
        test=partial(section,n=n)
        fields("slab/"+str(n),d,test,{("fields","rows"):4096,("fields","coordinates"):0,
               ("fields","lattice_changes"):1,("fields","materialized_max_rows"):n,
               ("fields","halo_reciprocal"):False,("fields","changed_fields"):1,"derivative_norm":0})
        for i,r in enumerate(d["widths"]):
            for k,v in (("forward_bits",1),("gradient",5.e-7),("contracted_derivative",1.e-4),("width",128),("loss",0)):
                mutate(f"section/{n}/{r['width']}/{k}",d,test,("widths",i,k),v)
            for k in ("tile_visits","tile_allocations","arena_bytes"):
                mutate(f"residency/{n}/{r['width']}/{k}",d,test,("widths",i,"allocation",k),-1)
    from omega import guards
    boundary=read(first/"end.json")["memory"] if (first/"end.json").is_file() else guards.receipt()
    fields("envelope",boundary,memory,{"rss_peak":-1,"checks":0,"limit":10000000000,
           "combined_peak":9500000000,"active_with_cache_peak":10**10,"denied":1,"offline":False,
           "charge_usd":.01,"author":"invalid","watch_seconds":10.,"stop":9500000000})
    row=lambda name:("0"*64+"  "+name+"\n").encode()
    prefix=row(NOTICE)
    good=prefix+row("qa")+row("qb")
    require(validate_list(good)==3,"Positive inventory control")
    for k,v in {"traversal":prefix+row("../x"),"absolute":prefix+row("/x"),"repeat":prefix+row("qa")*2,
                "unsorted":good+row("qa"),"credit":row("a"),"short":good[:-1],"empty":prefix,
                "alias":prefix+row("za//b"),"option":prefix+row("-x"),"value":prefix+b"x  q\n"}.items():
        case("inventory/"+k,lambda:validate_list(v))
    assert len(set(labels))==len(labels)
    require(len(labels)>=200 and labels==rejected and len(set(labels))==len(labels),"Negative registry")
    return dict(author=AUTHOR,labels=labels,unique=len(set(labels)),attempted=len(labels),rejected=len(rejected),
                digest=identity("\n".join(labels).encode()))
