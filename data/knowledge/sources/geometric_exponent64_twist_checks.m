// Independent Magma check of Lemma 2 (Section 7) of geometric_exponent64_obstruction.tex.
// C: Y^2 = X(X^2+1)(X^2-2X-1), the -1 twist of the model y^2 = x(x^2+1)(x^2+2x-1) of X_1(16)
// after X -> -X.  Checks: discriminant, rank 0 (RankBounds and the 2-Selmer group),
// J(Q) = J[2](Q) = (Z/2)^2, the point counts at 3 and 5 used in the note, and C(Q).
// Run: magma -b geometric_exponent64_twist_checks.m
SetColumns(0);
SetMemoryLimit(8*10^9);
P<x> := PolynomialRing(Rationals());
f := x*(x^2+1)*(x^2-2*x-1);
f16 := x*(x^2+1)*(x^2+2*x-1);
assert Evaluate(f, -x) eq -f16;
print "disc f =", Discriminant(f), Factorization(Integers()!Discriminant(f));
assert Discriminant(f) eq -2^11;
C := HyperellipticCurve(f);
J := Jacobian(C);
lo, hi := RankBounds(J);
print "RankBounds J:", lo, hi;
assert lo eq 0 and hi eq 0;
print "2-Selmer group:", TwoSelmerGroup(J);
T, m := TorsionSubgroup(J);
print "J(Q)_tors:", AbelianInvariants(T), [m(t) : t in T];
assert AbelianInvariants(T) eq [2, 2];
for p in [3, 5] do
  Cp := ChangeRing(C, GF(p));
  n1 := #Cp; n2 := #ChangeRing(C, GF(p^2)); nJ := #Jacobian(Cp);
  print "p =", p, "#C(F_p) =", n1, "#C(F_p^2) =", n2, "#J(F_p) =", nJ;
  assert nJ eq (n1^2 + n2) div 2 - p;
end for;
assert #Jacobian(ChangeRing(C, GF(3))) eq 4 and #Jacobian(ChangeRing(C, GF(5))) eq 40;
print "C(Q) by Chabauty0:", Chabauty0(J);
C16 := HyperellipticCurve(f16);
print "IsIsomorphic(C, QuadraticTwist(C16, -1)):", IsIsomorphic(C, QuadraticTwist(C16, -1));
assert IsIsomorphic(C, QuadraticTwist(C16, -1));
print "TWIST_CHECKS_DONE";
quit;
