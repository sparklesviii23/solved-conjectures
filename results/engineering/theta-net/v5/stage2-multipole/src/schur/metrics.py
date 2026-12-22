# (c) 2026 Vlad-Andrei Pomirleanu
"""Scoring code. Packed predictions belong to the evaluator, outside the operator."""
from pathlib import Path
from functools import lru_cache
import hashlib,math,time,gc
import numpy as np
import mlx.core as mx
from .execute import *
from .runtime import ptr,lib,output,fp,ix,array_id,relative
from .observations import pair_labels,common,points,seed_id
from . import guards
from seal import ROOT,ensure,CREDIT

def vector_metrics(x,y):
    a=x.astype('d');b=y.astype('d');d=a-b
    dot=(a*b).sum(1);prod=np.linalg.norm(a,axis=1)*np.linalg.norm(b,axis=1)
    return dict(relative=relative(a,b),mae=float(np.abs(d).mean()),cosine=float(np.mean(dot/np.maximum(prod,1.e-16))),
                rmsd=float(np.sqrt((d*d).sum(1).mean())),uncorrected=float(np.sqrt((b*b).sum(1).mean())))
def physical_scores(x,y):
    vec=vector_metrics(x[:,1:],y[:,1:])
    return dict(potential=relative(x[:,0],y[:,0]),force_mae=vec['mae'],force_cosine=vec['cosine'],
                force_relative=vec['relative'],force_rmsd=vec['rmsd'])
def energy(o,values):
    return float(o.q.astype('d')@values[:,0].astype('d'))*.5
