// Exact torsion and quadratic elliptic quotients of the companion to 11.b.
SetQuitOnError(true);
SetColumns(0);
Q := Rationals();
R<x> := PolynomialRing(Q);
f := R![-43836317320,-157651149400,-4191120904,326120321016,
         -93053413754,-53581031242,-4868750078];
assert IsSquarefree(f);
C := HyperellipticCurve(f);
assert Genus(C) eq 2;
K<w> := QuadraticField(11);
function EllipticFactor(v)
    return EllipticCurve([Parent(v)|1,1+v,0,-1915530*v-7015780,
                                           -9092165486*v-30362484896]);
end function;
k := GF(881);
assert (k!183)^2 eq 11;
red := [AbelianInvariants(AbelianGroup(EllipticFactor(k!v))) : v in [183,-183]];
assert Seqset(red) eq {[891],[11,77]};
print "Conjugate reductions at 881:",red;
CK := ChangeRing(C,K);
G,action := AutomorphismGroup(CK);
quotients := [];
for a in G do
    if Order(a) ne 2 then continue; end if;
    D := CurveQuotient(AutomorphismGroup(CK,[action(a)]));
    if Genus(D) ne 1 then continue; end if;
    E := Type(D) eq CrvEll select D else Jacobian(GenusOneModel(D));
    Append(~quotients,E);
end for;
assert #quotients eq 2;
assert &and[&or[IsIsomorphic(E,EllipticFactor(v)): E in quotients]:v in [w,-w]];
print "Both elliptic quotient Jacobians have the prescribed K-isomorphism classes.";
for E in quotients do
    assert #TorsionSubgroup(E) eq 1;
end for;
print "Both elliptic quotients have trivial K-rational torsion.";
// The kernel of either elliptic projection is the other elliptic subvariety.
// It follows that the entire Jacobian has trivial K-rational torsion.
print "ALL_CHECKS_PASSED";
quit;
