"""Interval certificate for real.md and edge-law.md."""
from fractions import Fraction as Q


# Endpoints are rounded outwards to integer multiples of 2**-64.
SCALE = 2**64


def floor(z):
    return z.numerator // z.denominator


class I:
    def __init__(self, lo, hi=None):
        if isinstance(lo, I):
            self.lo, self.hi = lo.lo, lo.hi
        else:
            hi = lo if hi is None else hi
            self.lo = Q(floor(lo*SCALE), SCALE)
            self.hi = Q(-floor(-hi*SCALE), SCALE)
        if self.lo > self.hi:
            raise ValueError("empty interval")

    def __neg__(self):
        return I(-self.hi, -self.lo)

    def __add__(self, rhs):
        rhs = I(rhs)
        return I(self.lo+rhs.lo, self.hi+rhs.hi)

    __radd__ = __add__

    def __sub__(self, rhs):
        return self + (-rhs)

    def __rsub__(self, lhs):
        return -self + lhs

    def __mul__(self, rhs):
        rhs = I(rhs)
        corners = [u*v for u in (self.lo, self.hi) for v in (rhs.lo, rhs.hi)]
        return I(min(corners), max(corners))

    __rmul__ = __mul__

    def __truediv__(self, rhs):
        if not isinstance(rhs, (int, Q)) or rhs <= 0:
            raise ValueError("positive scalar denominator required")
        return I(self.lo/rhs, self.hi/rhs)


def require(ok, label):
    if not ok:
        raise ArithmeticError(label)


def symmetric(e):
    return I(-e, e)


# Inputs proved in pole.md, including the signed estimate from Cauchy's formula.
radius = Q(7, 10)
error_p = Q(41, 10**7)
error_a2 = Q(12, 10**5)
bound_a2 = (1-error_p)**-5 - 1 + radius*Q(235, 10**7)/(radius-error_p)**5
require(bound_a2 < error_a2, "Cauchy coefficient error")
p = I(-Q(770766, 323285)) + symmetric(error_p)
a2 = I(Q(19949, 321055)) + symmetric(error_a2)
a = [-p/10, I(-Q(1, 6)), a2, I(0)]
N = 44
for n in range(4, N):
    convolution = sum(a[j]*a[n-4-j] for j in range(n-3))
    a.append(-6*convolution/((n+5)*(n-2)))


def horner(t, coeff, error):
    value = symmetric(error)
    for c in reversed(coeff):
        value = value*t+c
    return value


t0 = Q(13, 10)
ratio = t0/Q(7, 4)
tail = Q(3, 10)*Q(4, 7)**N/(1-ratio)
b = [(n+2)*c for n, c in enumerate(a)]
c = [v/(n+3) for n, v in enumerate(a)]


def scaled(t):
    t4 = t*t*t*t
    H = -1 + t4*horner(t, a, tail)
    V = 2 + t4*horner(t, b, tail*(N+2+ratio/(1-ratio)))
    D = 1 - 14*a2*t + t4*horner(t, c, tail/(N+3))
    return H, V, D


def derivative(t):
    H, V, D = scaled(t)
    return (38+120*eta)*H*V - (36+40*eta)*(t*t*t*t*(p+t)-6*H*H)*D \
        + (Q(85, 2)-50*eta)*t*t*t*t*t


eta = symmetric(Q(1, 100))
parts = 384
minimum = min(derivative(I(t0*j/parts, t0*(j+1)/parts)).lo
              for j in range(parts))
require(minimum > Q(1, 10), "derivative")
print("PASS t^5 F_eta'(p+t) > 1/10 for 0 < t <= 1.3")
H, V, D = scaled(I(t0))
h, v, J = H/t0**2, V/t0**3, D/t0
require(h.lo > -Q(42, 100), "h")
require(v.hi < Q(11, 10), "h'")
require(J.lo > -Q(1, 100), "J")
require((p+t0-6*h*h).lo > -Q(215, 100), "h''")
print("PASS bounds at p+1.3")

# Enclose the real solution by second-order Taylor propagation.
step = Q(1, 1000)
for i in range(1044):
    x = p+t0+i*step
    if i in (1037, 1043):
        J = x*h - 2*h*h*h - v*v/2
        F = 37*h*h - 36*v*J + Q(85, 2)*x
        if i == 1037:
            require(x.lo > -Q(48, 1000) and F.hi < 0, "left bracket")
        else:
            require(x.hi < -Q(41, 1000) and F.lo > 0, "right bracket")
            break
    h2 = x-6*h*h
    h3 = 1-12*h*v
    acceleration = I(h2.lo, (h2+step*h3).hi)
    h, v = h+step*v+step**2*acceleration/2, v+step*acceleration
print("PASS -0.048 < real zero < -0.041")

# Sign test for the transition ratio in edge-law.md.
u = Q(9, 10)
H, V, D = scaled(I(u))
h, v, J = H/u**2, V/u**3, D/u
x = p+u
F = 37*h*h - 36*v*J + Q(85, 2)*x
Fp = 38*h*v - 36*(x-6*h*h)*J + Q(85, 2)
require(F.hi < -40 and Fp.hi < 15, "transition slope at p+0.9")
require(scaled(I(1))[0].hi < -Q(4, 5), "Omega at p+1")
print("PASS F_0(p+0.9) < -40, F_0'(p+0.9) < 15, Omega(p+1) > 0.8")

def curvature(x, h, v, J):
    h2 = x-6*h*h
    h3 = 1-12*h*v
    F = 37*h*h - 36*v*J + Q(85, 2)*x
    F1 = 38*h*v - 36*h2*J + Q(85, 2)
    F2 = 38*v*v + 2*h*h2 - 36*h3*J
    C = F1*F1 - F*F2
    require(C.lo > 0 or (F2+12*h*F).lo > 0, "real curvature")
    require((C+140*F*(v*v-h*h2)).lo > 0, "transverse curvature")


for i in range(900, 1300):
    t = I(Q(i,1000),Q(i+1,1000))
    H, V, D = scaled(t)
    inv = I(1/t.hi, 1/t.lo)
    curvature(p+t, H*inv*inv, V*inv*inv*inv, D*inv)

H, V, D = scaled(I(t0))
h, v = H/t0**2, V/t0**3
for i in range(1044):
    x = p+t0+i*step
    h2 = x-6*h*h
    h3 = 1-12*h*v
    acceleration = I(h2.lo, (h2+step*h3).hi)
    u = I(0,step)
    xu = x+u
    hu = h+u*v+u*u*acceleration/2
    vu = v+u*acceleration
    curvature(xu, hu, vu, xu*hu-2*hu*hu*hu-vu*vu/2)
    h, v = h+step*v+step**2*acceleration/2, v+step*acceleration
print("PASS longitudinal and transverse curvature tests")
