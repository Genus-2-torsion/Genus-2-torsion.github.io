SetColumns(0);
Q:=Rationals(); P<s>:=PolynomialRing(Q); R<r>:=PolynomialRing(P);
A:=s^3-3*s^2+4*s; H:=r^2-A*r+s;
b:=r*s*(r-1); c:=s*(r-1);
b2:=(1-c)^2-4*b; b4:=-(1-c)*b; b6:=b^2; b8:=-b^3;
delta:=-b2^2*b8-8*b4^3-27*b6^2+9*b2*b4*b6;
c4:=b2^2-24*b4;
F:=s^5-4*s^4-9*s^3+27*s^2-13*s-1;
D:=A^2-4*s;
assert Discriminant(F) eq 11^8;
assert D eq (s-1)^2*s*(s^3-4*s^2+8*s-4);
assert Resultant(F,D) eq 11^4;
assert Resultant(H,delta) eq -s^11*(s-1)^22*F;
r0:=(2*s^4-2*s^3-13*s^2+26*s-3)/11;
assert (Evaluate(H,r0) mod F) eq 0;
assert (Evaluate(delta,r0) mod F) eq 0;
assert Resultant(F,Evaluate(c4,r0)) eq 121;
assert Resultant(F,Evaluate(delta,A-r0)) ne 0;
print "Resultant(F, Delta at conjugate root):", Factorization(Integers()!Abs(Resultant(F,Evaluate(delta,A-r0))));
assert IsIrreducible(F) and Evaluate(F,0) eq -1 and Evaluate(F,1) eq 1;
for a,b in [0..1] do
 if IsOdd(a) or IsOdd(b) then
  assert IsOdd(a^5-4*a^4*b-9*a^3*b^2+27*a^2*b^3-13*a*b^4-b^5);
 end if;
end for;
print "Discriminant and reduction identities verified, including primitive pairs mod 2.";
L<u>:=FunctionField(Q); LR<T>:=PolynomialRing(L);
Au:=u^3-3*u^2+4*u;
M<v>:=ext<L|T^2-Au*T+u>;
c:=u*(v-1); b:=v*c;
E:=EllipticCurve([M|1-c,-b,-b,0,0]);
assert 11*(E![0,0,1]) eq E!0;
X:=1-1/u; Y:=((2*v-Au)/(u^2*(u-1))-1)/2;
assert Y^2+Y eq X^3-X^2;
X11:=EllipticCurve([Q|0,-1,1,0,0]);
assert Rank(X11) eq 0 and #TorsionSubgroup(X11) eq 5;
print "Generic 11-point, X1(11) elliptic model and rational subgroup verified.";
for p in [43,53,1409] do
 k:=GF(p); kx<t>:=PolynomialRing(k); u:=k!4/5;
 rs:=[j[1]:j in Roots(t^2-(u^3-3*u^2+4*u)*t+u)];
 assert #rs eq 2;
 Es:=[EllipticCurve([k|1-u*(v-1),-v*u*(v-1),-v*u*(v-1),0,0]):v in rs];
 inv:=[AbelianInvariants(AbelianGroup(Ep)):Ep in Es];
 print "p, r, E(Fp) invariants:",p,rs,inv;
 if p lt 1409 then
  assert Abs(#Es[1]-#Es[2]) eq 22;
 else
  assert {#[i:i in gs|IsDivisibleBy(i,11)]:gs in inv} eq {1,2};
 end if;
end for;
K<w>:=QuadraticField(11); u:=K!4/5; v:=(112+2*w)/125;
c:=u*(v-1); b:=v*c; E:=EllipticCurve([K|1-c,-b,-b,0,0]);
matches:=[];
for sign in [1,-1] do
 v:=sign*w/3;
 EJ:=EllipticCurve([K|0,231127+(245157/2)*v,0,
  35453800064+32100160128*v,-25720176771072-23270636126208*v]);
 Append(~matches,IsIsomorphic(E,EJ));
end for;
assert #[x:x in matches|x] eq 1;
print "K-isomorphism with JSON a-invariants, w=+sqrt(11)/3 and -sqrt(11)/3:", matches;
f:=DivisionPolynomial(E,2);
assert Degree(f) eq 3 and IsIrreducible(f) and not IsSquare(Discriminant(f));
print "The mod-2 image of the known pair is S3.";
print "All checks passed.";
