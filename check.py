"""Finite rational checks for selected calculations in PC-90798."""

from fractions import Fraction as F
from math import comb


def require(value):
    if not value:
        raise ArithmeticError("identity or bound failed")


def test_pole():
    """The circle estimate is an input. Check conversion and majorants."""
    radius, h = F(7, 10), F(41, 10**7)
    center = F(770766, 323285)
    require(F("2.38") < center - h and center + h < F("2.39"))
    shifted = (1 - h) ** (-5) - 1
    require(shifted > sum(comb(n, 4) * h**(n - 4) for n in range(5, 20)))
    a2 = F(19949, 321055) + shifted + radius * F(235, 10**7) / (radius - h)**5
    require(a2 < F("0.064"))
    scale = F(7, 4)
    b = [F(x, 1000) for x in (240, 292, 200, 0, 190, 270, 250, 120, 100, 150)]
    require((center + h) / 10 <= b[0] and scale / 6 <= b[1])
    require(scale**2 * a2 < b[2] and all(x <= F("0.30") for x in b))
    for n in range(4, 10):
        total = sum(b[j] * b[n - 4 - j] for j in range(n - 3))
        require(6 * scale**4 * total <= (n + 5) * (n - 2) * b[n])
    coef = 6 * scale**4 * F("0.30")
    require(coef * 7 < 15 * 8 and 2 * 10 + 3 - coef > 0)
    # cos(pi/5) = (1+sqrt(5))/4 > 1617/2000.
    lo = F(1617, 2000)
    require((4 * lo - 1)**2 < 5)
    require(F(37, 20) * lo > F("1.48"))
    require(1 / lo**2 - 1 < F("0.73")**2)
    for u in (F("1.48"), F("2.39")):
        require((F("2.39") - u)**2 + (F("0.73") * u)**2 < scale**2)


def test_matching(q, s, L, r, depth):
    """Compare the two recurrences (M1) and (M7)-(M8) at exact parameters."""
    a = 1 / (2 * s * r)
    gamma = L / (2 * s)
    lam = 4 * q * s * L
    c5, k5 = q * r**2 / (9 * lam), lam**2 * r / (3 * q**2)
    require(6**5 * c5**2 * k5 == (2 * r)**5)
    require(c5 == k5**2 * (q / lam)**5)
    require(L * q / (2 * lam) == 1 / (8 * s))

    b = [F(1)]
    A = [1 / a]
    for j in range(1, depth + 1):
        alpha = 1 - 5 * (j - 1)
        v = sum((b[i] * b[j-i] for i in range(1, j)), F(0))
        b.append(-v / 2 - q * r**2 * alpha * (alpha - 2) * b[-1] / (2 * lam))
        base = a**3 * alpha * (alpha - 2) * (alpha - 4) * A[-1] / (64 * s**4)
        src = base + gamma * a * sum(
            A[i] * (1 - 5 * (j - i)) * A[j-i] for i in range(1, j))
        A.append(-src / ((2 - 5*j) * gamma))
        require(A[j] == b[j] * a**(5*j - 1))
        require(b[j] * (-1)**(j + 1) > 0)
    require(b[1] / (2*r)**2 == q / (8 * lam))


def main():
    test_pole()
    print("Pole enclosure arithmetic and Laurent majorant passed")
    n = 0
    for amp in (F(1, 17), F(1, 5), F(1, 2)):
        u = amp**2
        for saturation in (0, 1):
            q = 1 / (amp * (1 + saturation * u))
            s = q * u
            L = (3 + saturation*u) / (4 * (1 + saturation*u))
            Lm = saturation / (4 * q * (1 + saturation*u)**2)
            coef = (3 - 4*L)/(2*s) + Lm/L
            expected = amp * (4 + u)/(3 + u) if saturation else F(0)
            require(coef == expected)
            for r in (F(1, 21), F(7, 3)):
                test_matching(q, s, L, r, 12)
                n += 1
    print("Matching through order 12 for", n, "parameter choices passed")


if __name__ == "__main__":
    main()
