# Complete elliptic isogeny class for the quadratic factor of 11.b.
# Run with sage isogeny_class.sage in a fresh session (SageMath 10.7 or later).
from sage.all import *
from sage.env import SAGE_VERSION

proof.all(True)
K = QuadraticField(11, 'w')
w = K.gen()
s = QQ(4)/5
r = (112 + 2*w)/125
c = s*(r-1)
b = r*c
E = EllipticCurve(K, [1-c, -b, -b, 0, 0])
assert E(0, 0).order() == 11
assert not E.has_cm()

# Independent cross-check against the equation recorded in 11.b.json.
# The square root in that data file satisfies t^2=11/9.
def census_factor(t):
    return EllipticCurve(K, [0, 231127+245157*t/2, 0,
                            35453800064+32100160128*t,
                            -25720176771072-23270636126208*t])
assert any(E.is_isomorphic(census_factor(t)) for t in (w/3, -w/3))

primes = E.reducible_primes(algorithm='Billerey')
assert primes == [11]
isoclass = E.isogeny_class(algorithm='Billerey')
assert len(isoclass) == 2
assert isoclass.matrix() == matrix(ZZ, [[1,11],[11,1]])
print('SageMath', SAGE_VERSION)
print('Billerey reducible primes:', primes)
print('Isogeny degree matrix:')
print(isoclass.matrix())
for member in isoclass:
    invariants = list(member.torsion_subgroup().invariants())
    assert invariants == ([11] if E.is_isomorphic(member) else [])
    print('a-invariants:', member.a_invariants(), 'torsion:', invariants)
print('ALL_CHECKS_PASSED')
