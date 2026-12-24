"""Exact checks for the correction. No integration of the wave equation."""

from fractions import Fraction as F


def check(equal):
    if not equal:
        raise ArithmeticError("profile identity failed")


def verify(h, kappa, root_V1, V2, V3, expected):
    # Positive amplitude h and three derivatives of V at u=h^2.
    u = h**2
    # In the test cases V'(u) is a square with the given positive root.
    s = h * root_V1
    V1 = root_V1**2
    q = s / u
    lam = 3 * V1 + u * V2
    L = lam / (4 * V1)
    Lu = ((V2 + u * V3) * V1 - u * V2**2) / (4 * V1**2)
    Lm = -Lu / (2 * q)
    Sm = -(V1 + u * V2) / (4 * q * s)
    beta = 1 / (8 * s)
    c = 2 * beta * kappa**2 / L
    r = 3 * c**2 * kappa
    mu2 = 4 * s * r
    gamma = L / (4 * s)
    check(Sm == (1 - 2 * L) / 2)
    check(c**5 == q * r**2 / (9 * lam))
    check(kappa**5 == lam**2 * r / (3 * q**2))
    check(kappa * r * L**2 / 2 == 6 * (beta * kappa**3)**2)
    # The four coefficients in the transformed (Lin9), divided by mu.
    b = r * L
    a1 = (1 - L) / mu2
    a2 = 2 * (Lm + b * a1) / 3
    c1 = -2 * r * a1
    c2 = r * (2 * a1 * b - a2)
    c3 = a2 * b - a1 * b**2
    check(c1 / 2 == -r * (1 - L) / mu2)
    check(b * c1 + F(3, 2) * c2 == -r * Lm)
    check(L * c2 + F(5, 2) * c3 == Lm * b + a1 * b**2 / 2)
    factor = Lm / L + Sm / s - 2 * c1
    check(factor == -u * (4 * V2 + u * V3) / (2 * s * lam))
    check(factor == expected)
    # Coefficients in (P2) and (F2), to the fourth power with pi
    # and the common constitutive factor divided out.
    d04 = F(1, 6 * 256**4)
    profile = (6 * c)**4 * mu2**2 * d04 / ((beta * kappa**3)**2 * (kappa * s)**7)
    ray = (3 * q / (128 * lam))**4 * (2 * r) / (gamma**2 * s**7)
    check(profile == ray)


def main():
    cases = 0
    for h in (F(1, 25), F(1, 7), F(1, 2)):
        u = h**2
        for kappa in (F(1, 11), F(1), F(7, 2)):
            for sign in (-1, 0, 1):
                # V(u) = u/(1+sign*u).
                d = 1 + sign * u
                verify(h, kappa, 1 / d, -2 * sign / d**3, 6 * sign**2 / d**4,
                       sign * h * (4 + sign * u) / (3 + sign * u))
                cases += 1
            for b in (F(1, 10), F(-1, 10)):
                # V'(u) = (1+b*u)^2.
                w = 1 + b * u
                expected = -b * h * (4 + 5 * b * u) / (w**2 * (3 + 5 * b * u))
                verify(h, kappa, w, 2 * b * w, 2 * b**2, expected)
                cases += 1
    print("Exact profile normalizations and coefficient checks passed for", cases, "cases")


if __name__ == "__main__":
    main()
