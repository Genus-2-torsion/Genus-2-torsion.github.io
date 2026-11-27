// Uniqueness of X1(13) for geometrically split rational 19-torsion.
// Run with magma -b qsimple_19_unique_checks.m.
SetColumns(0);
SetMemoryLimit(8*10^9);
// Arithmetic for the order 19 restriction.
Q:=Rationals(); QX<x>:=PolynomialRing(Q);
function Candidates(q)
  out:=[];
  for a in [-4*q..4*q] do
    if a^2 gt 16*q then continue; end if;
    for b in [-2*q..6*q] do
      d:=a^2-4*(b-2*q);
      // |a|+sqrt(d)<=4sqrt(q), equivalent to the following inequalities.
      t:=16*q-a^2-d;
      if d lt 0 or t lt 0 or t^2 lt 4*a^2*d then continue; end if;
      if (1+q^2+(q+1)*a+b) mod 19 eq 0 then Append(~out,<a,b>); end if;
    end for;
  end for;
  return out;
end function;
assert Candidates(2) eq [<3,5>];
assert Candidates(3) eq [<1,5>,<2,1>];
print "At residues 2 and 3 the Weil coefficient pairs are",Candidates(2),Candidates(3);
QT<t>:=PolynomialRing(Q); QTY<y>:=PolynomialRing(QT);
assert Resultant(y^4+3*y^3+5*y^2+6*y+4,t-y^6) eq (t^2+11*t+64)^2;
assert Discriminant(t^2+11*t+64) eq -135;
print "At 2 the sixth power has polynomial (T^2+11T+64)^2 and CM field Q(sqrt(-15)).";
Jcurve:=HyperellipticCurve(x^2+x,x^3+x^2+1);
J:=Jacobian(HyperellipticCurve((x^3+x^2+1)^2+4*(x^2+x))); D:=elt<J|x^2+x,1,2>;
assert D ne J!0 and 19*D eq J!0;
assert Evaluate(LPolynomial(ChangeRing(Jcurve,GF(3))),1) eq 19;
assert IsIrreducible(QX!LPolynomial(ChangeRing(Jcurve,GF(3))));
print "The displayed X1(13) model carries a rational divisor of order 19 and is Q-simple.";
// The substitution (x,y) -> (1/x,y/x^3) gives the LMFDB model of 169.a.169.1.
Clmfdb:=HyperellipticCurve(x^5+x^4,x^3+x+1);
assert IsIsomorphic(Jcurve,Clmfdb);
print "The census model is Q-isomorphic to the LMFDB model y^2+(x^3+x+1)y=x^5+x^4.";
for p in [7,11] do
    assert LPolynomial(ChangeRing(Jcurve,GF(p))) eq p^2*x^4+p*x^2+1;
end for;
print "Trace-zero primes 7 and 11 both give 1+p*T^2+p^2*T^4.";



Q:=Rationals(); P<x>:=PolynomialRing(Q);  C:=HyperellipticCurve(x^2+x,x^3+x^2+1);
L<t>:=NumberField(x^6+x^5-5*x^4-4*x^3+6*x^2+3*x-1);
Z<z>:=CyclotomicField(13);
assert Evaluate(DefiningPolynomial(L),z+1/z) eq 0;
G:=AutomorphismGroup(ChangeRing(C,L));
print "Automorphism group over Q(zeta13)^+ has order",#G;
assert #G eq 12 and not IsAbelian(G);
// G is dihedral of order 12, so it contains nonhyperelliptic involutions.
assert IdentifyGroup(G) eq <12,4>;
assert #[g : g in G | Order(g) eq 2] eq 7;
print "The automorphism group over Q(zeta13)^+ is SmallGroup(12,4), dihedral of order 12.";
for p in [7,11] do
  assert IsIrreducible(ChangeRing(DefiningPolynomial(L),GF(p)));
  assert LPolynomial(ChangeRing(C,GF(p))) eq p^2*x^4+p*x^2+1;
end for;



SetColumns(0);
Q:=Rationals(); P<x>:=PolynomialRing(Q); 
k<v>:=QuadraticField(13); KX:=PolynomialRing(k);
L<t>:=NumberField(x^6+x^5-5*x^4-4*x^3+6*x^2+3*x-1);
LX:=PolynomialRing(L);
sqrt13:=Roots(LX!(x^2-13))[1][1]; phi:=hom<k->L|sqrt13>;
js:=[(3387888351672962316333*v - 12215205167504087643323)/2,
     (-17787*v-61763)/2];
for i in [1..#js] do
  j:=js[i];
  E:=EllipticCurveFromjInvariant(j);
  print "starting j",j;
  FF:=Factorization(DivisionPolynomial(E,19));
  assert Sort([Degree(t[1]):t in FF]) eq [[9,57,57,57],[3,3,3,171]][i];
  print "factorDegrees over K", [Degree(t[1]):t in FF];
  overL:=[];
  for tup in FF do
     if Degree(tup[1]) notin [1,3] then continue; end if;
     g:=LX![phi(c):c in Coefficients(tup[1])];
     xs:=Roots(g);
     overL cat:= [z[1]:z in xs];
  end for;
  print "number of 19-division roots over L",#overL;
  assert #overL eq [0,9][i];
end for;



print "ALL_CHECKS_PASSED";
quit;
