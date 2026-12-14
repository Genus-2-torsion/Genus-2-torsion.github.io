// magma -b identities54.m
// Exact arithmetic for the split-over-Q supplement.  Theorem 1 is independent of this file.
SetColumns(0);
K<t>:=FunctionField(Rationals());
d:=t^2-t+1; c:=t^2*(t-1); b:=c*d;
D:=t^3-6*t^2+3*t+1;
E:=EllipticCurve([1-c,-b,-b,0,0]); P:=E![0,0];
assert 9*P eq E!0 and 3*P eq E![c,b-c];
assert Discriminant(E) eq t^9*(t-1)^9*d^3*D;
m:=t^2-1;
assert m*(2*(b-c)+(1-c)*c-b) eq 3*c^2-2*b*c-(1-c)*(b-c);
assert -(b-c)+m*c eq (t*(t-1))^2;
a1:=1-c+2*m; a3:=2*(b-c)+(1-c)*c-b;
assert a3 eq -t^3*(t-1)^3;
assert a1^3-27*a3 eq -d^3*D;
R<x>:=PolynomialRing(K);
T:=EllipticCurve([a1,0,a3,0,0]);
assert DivisionPolynomial(T,3) eq x*(3*x^3+a1^2*x^2+3*a1*a3*x+3*a3^2);
B<z>:=PolynomialRing(K);
v:=-(z^2+a1*z+a1^2)/9;
assert (3*v^3+a1^2*v^2+3*a1*a3*v+3*a3^2) mod (z^3-(a1^3-27*a3)) eq 0;
F:=EllipticCurve([t-2,0,t,0,0]);
assert Discriminant(F) eq t^3*(t-8)*(t+1)^2;
assert 3*F![0,0] eq F!0 and 2*F![-1,-1] eq F!0;

L<u,w>:=FunctionField(Rationals(),2);
E0:=EllipticCurve([1-w,-u*w,-u*w,0,0]);
P0:=E0![0,0];
assert 3*P0 eq E0![w,u*w-w];
assert (6*P0)[1]-(3*P0)[1] eq w*((u-1)^3+(u-1)*w-w^2)/(u-1-w)^2;
print "Tate forms, division polynomial and discriminants verified.";

Plane<X,Y,Z>:=ProjectiveSpace(Rationals(),2);
C:=Curve(Plane,X^3-6*X^2*Y+3*X*Y^2+Y^3-Z^3);
assert IsNonsingular(C);
E1,f:=EllipticCurve(C,C![1,0,1]);
r0,r1:=RankBounds(E1);
G:=TorsionSubgroup(E1);
print E1;
print "Rank bounds:", r0, r1, "Torsion order:", #G;
assert r0 eq 0 and r1 eq 0 and #G eq 3;
S:={C![1,0,1],C![0,1,1],C![1,1,-1]};
assert #S eq 3;
print "All auxiliary cubic points:", S;
print "ALL CHECKS PASSED";
quit;
