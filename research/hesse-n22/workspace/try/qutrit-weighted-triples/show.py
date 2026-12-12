from lift import *

g = np.load(sys.argv[1])
for w, r, c, y in sorted(zip(g["w"], g["r"], g["c"], g["y"]), key=lambda t: -t[0])[:10]:
    print(
        "%.4f" % w,
        "x",
        np.round(abs((r @ adj(r))[np.triu_indices(3, 1)]) ** 2, 3),
        "D %.3f" % abs(np.linalg.det(r)) ** 2,
        "c",
        c.round(3),
        "s",
        y[::4].round(3),
    )
