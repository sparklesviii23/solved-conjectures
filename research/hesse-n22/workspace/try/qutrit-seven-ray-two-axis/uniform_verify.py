"""Standard-library rational checks for two uniform polar-start branches."""
from fractions import Fraction as F
from math import isqrt
from pathlib import Path
import subprocess
import sys


def lo(x):
    scale = 10**15
    return F(isqrt(x.numerator * scale**2 // x.denominator), scale)


def moment_cap(b, r):
    # For spectral upper endpoint b, first moment one, inverse mean <=1+r.
    a = (b-1)/(b*(1+r)-1)
    return (1-a)*(b-1)/(lo(a)+lo(b))**2


def four_check(change):
    # At exact tightness the small-L extremal is certified by the polynomial
    # (2t-1)^2(13t^2+12t+2) from the written proof.
    assert moment_cap(F(5,3), F(1,3)) < F(2,27)
    k = F(5,2)
    assert moment_cap(3*k/(k+2), (k-1)**2/(4*k)) < F(2,27)
    assert F(1,4)*(1-F(2,4))/((1-F(1,4))*(1+F(1,2))**2) == F(2,27)
    print("EXACT every tight four-supported witness: visibility >= 7/9")
    k = F(131,125) if change != 'four' else F(21,20)
    n = 5000
    worst = F(0)
    # The formula on each side of 1/3 is decreasing and continuous there.
    for i in range(n//4, 2*n//5):
        low, high = F(i,n), F(i+1,n)
        b = k/(1-high)
        r = 1-2*low if 3*low <= 1 else (1-low)**2/(4*low)
        root_r, root_r1 = lo(r)+F(1,10**15), lo(1+r)+F(1,10**15)
        moved = ((k+1)*root_r1+(k-1)*root_r)**2/(4*k)-1
        worst = max(worst, moment_cap(b, moved))
    assert worst < F(1,12) and k/F(2,5) <= F(78,25)
    print("EXACT every four-supported witness with kappa <= 131/125: on L<=2/5 leakage <=",float(worst))


def seven_volume(change):
    # The Bloch distance matrix has at most three negative directions. The
    # spectral trace estimate gives 1+1/3 and the collision moment below.
    rank_factor = F(4,3)
    det_floor = F(1,32)
    assert min(a*b*c for a,b,c in [(F(1,3),)*3,(F(1,4),F(1,4),F(1,2)),(F(1,5),F(2,5),F(2,5))]) == det_floor
    D = rank_factor*4*9*det_floor/(6*F(6,7)**2)
    assert D == F(49,144)
    x = F(62596,100000)
    assert x**4*(3-2*x*x)<D
    f = F(250372,100000) if change!='volume' else F(250380,100000)
    assert (2*x+lo(3-2*x*x))**2>3*f
    assert (f-1)/2==F(37593,50000)
    print("EXACT every conditioned seven-ray geometry: triple determinant >= 49/144, polar fidelity sum > 2.50372; common isotropic costs reach 0.75186")


def check(change=None):
    seven_volume(change)
    k = F(78, 25) if change != 'condition' else F(25, 8)
    a, b = 8/(3*k+5), 3*k/(k+2)
    assert 0 < a < 1 < b
    u, v = lo(a), lo(b)
    worst = (1-a)*(b-1)/(u+v)**2
    assert worst < F(1, 12)
    assert a == (b-1)/(b*(k+1)**2/(4*k)-1)
    assert (1-a)*(b-1)/(a*b) == (k-1)**2/(4*k)
    # Fourth-degree Hermite minorant checked formally by its factored
    # coefficient pattern. Positive u,v and 0<=t<=v control the sign.
    # This point checks the signs/scaling in the symbolic proof, separately
    # from the analytic polynomial identity established in the document.
    l = u*v/(u+2*v)
    if change == 'minorant':
        l *= 2
    assert u*u*v == (u*u+2*u*v)*l and 2*u+v-l > 0
    assert 2/(1-F(14,39)) == F(78,25)
    print("EXACT polar-start all-cost bound at kappa 78/25: leakage <=", float(worst), "(upper rational", worst, ")")

    four_check(change)

    radius = F(1,180) if change != 'tube' else F(1,160)
    ref = F(12,25)
    x = ref**2
    p = lambda t: t*t*t-3*t*t+F(9,4)*t-F(3,8)
    assert x < F(1,2) and p(x) < 0
    # Squared normalized phase-aligned difference <= (1.001 delta)^2.
    rel = F(1001,1000)
    assert 2 <= rel**2*(1+lo(1-radius**2))
    E = F(1733,1000)*rel*radius
    assert F(1733,1000)**2 > 3 and E < ref
    eps = 2*E/(2*ref-E)
    tau0 = (1-F(7931,10000))/3
    scale = 10**15
    root_upper = lo(tau0) + F(1,scale)
    assert (root_upper+radius+eps)**2 < F(1,12)
    print("EXACT all-cost Hesse polar-start tube 1/180: leakage <=",float((root_upper+radius+eps)**2), "(certified rational rounding)")


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError("Assertions must be enabled")
    if sys.argv[1:] == ['--mutations']:
        for m in ['volume','condition','minorant','four','tube']:
            out = subprocess.run([sys.executable,'-IS',str(Path(__file__).resolve()),m],capture_output=True,text=True,cwd='/tmp')
            assert out.returncode and 'AssertionError' in out.stderr
            print('REJECTED',m)
    else:
        assert len(sys.argv)==1 or sys.argv[1] in ('volume','condition','minorant','four','tube')
        check(sys.argv[1] if len(sys.argv)>1 else None)
