"""Rational interval certificate for left.md. Run from the repository root."""
from fractions import Fraction as Q
from pathlib import Path
from runpy import run_path


# Reuse the Laurent enclosure and interval operations, rerunning its tests.
base = run_path(str(Path(__file__).with_name("check_real.py")))
I, p, scaled, require = (base[key] for key in ("I", "p", "scaled", "require"))
a = Q(27, 10)


def test(left, right, case):
    t = I(left, right)
    x = p+t
    H, V, D = scaled(t)
    X = t*t*t*t*x
    U = X-6*H*H
    F = 37*H*H - 36*V*D + Q(85, 2)*X
    if case == "curvature":
        W = t*t*t*t*t-12*H*V
        C = (t*H-2*x*V)/5
        P = (2*x*H-3*t*D)/5
        E = 38*V*V+2*H*U-36*W*D+12*H*F
        B = 4*C*C*C*E*E+9*t*t*F*F*U*P*W
        return (F.hi < 0 and E.hi < 0 and C.lo > 0 and B.lo > 0
                and H.hi < 0 and D.lo > 0)
    if (-12*H).lo < 10:
        return False
    if case == "potential":
        return True
    D1 = 38*H*V-36*U*D+Q(85, 2)*t*t*t*t*t
    t6 = t*t*t*t*t*t
    B = -a*(a+1)*(1-t6)*F-(a+1+a*t6)*D1
    return F.hi < 0 and B.lo > 0


def cover(left, right, case, level=0):
    if test(left, right, case):
        return 1
    require(level < 16, (case, left, right))
    mid = (left+right)/2
    return cover(left, mid, case, level+1)+cover(mid, right, case, level+1)


for start, stop, case in ((Q(0), Q(13, 20), "curvature"),
                          (Q(13, 20), Q(9, 10), "slope"),
                          (Q(9, 10), Q(1), "potential")):
    count = cover(start, stop, case)
    print("PASS", case, "on", start, "to", stop, "with", count, "intervals")
