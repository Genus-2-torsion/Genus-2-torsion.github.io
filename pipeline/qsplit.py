#!/usr/bin/env python3
"""List exact torsion groups left by the census results for Jacobians split over Q.

Run python3 pipeline/qsplit.py from the census checkout. Only the standard
library and the census data and proofs are needed. No curves are searched.
"""

import csv
import io
from itertools import combinations, product
from math import gcd

import knowledge
from common import DATA, group_bracket, group_key, group_order, group_sort_key, read_json


# The list in Mazur's theorem is closed under taking subgroups, so it
# applies both to the elliptic kernel and to the image in the quotient.
MAZUR = [()] + [(n,) for n in range(2, 11)] + [(12,)] + [(2, 2*m) for m in range(1, 5)]


def determinant(rows):
    if not rows:
        return 1
    return sum((-1)**i * a * determinant([r[:i] + r[i+1:] for r in rows[1:]])
               for i, a in enumerate(rows[0]) if a)


def invariant_factors(rows):
    """Successive quotients of the gcds of the minors of a full-rank presentation."""
    n = len(rows)
    previous = 1
    factors = []
    for k in range(1, n + 1):
        indices = list(combinations(range(n), k))
        divisor = gcd(*(determinant([[rows[i][j] for j in cols] for i in subset])
                        for subset in indices for cols in indices))
        factor, remainder = divmod(divisor, previous)
        assert not remainder and factor > 0
        if factor != 1:
            factors.append(factor)
        previous = divisor
    return tuple(factors)


def extensions(kernel, image):
    """Present every abelian extension of image by kernel.

    For a lift y of a generator of order b, choose b*y in kernel/b*kernel.
    Changing lifts accounts for all other choices. The resulting block
    triangular relation matrix has determinant |kernel|*|image|.
    """
    diag = kernel + image
    rows = [[d if i == j else 0 for j in range(len(diag))] for i, d in enumerate(diag)]
    positions = list(product(range(len(kernel), len(diag)), range(len(kernel))))
    for entries in product(*(range(gcd(diag[i], diag[j])) for i, j in positions)):
        for (i, j), value in zip(positions, entries):
            rows[i][j] = -value
        yield invariant_factors(rows)


def candidates():
    # If T has three factors divisible by 4, doubling the rational 4-torsion
    # gives an isotropic subspace of dimension >= 3 in the symplectic J[2].
    return {t for a, b in product(MAZUR, repeat=2) for t in extensions(a, b)
            if sum(d % 4 == 0 for d in t) <= 2}


def candidates_csv(groups):
    census = {tuple(g["group"]): g for g in groups}
    remaining = {t for t in candidates() if "qsplit" not in knowledge.exclusions_record(group_key(t))}
    for t, g in census.items():
        if g["known"]["qsplit"] and t not in remaining:
            raise ValueError(f"{t}: split example outside the candidate list")
    out = io.StringIO()
    writer = csv.writer(out, lineterminator="\n")
    writer.writerow(["group", "order", "rank", "split_over_Q", "example_split_over_Q", "census_key"])
    for t in sorted(remaining, key=group_sort_key):
        g = census.get(t)
        examples = g["classes"]["qsplit"] if g else []
        writer.writerow([group_bracket(t), group_order(t), len(t), "realized" if examples else "open",
                         examples[0]["id"] if examples else "", group_key(t) if g else ""])
    return out.getvalue()


if __name__ == "__main__":
    print(candidates_csv(read_json(DATA / "groups.json")["groups"]), end="")
