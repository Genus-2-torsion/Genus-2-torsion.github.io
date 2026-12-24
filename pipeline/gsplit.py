#!/usr/bin/env python3
"""Candidates for genus-2 Jacobians simple over Q and split over Qbar.

Run python3 pipeline/gsplit.py from the census checkout. The derivation
and proof links are in candidates.html#gsplit-candidates.
"""

from itertools import combinations_with_replacement
from math import prod

from common import DATA, read_json, split_candidates_csv


def allowed_two(t):
    """Apply the Weil pairing and the order-64, [8,8] and [4,32] theorems."""
    if sum(d >= 4 for d in t) > 2 or sum(d >= 8 for d in t) > 1:
        return False
    if 64 in t:
        return t in {(64,), (2, 64)}
    if 32 in t and len(t) >= 2 and t[-2] >= 4:
        return t == (2, 4, 32)
    # A subgroup [2,2,4,16] forces splitting over Q.
    return not (len(t) == 4 and t[-2] >= 4 and t[-1] >= 16)


def combine(two, odd):
    """Multiply coprime primary invariant factors, aligning the largest factors."""
    n = max(len(two), len(odd))
    left = (1,) * (n - len(two)) + two
    right = (1,) * (n - len(odd)) + odd
    return tuple(a * b for a, b in zip(left, right))


def candidates():
    two = {t for rank in range(5)
           for t in combinations_with_replacement((2, 4, 8, 16, 32, 64), rank)
           if allowed_two(t)}
    # When 3 divides the order and all prime divisors are 2 or 3, the
    # 3-primary type controls the size of the 2-primary part.
    cyclic = {combine(t, a) for t in two if prod(t) <= 16 for a in ((3,), (9,))}
    plane = {combine(t, a) for t in two if prod(t) <= 4 for a in ((3, 3), (3, 9))}
    large_three = {(27,), (81,)}
    # These are full groups, including the permitted cofactors.
    five = {(5,), (10,), (20,), (2, 10), (15,), (25,), (50,), (100,), (2, 50)}
    seven = {(7,), (14,), (21,), (49,)}
    other = {(11,), (121,), (19,)}
    return two | cyclic | plane | large_three | five | seven | other


def candidates_csv(groups):
    return split_candidates_csv(groups, candidates(), "gsplit")


if __name__ == "__main__":
    print(candidates_csv(read_json(DATA / "groups.json")["groups"]), end="")
