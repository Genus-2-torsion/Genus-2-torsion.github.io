"""Finite checks for Lemma 2 (Section 7) of the census note geometric_exponent64_obstruction.tex.
Run with python3 geometric_exponent64_checks.py. Only Python's standard library is needed.
C: y^2 = x(x^2+1)(x^2-2x-1). The note explains the descent inputs.
"""
from itertools import product


def mul(x, y, d):
    """Multiply coefficient pairs for a + b sqrt(d)."""
    a, b = x
    c, e = y
    return (a*c + d*b*e, a*e + b*c)


def norm(x, d):
    a, b = x
    return a*a - d*b*b


def scalar_square(a):
    assert a
    while a % 4 == 0:
        a //= 4
    return a % 8 == 1


residues = {
    d: {tuple(c % 8 for c in mul(x, x, d))
        for x in product(range(8), repeat=2)}
    for d in (-1, 2)
}


def quadratic_square(x, d):
    """Square in Q_2(sqrt(d)), d=-1 or 2, for an integral nonzero input."""
    a, b = x
    assert a or b
    # Divide by (1+i)^2 = 2i or (sqrt(2))^2 = 2 as long as possible.
    while a % 2 == b % 2 == 0:
        a, b = (b//2, -a//2) if d == -1 else (a//2, b//2)
    if norm((a, b), d) % 2 == 0:
        return False  # valuation one
    return (a % 8, b % 8) in residues[d]  # Hensel for units


def multiply(x, y):
    return (x[0]*y[0], mul(x[1], y[1], -1), mul(x[2], y[2], 2))


def local_square(x):
    return (scalar_square(x[0]) and quadratic_square(x[1], -1)
            and quadratic_square(x[2], 2))


def products(gens):
    # Index = bit mask, first generator corresponds to bit 0.
    out = [(1, (1, 0), (1, 0))]
    for g in gens:
        out += [multiply(t, g) for t in out]
    return out


def descent():
    S = [(1, (0, 1), (1, 0)), (2, (1, 1), (1, 0)),
         (1, (1, 0), (-1, 0)), (-1, (1, 0), (1, 1)),
         (-2, (1, 0), (0, 1))]
    for a, b, c in S:
        assert a * norm(b, -1) * norm(c, 2) in (1, 4)
    # Check that the two non-Weierstrass local divisors exist.
    assert scalar_square(-391)  # f(1/4) = -391 / 1024
    z = (1, 2)
    u, v = mul(z, z, -1)
    fz = mul(z, mul((u+1, v), (u-3, v-4), -1), -1)
    assert fz == (60, 0) and quadratic_square(fz, -1)
    L = [(-1, (0, -1), (-1, -1)), (1, (2, -2), (4, 2)),
         (1, (1, -4), (-3, -4)), (5, (4, -2), (6, 0))]
    local = products(L)
    assert [i for i, t in enumerate(local) if local_square(t)] == [0]
    matches = [(m, n) for m, g in enumerate(products(S))
               for n, t in enumerate(local) if local_square(multiply(g, t))]
    print("Matching (global, local) masks:", matches)
    assert [m for m, n in matches] == [0, 13, 23, 26]


def counts(p):
    d = next(k for k in range(2, p) if pow(k, (p-1)//2, p) == p-1)

    def chi(a):
        t = pow(a, (p-1)//2, p)
        return -1 if t == p-1 else t

    n1 = p + 1 + sum(chi(x*(x*x+1)*(x*x-2*x-1)) for x in range(p))
    n2 = p*p + 1
    for a, b in product(range(p), repeat=2):
        z = (a, b)
        u, v = mul(z, z, d)
        fz = mul(z, mul((u+1, v), (u-2*a-1, v-2*b), d), d)
        n2 += chi(norm(fz, d))  # quadratic character via the norm
    j = (n1*n1+n2)//2 - p  # Sym^2(C) is the blow-up of J at 0
    print("p = %d: #C(F_p) = %d, #C(F_p^2) = %d, #J(F_p) = %d"
          % (p, n1, n2, j))
    return j


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O so that assertions are enabled.")
    descent()
    assert [counts(p) for p in (3, 5)] == [4, 40]
    print("All checks passed.")
