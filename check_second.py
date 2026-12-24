"""Exact Laurent-polynomial checks for second.md and normal.md."""
from fractions import Fraction as Q


class Laurent(dict):
    # Initial exponents are in the order s, mu, sqrt(T), y, f, f', m2.
    unit = (0,) * 7

    def __init__(self, value):
        terms = value if isinstance(value, dict) else {self.unit: Q(value)}
        super().__init__((p, c) for p, c in terms.items() if c)

    def __add__(self, rhs):
        terms = self.copy()
        for p, c in Laurent(rhs).items():
            terms[p] = terms.get(p, 0) + c
        return Laurent(terms)

    __radd__ = __add__

    def __neg__(self):
        return Laurent({p: -c for p, c in self.items()})

    def __sub__(self, rhs):
        return self + (-rhs)

    def __rsub__(self, lhs):
        return -self + lhs

    def __mul__(self, rhs):
        terms = {}
        for p, c in self.items():
            for q, d in Laurent(rhs).items():
                pq = tuple(i+j for i, j in zip(p, q))
                terms[pq] = terms.get(pq, 0) + c*d
        return Laurent(terms)

    __rmul__ = __mul__

    def __pow__(self, k):
        if k < 0:
            (p, c), = self.items()
            return Laurent({tuple(i*k for i in p): c**k})
        v = Laurent(1)
        for _ in range(k):
            v *= self
        return v

    def __truediv__(self, rhs):
        return self * Laurent(rhs)**-1

    def __rtruediv__(self, lhs):
        return lhs * self**-1

    def diff(self, i):
        d = {}
        for p, c in self.items():
            if p[i]:
                q = list(p)
                q[i] -= 1
                d[tuple(q)] = c*p[i]
        return Laurent(d)


s, mu, t, y, f, g, m = [
    Laurent({tuple(int(i == j) for j in range(7)): Q(1)}) for i in range(7)
]
L, K = Q(3, 4), Q(1, 4)
T, r, beta = t**2, mu**2/(4*s), 1/(8*s)
Z, b = y - r*L**2*T**2/2, r*L
d1 = r/(2*mu)
c2, c3 = 2*b*d1/3, -b**2*d1/(6*r)
f2 = (r*L*y - L*f**2/2)/beta


def dy(u, k=1):
    for _ in range(k):
        u = u.diff(3) + g*u.diff(4) + f2*u.diff(5)
    return u


# Time derivative holds Z fixed, even when the input uses y.
def dt(u):
    return u.diff(2)/(2*t) + r*L**2*T*dy(u)


def verify(label, expression):
    if expression:
        raise ArithmeticError(label, dict(expression))
    print("PASS", label)


I = y*f - f**3/(6*r) - beta*g**2/(2*r*L)
P = f - b*T
v = -d1*t*y + c3*t**5
V = v*g + c2*t**3
N1, N2 = -r*Z/(mu*t), -(m+r/2)*Z/(2*s)+beta*f2/(2*s)
verify("primitive", dy(I)-f)
verify("leading", dt(P)+L*P*dy(P)+beta*dy(P, 3))


def linear(u):
    return dt(u) + L*dy(P*u) + beta*dy(u, 3)


verify("first", linear(V)-K*N1*g+2*d1*beta*t*dy(P, 3))
# Use uncombined pressure and both parts of the transverse correction.
pressure1 = beta*mu*t/(4*s)
pressure2 = beta*((P+m*T)/(4*s)+(mu*t/(4*s))**2)
forcing = (K*N2*g + (K*N1-L*V)*dy(V)
           - dy(pressure1*dy(V, 2)+pressure2*dy(P, 2)+beta*dy(N2, 2)))
gamma = (m+r/2)/(8*s)
zeta, phi = d1**2/2-gamma, gamma*r*L**2/2-5*d1*c3/2
forcing8 = ((zeta*y+phi*T**2)*g + (2*zeta+3*r/(16*s))*beta*T*dy(f, 3)
            + beta/s*(f*dy(f, 3)/8+g*f2))
verify("Se8", forcing-linear(v**2*f2/2)-forcing8)
W = (13*f**2/80+3*g*I/40-3*r*y/8)/s
B = (-2*f**2+g*I+15*r*y)/7
S = B - b*T*(2*f+y*g) + 5*b**2*T**2/2 - 5*b**2*L*T**3*g/6
verify("homogeneous", linear(S))
lam = 3*m/(10*s*r)+7/(40*s)
R = (v**2*f2/2 + zeta*(T*y*g-b*T**2/2) + (phi+zeta*r*L**2/2)*T**3*g/3
     + 3*r*T*(2*y*g-f)/(80*s) + W + lam*S)
verify("Se5-Se7", linear(R)-forcing)
chi_over_alpha = -3*m/mu**2
C = chi_over_alpha - 3/(16*s)-1/(4*s)
verify("Se9", -2*r*C/3-lam*5*r/3)
sech_m = -mu**2*27/(48*s)
sech_lam = 3*sech_m/(10*s*r)+7/(40*s)
verify("sech parameter", sech_lam+1/(2*s))
verify("Se2", -W-sech_lam*B+r*L*y/(2*s)+5*f**2/(16*s)
       -(2*f**2-g*I+510*r*y)/(280*s))

# General law. The jet variables are independent. After \dot U is eliminated
# the expression R_exp involves U through order three. The linear operator
# can therefore require spatial derivatives through order six.
Laurent.unit = (0,) * 18
s, mu, t, y, f, fp, m, L, Lm, L2, beta2, *U = [
    Laurent({tuple(int(i == j) for j in range(18)): Q(1)}) for i in range(18)
]
T, r, beta = t**2, mu**2/(4*s), 1/(8*s)
Z, b, K = y - r*L**2*T**2/2, r*L, 1-L
Sm = (1-2*L)/2
betam = -beta*Sm/s
theta = beta*(4*L-3)/(4*s)
a, h, e = K*mu/(2*s), mu*Lm, mu*betam/beta
g = 2*a + h/L - e
f2 = (r*L*y-L*f**2/2)/beta


def space(u, k=1):
    for _ in range(k):
        if u.diff(17):
            raise ArithmeticError("need a higher spatial jet")
        u = (u.diff(3) + fp*u.diff(4) + f2*u.diff(5)
             + sum(U[j+1]*u.diff(11+j) for j in range(6)))
    return u


def operator(u):
    return L*space(f*u) + beta*space(u, 3)


Ut = g*beta*t*space(f, 3) - operator(U[0])


def evolve(u):
    if any(u.diff(11+j) for j in range(4, 7)):
        raise ArithmeticError("need a higher mixed jet")
    return (operator(u) + u.diff(2)/(2*t)
            + sum(space(Ut, j)*u.diff(11+j) for j in range(4)))


I = y*f - f**3/(6*r) - beta*fp**2/(2*r*L)
C2, C3 = 2*(b*a-r*h)/3, 2*b*h/3-b**2*a/(6*r)
v = -a*t*y+C3*t**5
W = v*fp+C2*t**3+U[0]
P = f-b*T
N1, N2 = -r*Z/(mu*t), -(m-2*r*Sm)*Z/(2*s)+beta*f2/(2*s)
forcing = (-L*W*space(W) - mu*t*Lm*space(P*W) + K*N1*space(W)
           + (K*N2-mu*t*Lm*N1-Lm*P**2/2-L2*T*P)*fp
           - space(beta*space(N2, 2)+mu*t*betam*space(W, 2)
                   + (betam*P+beta2*T)*f2+theta*fp**2))
quadratic = g*beta*t*U[3] - L*U[0]*U[1]
gamma = K*(m-2*r*Sm)/(2*s)-r*Lm
Ay = a**2/2-gamma-r*Lm
At = gamma*r*L**2/2-5*a*C3/2-h*C2+b*L2-b**2*Lm/2
Ar = a*h+b*Lm-L2
Ab = (3*a**2 - a*(3*g-2*h/L) - Q(4, 3)*(h/L-a)*g
      + (L2-b*Lm)/L + (b*betam-beta2)/beta)
d = r*(Ar-L*Ay)/2
omega = (Ab-2*Ay)/5
c1 = K/(2*s)+omega/(r*L)
c2 = (5-4*L)/(2*s)+Lm/L-2*omega/(r*L)
first = v**2*f2/2 + v*U[1] + Q(2, 3)*(h/L-a)*t**3*Ut
target7 = ((Ay*y+At*T**2)*fp+r*Ar*T+Ab*beta*T*space(f, 3)
           + beta*(K/(2*s)*f*space(f, 3)+((5-4*L)/(2*s)+Lm/L)*fp*f2))
verify("No4-No7", forcing - evolve(first) - quadratic - target7)
B = (-2*f**2+fp*I+15*r*y)/7
S = B - b*T*(2*f+y*fp) + 5*b**2*T**2/2 - 5*b**2*L*T**3*fp/6
verify("No8 homogeneous", evolve(S))
W0 = (c2/4-5*c1/14)*f**2+3*c1*fp*I/7+(-c2/2+3*c1/7)*r*y
explicit = Ay*T*y*fp+d*T**2+(At-L*d)*T**3*fp/3+omega*T*(2*y*fp-f)+W0
verify("No8 particular", evolve(explicit) - target7)
