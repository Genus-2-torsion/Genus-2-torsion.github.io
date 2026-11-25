// Arithmetic certificate for the uniqueness of X_1(18) in the
// geometrically split, Q-simple order-21 cell. Run with magma -b qsimple_21_unique_checks.m.
SetColumns(0);
Q := Rationals();
P<x> := PolynomialRing(Q);
L<u> := NumberField(x^3 - 3*x + 1);
PL := PolynomialRing(L);
coefficients := [[-9695,-364985], [-95,-697], [-5,5], [25,1]];
Es := [EllipticCurve([Q|1,-1,1,v[1],v[2]]) : v in coefficients];
E := Es[3];
assert aInvariants(EllipticCurve("162b1")) eq aInvariants(E);
exhaustive := IsogenousCurves(E);
assert #exhaustive eq 4;
assert forall{C : C in Es | #[D : D in exhaustive | IsIsomorphic(C,D)] eq 1};
print "The complete rational isogeny class is 162.c1 through 162.c4.";
for p in [5,101] do
    assert p mod 9 notin {1,8} and TraceOfFrobenius(E,p) eq 0;
    printf "p = %o is inert in Q(zeta_9)^+ and a_p = 0.\n",p;
end for;
assert TraceOfFrobenius(E,11) eq -3;

for i in [1..4] do
    C := Es[i];
    // A cyclic order-3 kernel is specified by the common abscissa of
    // its two generators. This checks all rational degree-three edges.
    roots3 := Roots(DivisionPolynomial(C,3));
    assert #roots3 eq 1;
    other := IsogenyFromKernel(C,x-roots3[1][1]);
    assert IsIsomorphic(other,Es[[2,1,4,3][i]]);
    a,b,c,d,e := Explode(aInvariants(C));
    CL := ChangeRing(C,L);
    roots7 := [t[1] : t in Roots(PL!DivisionPolynomial(C,7))];
    orders := [];
    for x0 in roots7 do
        ok,s := IsSquare((a*x0+c)^2 + 4*(x0^3+b*x0^2+d*x0+e));
        if ok then Append(~orders,Order(CL![x0,(s-a*x0-c)/2])); end if;
    end for;
    expected := i ge 3 select 3 else 0;
    assert #roots7 eq expected and orders eq [7:j in [1..expected]];
    two := (a*x+c)^2 + 4*(x^3+b*x^2+d*x+e);
    assert IsIrreducible(two) and not IsSquare(Discriminant(two));
    printf "162.c%o: 3-neighbour c%o, psi7 roots over L %o, sign-pair orders %o, mod-2 image S3.\n",i,[2,1,4,3][i],#roots7,orders;
end for;

C := HyperellipticCurve(x^5+2*x^4+2*x^3+x^2,x^3+x+1);
J := Jacobian(C);
D := elt<J|x^2+x,-2*x-1,2>;
assert 21*D eq J!0 and 3*D ne J!0 and 7*D ne J!0;
L5 := LPolynomial(ChangeRing(C,GF(5)));
assert Evaluate(L5,1) eq 21 and IsIrreducible(P!L5);
auts := AutomorphismGroup(ChangeRing(C,L));
ni := #[h:h in auts | Order(h) eq 2];
assert ni gt 1;
printf "X_1(18): irreducible Frobenius polynomial at 5 and %o involutions over L.\n",ni;
Js := Jacobian(IntegralModel(SimplifiedModel(C)));
assert Invariants(TorsionSubgroup(Js)) eq [21];
print "X_1(18): [x^2+x,-2*x-1,2] has order 21; rational torsion is [21].";
print "ALL_CHECKS_PASSED";
quit;
