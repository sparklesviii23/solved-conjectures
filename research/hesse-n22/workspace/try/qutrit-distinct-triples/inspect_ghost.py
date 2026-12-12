from gate import *

g = np.load("support" + sys.argv[1] + ".npz")
for r, y, w in sorted(zip(g["r"], g["y"], g["w"]), key=lambda t: -t[2]):
    u, v = make(r)
    Y = np.einsum("ij,ijab->iab", y.reshape(3, 4), v)
    P = r[:, :, None] * r[:, None, :].conj()
    print(
        "%.4f" % w,
        np.round(abs((r @ adj(r))[np.triu_indices(3, 1)]) ** 2, 3),
        "%.3f" % abs(np.linalg.det(r)) ** 2,
        y[::4].round(3),
        np.round(np.einsum("iab,jba->ij", Y, P).real[~np.eye(3, dtype=bool)], 3),
    )
