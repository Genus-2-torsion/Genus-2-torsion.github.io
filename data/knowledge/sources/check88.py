"""Finite verifications for split-88.tex, Python 3.9+, no dependencies.

The geometric arguments and the rank calculations by descent are in the text.
The tests here cover the intersections in Lemma 4, the group enumeration in
Corollary 2, the local descent matrix, and point counts for Lemma 7.
"""
from itertools import product, combinations_with_replacement
from math import gcd


def add(p, q):
    return tuple((a+b) % 8 for a, b in zip(p, q))


def mul(k, p):
    return tuple(k*a % 8 for a in p)


def scale(k, group):
    return frozenset(mul(k, p) for p in group)


def subgroups(T):
    # All subgroups in (Z/8)^2 need at most two generators.
    cyclic = [frozenset(mul(k, p) for k in range(8)) for p in T]
    return {frozenset(add(p, q) for p in U for q in V)
            for U in cyclic for V in cyclic}


def involutions():
    for a, b, c, d in product(range(4), repeat=4):
        if (a*d-b*c) % 4 != 1:
            continue
        def C(p, a=a, b=b, c=c, d=d):
            x, y = p
            return ((a*x+b*y) % 8, (c*x+d*y) % 8)
        if all(C(C(p)) == p for p in ((2, 0), (0, 2))):
            yield C


def shape(G):
    return (len(G), len(scale(2, G)), len(scale(4, G)))


def check_intersections():
    W = frozenset(product(range(8), repeat=2))
    E4 = scale(2, W)
    E2 = scale(4, W)
    T28 = frozenset(product(range(8), (0, 4)))
    candidates = set()
    for T in (T28, E4):
        # All smaller possible T embed in one of these two groups.
        sub = subgroups(T)
        for H, S in product(sub, repeat=2):
            # For j=1,2,4, compare |j S| to |(j W + H)/H|.
            if any(len(scale(j, S))*len(scale(j, W) & H) != len(scale(j, W))
                   for j in (1, 2, 4)):
                continue
            for n in (1, 2, 4, 8):
                if len(scale(n, H)) != 1:
                    continue
                # (1+c) is doubling on H intersect S.
                if len(scale(2, H & S)) > len(scale(n, W)):
                    continue
                if len(scale(n, W)) * len(E2 & H & S) > len(S):
                    continue
                if n >= 4:
                    viable = False
                    for C in involutions():
                        if any(C(p) != p for p in E4 & H):
                            continue
                        # Use (1+c) j S = j n W whenever j S lies in E[4].
                        if all(len({add(p, C(p)) for p in scale(j, S)})
                               == len(scale(j*n, W)) for j in (1, 2, 4)
                               if scale(j, S) <= E4):
                            viable = True
                            break
                    if not viable:
                        continue
                assert T == E4 and n >= 4
                candidates.add((shape(H), shape(S)))
    a, b = shape(E2), shape(E4)
    assert candidates == {(a, b), (b, a)}
    print('Subgroups of [8,8]:', len(subgroups(W)))
    print('Surviving (H,S) types: ([2,2],[4,4]), ([4,4],[2,2])')


def check_256():
    # 2-rank <= 4, 4-rank <= 2, no 64-point, no [8,8].
    options = {tuple(2**j for j in row)
               for r in range(1, 5)
               for row in combinations_with_replacement(range(1, 6), r)
               if sum(row) == 8 and sum(j >= 2 for j in row) <= 2
               and sum(j >= 3 for j in row) <= 1}
    assert options == {(2, 4, 32), (2, 2, 2, 32), (2, 2, 4, 16)}
    # For W=[2,2,4,16], H=S=T and nW=2T, with exp(T) dividing n.
    for T in ((2, 8), (4, 4)):
        for n in (max(T), 2*max(T), 4*max(T)):
            def image(d, A):
                return tuple(a//gcd(d, a) for a in A if a//gcd(d, a) > 1)
            assert image(n, (2, 2, 4, 16)) != image(2, T)
    print('Remaining order-256 groups:', sorted(options - {(2, 2, 4, 16)}))


def squareclass(a):
    assert a
    v = 0
    while a % 2 == 0:
        a //= 2
        v ^= 1
    return (int(a % 8 in (3, 7)), v, int(a % 8 in (3, 5)))


def check_descent():
    assert squareclass(1-4**4) == (0, 0, 0)
    assert squareclass(11**5-11) == (0, 0, 0)
    rows = [(-1, -1, 1), (1, 4, 2), (-1, -2, 4), (1, -3, 5), (11, 10, 12)]
    rows = [sum((squareclass(r) for r in row), ()) for row in rows]
    local = set()
    global_candidates = []
    for mask in range(32):
        v = tuple(sum(row[j] for i, row in enumerate(rows) if mask >> i & 1) % 2
                  for j in range(9))
        local.add(v)
        if not any(v[2::3]):
            global_candidates.append(mask)
    assert len(local) == 32 and global_candidates == list(range(8))
    print('Local descent classes: 32, compatible with rational components: 8')


def counts(p):
    chi = [0]+[-1]*(p-1)
    for x in range(1, p):
        chi[x*x % p] = 1
    D = p+1+sum(chi[(x**3+x) % p] for x in range(p))
    C = p+1+sum(chi[(x**5-x) % p] for x in range(p))
    # Work in Fp[u]/(u^2-d), evaluating the character via the norm.
    d = chi.index(-1)
    C2 = p*p+1
    for x, y in product(range(p), repeat=2):
        a, b = x, y
        for _ in range(4):
            a, b = (a*x+d*b*y) % p, (a*y+b*x) % p
        C2 += chi[((a-x)**2-d*(b-y)**2) % p]
    J = (C*C+C2)//2-p
    return D, C, J


if __name__ == '__main__':
    check_intersections()
    check_256()
    check_descent()
    for p, expected in [(5, (4, 6, 16)), (13, (20, 14, 144)), (17, (16, 30, 576))]:
        assert counts(p) == expected
        print('p =', p, '  #D, #C, #J =', expected)
    print('ALL CHECKS PASSED')
