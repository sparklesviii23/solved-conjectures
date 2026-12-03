"""Track 2A check (floating point): the cyclic-tilt family against the four-label SDP."""
import json
from itertools import combinations
import numpy as np
from lock import Lock, hesse
from cyclic_tilt import *
L4 = Lock(4)
def report(name, R):
    sdp = L4.best(R, lo=0.3, hi=1.0, steps=34)[0]
    pol = max(value(R, s, np.zeros(16)) for s in DERANGEMENTS)
    v, x, s, table = best_over_derangements(R)
    st = stats(R, s, x)
    print("%-34s SDP %.8f | polar (no tilt) %.5f | cyclic tilt %.8f with s = %s | gap to SDP %.2e" % (name, sdp, pol, v, s, sdp - v))
    print("    s_i   ", np.round([a for a, b in st], 6).tolist(), "\n    |b_i| ", ["%.1e" % b for a, b in st])
    print("    tilt angles |v_d|", np.round([np.linalg.norm(x[4*d:4*d+4]) for d in range(4)], 5).tolist(), " derangement values (top 4):", [(round(a, 5), b) for a, b in table[:4]])
    B = bases(R, s, x); fid = [[round(abs(np.vdot(R[i], U[:, T.index(i)]))**2, 5) for i in T] for T, U in B]
    print("    fidelities per triple", fid, " orthonormality error %.1e" % max(abs(U.conj().T @ U - np.eye(3)).max() for T, U in B), flush=True)
    return dict(name=name, sdp=sdp, polar=pol, tilt=v, derangement=list(s), params=x.tolist())
H = hesse(); out = [report("Hesse {0,3,5,8}", H[[0, 3, 5, 8]])]
root = "../../qutrit-four-label-theorem/"
reg = json.load(open(root + "region4.json")); x = np.array(reg[0]["x"]); X = (x[:12] + 1j*x[12:]).reshape(4, 3)
out.append(report("hostile-phase set (SDP 0.71208)", X/np.linalg.norm(X, axis=1)[:, None]))
D = np.load(root + "dodging_cone.npy"); out.append(report("dodging-cone subset (2,3,4,8)", D[[2, 3, 4, 8]]))
json.dump(out, open("verify_cyclic.json", "w"))
