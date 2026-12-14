// magma -b check432.m
// Algebraic checks only. All parameter identities are in function fields.
SetColumns(0);
Q := Rationals();
R<x> := PolynomialRing(Q);
L := EllipticCurve([Q|0,0,0,-1,0]);
function Verify(E)
    a,b := RankBounds(E);
    T := TorsionSubgroup(E);
    assert a eq 0 and b eq 0 and Invariants(T) eq [2,2];
    print "Rank bounds and rational torsion",a,b,Invariants(T);
    return true;
end function;
assert Verify(L);
for e in [-1,1] do
    C := HyperellipticCurve(e*(x^4-6*x^2+1));
    assert Genus(C) eq 1;
    P := e eq 1 select C![0,1,1] else C![1,2,1];
    D,phi := EllipticCurve(C,P);
    assert Verify(D);
    assert IsIsomorphic(D,L);
end for;
K<t> := FunctionField(Q);
function ratio(z)
    return 2*z/(z^2-1);
end function;
u := ratio(t);
for z in [t,-1/t,(1+t)/(t-1),(1-t)/(t+1),-t,1/t] do
    assert ratio(z) in {u,-u,1/u,-1/u};
end for;
f := func<z|z^4-6*z^2+1>;
assert f(-t) eq f(t) and t^4*f(1/t) eq f(t) and t^4*f(-1/t) eq f(t);
r := 2*t; s := t^2-1; w := t^2+1;
assert r^2+s^2 eq w^2;
E := EllipticCurve([K|0,r^4+s^4,0,r^4*s^4,0]);
X := r*s*(r+w)*(s+w);
P := E![X, Sqrt(X*(X+r^4)*(X+s^4)),1];
assert 4*P eq E![0,0,1];
assert X eq t*(t^2-1)*(2*t*(t+1))^2;
assert (X+r^4) eq 4*t^3*(t^2+1)*(t^2+2*t-1);
assert (-r^4)*(s^4-r^4) eq -f(t)*(w*r^2)^2;
print "Kummer formulas and conjugate parameters verified";
F := GF(2);
for M in MatrixAlgebra(F,2), C in MatrixAlgebra(F,2) do
    if C[1,1] eq 1 then
        u := C[2,1]; v := C[1,2];
        w := Vector([F|1,v]);
        z := Vector([F|1,u]);
        assert Trace(M*C) eq (w*M,z)+(C[2,2]+u*v)*M[2,2];
    end if;
end for;
print "Trace formulas verified";
print "ALL CHECKS PASSED";
quit;
