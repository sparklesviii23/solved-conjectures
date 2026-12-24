"""Equivalent face-side formulation.  Every side of a slice curve is R \\ Q for the convex
polyhedron R = conv(Q u {vertices of P on that side}), Q = P cap Pi a planar face of R, and
conversely every (R, face Q) arises (P = R u pyramid(Q, p) with p just below Q).
Here Q lies in z = 0 and the side is everything else of R.  Corners = vertices of Q.
alpha_i = (total angle of R at c_i) - q_i.  C traversed CCW (seen from +z) has the side on its left.
"""
import numpy as np
from scipy.spatial import ConvexHull
from slicecone import cone_test


def face_side(Qpts2, U3, zt=1e-12):
    """Qpts2: (m,2) points in z=0 (hull taken); U3: (k,3) with z>0.  Returns (lengths, alphas,
    corners) with corners CCW, or None."""
    Qpts2 = np.asarray(Qpts2, float)
    U3 = np.asarray(U3, float)
    if U3.size == 0 or U3[:, 2].min() <= zt:
        return None
    hq = ConvexHull(Qpts2)
    Q = Qpts2[hq.vertices]  # CCW
    m = len(Q)
    pts = np.vstack([np.c_[Q, np.zeros(m)], U3])
    h = ConvexHull(pts)
    if not set(range(m)).issubset(set(h.vertices)):
        return None  # Qhull dropped a Q vertex as 'coplanar' (near-flat faces): ill-conditioned
    ang = np.zeros(m)
    for s in h.simplices:
        if np.all(np.abs(pts[s, 2]) < zt):
            continue  # triangle of the face Q
        for kk in range(3):
            i = s[kk]
            if i < m:
                p, q, r = pts[s[kk]], pts[s[(kk + 1) % 3]], pts[s[(kk + 2) % 3]]
                u, w = q - p, r - p
                ang[i] += np.arctan2(np.linalg.norm(np.cross(u, w)), np.dot(u, w))
    L = np.linalg.norm(np.roll(Q, -1, 0) - Q, axis=1)
    return L, ang, Q


def margin_face(Qpts2, U3):
    r = face_side(Qpts2, U3)
    if r is None:
        return None
    L, al, Q = r
    return cone_test(L, al), L, al, Q
