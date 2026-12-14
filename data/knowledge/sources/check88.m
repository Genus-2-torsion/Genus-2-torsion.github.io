// Independent checks for Two rational points of order eight.
// Run with magma -b check88.m. No libraries or external files needed.
SetColumns(0);
Q := Rationals();
R<x> := PolynomialRing(Q);
f := x^5-x;
D := EllipticCurve([Q|0,0,0,1,0]);
C := HyperellipticCurve(f);
J := Jacobian(C);
for A in [* D, J *] do
    lo,hi := RankBounds(A);
    assert lo eq 0 and hi eq 0;
    print "Rank bounds over Q:",lo,hi;
end for;
for p in [5,13,17] do
    F := GF(p);
    Dp := ChangeRing(D,F);
    Cp := HyperellipticCurve(PolynomialRing(F)!f);
    Jp := Jacobian(Cp);
    print "p, #D, #C, #J:",p,#Dp,#Cp,#Jp;
    if p eq 5 then assert #Dp eq 4 and #Jp eq 16; end if;
    if p eq 13 then assert #Jp mod 5 ne 0; end if;
    if p eq 17 then assert #Dp mod 5 ne 0; end if;
end for;
// In Q_2^*/Q_2^*2 use coordinates -1, 2, 5.
k := GF(2);
function Class2(a)
    w := Valuation(a,2);
    u := Integers()!(Integers(8)!(a/2^w));
    return [k|(u in {3,7}) select 1 else 0,w,(u in {3,5}) select 1 else 0];
end function;
abscissas := [Q|0,1,-1,1/4,11];
for t in abscissas[4..5] do assert IsSquare(pAdicField(2,30)!Evaluate(f,t)); end for;
rows := [[(t eq r) select Evaluate(Derivative(f),r) else t-r : r in [Q|0,1,-1]] : t in abscissas];
L := Matrix(k,[&cat[Class2(b):b in row] : row in rows]);
assert Rank(L) eq 5;
assert Rank(Submatrix(L,1,1,3,9)) eq 3;
assert Rank(Matrix(k,[[L[r,j]:j in [3,6,9]]:r in [4,5]])) eq 2;
print "Local descent rows in Q2 square classes (-1,2,5) for x,x-1,x+1:";
print L;
// Matrices B are the action on the halves of an E[4] basis.
// Check the three conjugacy classes in GL2(F2) and the pairing formulas.
GL := GL(2,k);
reps := [GL![1,0,0,1], GL![1,1,0,1], GL![0,1,1,1]];
assert {a^-1*b*a : a in GL, b in reps} eq Set(GL);
for B in MatrixAlgebra(k,2) do
    assert [Trace(B*Matrix(T)):T in reps] eq [Trace(B),Trace(B)+B[2,1],B[1,2]+B[2,1]+B[2,2]];
end for;
K<t> := FunctionField(Q);
u := 2*t/(1+t^2); v := (1-t^2)/(1+t^2);
assert u^2+v^2 eq 1;
assert u*v*(1+v) eq t*(1-t^4)*(2/(1+t^2)^2)^2;
assert (u-1)*(1+v) eq -2*((t-1)/(1+t^2))^2;
// Determinant-one involutions fixing a primitive vector modulo 4.
S := Integers(4);
I := IdentityMatrix(S,2);
count := 0;
for M in MatrixAlgebra(S,2) do
    if Determinant(M) eq 1 and M^2 eq I and
        exists{v : v in RSpace(S,2) | 2*v ne 0 and v*M eq v} then
        count +:= 1;
        assert forall{w : w in RSpace(S,2) | (w*(I+M) eq 0) eq (2*w eq 0)};
    end if;
end for;
print "Involutions including identity with a primitive fixed vector:",count;
print "ALL CHECKS PASSED";
quit;
