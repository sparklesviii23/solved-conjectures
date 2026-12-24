"""Families showing the visibility margin of slice sides has infimum 0 (approached only in
degenerate limits), matching the sharp case of Lemma A (tau_j -> +-eps_j)."""
import numpy as np, warnings
warnings.filterwarnings('ignore')
from faceside import margin_face
Q = np.array([[0, 0], [1, 0], [1, 1], [0, 1.]])
print('F1 oblique thin prism R = conv(Q, Q + (s,0,h)), s=0.5')
for h in (1, 0.1, 0.01, 1e-3, 1e-4):
    r, L, al, _ = margin_face(Q, np.c_[Q + [0.5, 0], np.full(4, h)])
    print('  h=%-7g tau=%+.3e margin=%.3e margin2=%.3e  (tau_j/eps_j=%s)' % (h, r['tau'], r['margin'], r['margin2'], np.round((np.pi - al) / (np.pi / 2), 4)))
print('F2 thin cap with overhang: U = {(-0.5,0.5,h), (1.5,0.5,h)}... plus apex over Q')
for h in (1, 0.1, 0.01, 1e-3, 1e-4):
    U = np.array([[0.5, -0.8, h], [0.5, 1.8, h], [0.5, 0.5, 2 * h]])
    r, L, al, _ = margin_face(Q, U)
    print('  h=%-7g tau=%+.3e margin=%.3e margin2=%.3e  (tau_j/eps_j=%s)' % (h, r['tau'], r['margin'], r['margin2'], np.round((np.pi - al) / (np.pi / 2), 4)))
print('F3 sharp pattern: overhang on one side only, cap on the other')
for h in (1, 0.1, 0.01, 1e-3, 1e-4):
    U = np.array([[1.6, -0.3, h], [1.6, 1.3, h], [0.2, 0.5, 1.5 * h]])
    r, L, al, _ = margin_face(Q, U)
    print('  h=%-7g tau=%+.3e margin=%.3e margin2=%.3e  (tau_j/eps_j=%s)' % (h, r['tau'], r['margin'], r['margin2'], np.round((np.pi - al) / (np.pi / 2), 4)))
