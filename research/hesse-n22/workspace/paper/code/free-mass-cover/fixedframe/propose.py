"""Numerical proposal of rational qutrit mixtures. Run verify.py to certify outputs."""
import argparse
import itertools
import json
from pathlib import Path
import warnings

import cvxpy as cp
import numpy as np
from scipy.linalg import null_space, polar

HERE = Path(__file__).resolve().parent
ARCHIVE = HERE.parent.parent
SCALE = 3 * 10**9
RAY_SCALE = 10**10
WEIGHT_SCALE = 10**9
TARGET = (1 + 4 * np.cos(np.pi / 9)) / 6


def frame(name):
    if name.startswith("wh:"):
        a, b = map(int, name[3:].split(","))
        f = np.array([0, a, b], dtype=complex)
        omega = np.exp(2j * np.pi / 3)
        return np.array([np.roll(f, x) * omega ** (z * np.arange(3))
                         for x in range(3) for z in range(3)]) / np.sqrt(3 * (a*a + b*b))
    if name.startswith(("descent_","saddle_")):
        data=json.loads((HERE/(name+".json")).read_text())
        return np.array(data["frame_real"])+1j*np.array(data["frame_imag"])
    filename, row = name.split(":")
    data = json.loads((ARCHIVE / "variational" / (filename + ".json")).read_text())[int(row)]
    return np.array(data["frame_real"]) + 1j * np.array(data["frame_imag"])


def packed(matrix):
    matrix = np.asarray(matrix)
    return [[int(z.real), int(z.imag)] for z in matrix.flat]


def trace_one(matrix, damping):
    matrix = (matrix + matrix.conj().T) / 2
    matrix += (1 - matrix.trace().real) * np.eye(3) / 3
    matrix = (1-damping) * matrix + damping * np.eye(3) / 3
    rounded = np.rint(SCALE * matrix.real) + 1j * np.rint(SCALE * matrix.imag)
    rounded[2, 2] = SCALE - rounded[0, 0].real - rounded[1, 1].real
    return packed(rounded)


def formulate(raw, mode, visibility, gradients=False):
    rays = raw / np.linalg.norm(raw, axis=1)[:,None]
    n = len(rays)
    alpha = (1 - visibility) / 3
    complements = [null_space(r.conj()[None,:]) for r in rays]
    full = mode in ("full","physical")
    physical = mode == "physical"
    if full:
        sets = list(itertools.combinations_with_replacement(range(n), 3))
    else:
        sets = [s for s in itertools.combinations(range(n),3) if
                abs(np.linalg.det(rays[list(s)])) > 1e-10]
    weights = cp.Variable(len(sets), nonneg=True)
    gamma = cp.Variable()
    cons = [cp.sum(weights) == 1]
    blocks = [[] for _ in range(n)]
    slot_effects = []
    for idx, labels in enumerate(sets):
        mass = weights[idx]
        if not full:
            unitary = polar(rays[list(labels)].T)[0]
            fixed = [np.outer(u,u.conjugate()) for u in unitary.T]
            slots = [mass * p for p in fixed]
        elif len(set(labels)) == 1:
            slots = [mass*np.eye(3)/3]*3
        elif len(set(labels)) == 2:
            single = next(i for i in labels if labels.count(i)==1)
            x = cp.Variable((3,3), hermitian=True)
            cons.extend([cp.trace(x) == mass, x >> 0])
            slots = [x if i==single else (mass*np.eye(3)-x)/2 for i in labels]
        else:
            x = cp.Variable((3,3), hermitian=True)
            y = cp.Variable((3,3), hermitian=True)
            z = mass*np.eye(3)-x-y
            cons.extend([cp.trace(x)==mass, cp.trace(y)==mass, x>>0, y>>0, z>>0])
            slots = [x,y,z]
        for label,slot in zip(labels,slots):
            c = complements[label]
            blocks[label].append(slot if physical else alpha*mass*np.eye(2) - c.conj().T@slot@c)
        slot_effects.append(slots)
    if physical:
        physical_frame = polar(raw.T)[0].T
        for items,p in zip(blocks[:-1],physical_frame[:-1]):
            effect=np.outer(p,p.conj());white=effect.trace().real*np.eye(3)/3
            cons.append(sum(items)==white+gamma*(effect-white))
    else:
        for items in blocks:
            cons.append(sum(items) >> gamma*np.eye(2))
    problem = cp.Problem(cp.Maximize(gamma),cons)
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        try:
            problem.solve(solver="CLARABEL",max_threads=1,tol_gap_abs=1e-7,tol_feas=1e-7,tol_gap_rel=1e-7)
        except cp.error.SolverError:
            problem.solve(solver="SCS",eps=2e-7,max_iters=100000)
    print(mode, "raw signed margin", gamma.value, "sets", len(sets), flush=True)
    if gradients and gamma.value is not None:
        actual = [np.zeros((3,3),complex) for _ in range(n)]
        for labels,slots in zip(sets,slot_effects):
            for i,e in zip(labels,slots):
                actual[i] += e.value
        dual = [C @ constraint.dual_value @ C.conj().T for C,constraint in zip(complements,cons[-n:])]
        norm = sum(np.trace(a).real for a in dual)
        if gradients=="costs":
            return float(gamma.value),np.array(dual)/norm
        grad = np.array([2*a @ f @ r / (norm*np.linalg.norm(row)) for a,f,r,row in zip(dual,actual,rays,raw)])
        return float(gamma.value), grad
    if gamma.value is None or gamma.value < 1e-8:
        return
    data=[]
    for i,(labels,slots) in enumerate(zip(sets,slot_effects)):
        mass=weights.value[i]
        if mass<1e-5:
            continue
        x,y = [(s.value + s.value.conj().T)/(2*mass) for s in slots[:2]]
        x=x+(1-x.trace().real)*np.eye(3)/3
        y=y+(1-y.trace().real)*np.eye(3)/3
        smallest=min(np.linalg.eigvalsh(a)[0] for a in (x,y,np.eye(3)-x-y))
        damping=min(1, max(0,-3*smallest)/(1+max(0,-3*smallest))+0.000005)
        data.append({"labels":labels,"weight":round(WEIGHT_SCALE*mass),
                     "slots":[trace_one(s,damping) for s in (x,y)]})
    return data,float(gamma.value)


def main():
    p=argparse.ArgumentParser()
    p.add_argument("mode",choices=["polar","full","physical"])
    p.add_argument("names",nargs="+")
    p.add_argument("--v",type=float,default=TARGET)
    args=p.parse_args()
    for name in args.names:
        print(name, flush=True)
        raw=frame(name)
        data=formulate(raw,args.mode,args.v)
        if data is None:
            continue
        data,proposal_value=data
        checked={"scale":SCALE,"ray_scale":RAY_SCALE,"name":name,"mode":args.mode,
                 "rays":[packed(np.rint(RAY_SCALE*r.real)+1j*np.rint(RAY_SCALE*r.imag)) for r in raw],
                 "patterns":data}
        if args.mode=="physical":
            checked["mix_millionths"]=round(793129/proposal_value)
        out=("physical_" if args.mode=="physical" else "")+name.replace(":","_").replace(",","_")+".json"
        (HERE/"data").mkdir(exist_ok=True)
        (HERE/"data"/out).write_text(json.dumps(checked,separators=(",",":"))+"\n")


if __name__ == "__main__":
    main()
