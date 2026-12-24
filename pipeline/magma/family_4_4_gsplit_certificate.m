// Standalone checks. Run with magma -b family_4_4_gsplit_certificate.m
SetColumns(0);
Q:=Rationals(); R<x>:=PolynomialRing(Q);
function Bar(a)
    return Trace(a)-a;
end function;

// Glue the conjugate elliptic curves, fixing the label 0 and
// interchanging the labels -1 and -t^2.
function SwapCurve(t)
    K:=Parent(t); U<X>:=PolynomialRing(K);
    assert Bar(t) ne t and Norm(t)^2 ne 1;
    mu:=(Norm(t)^2-t^2)/(1-Norm(t)^2);
    assert (1+mu)*Bar(t^2+mu) eq Norm(mu);
    assert (1+Bar(mu))*(t^2+mu) eq Norm(mu);
    c:=mu*(mu+1)*(mu+t^2);
    eta:=Bar(c)/mu^3;
    assert Norm(eta) eq 1;
    l:=mu*eta;
    b:=(eta eq -1) select K!1 else 1+1/eta;
    A:=(X-Bar(t))^2;
    B:=mu*A+l*(X-t)^2;
    g:=b^2*B*(B+A)*(B+t^2*A);
    f:=R![Q!v:v in Coefficients(g)];
    assert U!f eq g and Degree(f) ge 5 and IsSquarefree(f);
    // The map to E is (B/A, y/(b*(X-Bar(t))^3)).
    assert Degree(B) eq 2 and GCD(B,A) eq 1;
    C:=ReducedMinimalWeierstrassModel(HyperellipticCurve(f));
    return C;
end function;
function Check(C,T)
    F:=HyperellipticPolynomials(SimplifiedModel(C));
    assert forall{a:a in Coefficients(F)|Denominator(a) eq 1};
    assert Invariants(TorsionSubgroup(Jacobian(HyperellipticCurve(F)))) eq T;
    for p in PrimesInInterval(3,250) do
        h:=PolynomialRing(GF(p))!F;
        if Degree(h) lt 5 or not IsSquarefree(h) then continue;end if;
        L:=LPolynomial(HyperellipticCurve(h) : Al:="Naive");
        chi:=R!Reverse(Coefficients(L));
        if IsIrreducible(chi) then
            print "Torsion",T,"irreducible Frobenius at",p,chi;
            return p;
        end if;
    end for;
    error "No simplicity certificate";
end function;
K<w>:=QuadraticField(13);
t:=(-17+4*w)/3;
s:=Trace(t); assert s eq -34/3 and Norm(t) eq 9;
assert (s+10)/(s+6) eq 1/4 and (s-10)/(s+6) eq 4;
assert IsSquare(t*Norm(1+t)) and IsSquare(K!(-Norm(1-t^2)));
E:=EllipticCurve([K!0,1+t^2,0,t^2,0]);
assert Invariants(TorsionSubgroup(E)) eq [2,4];
assert not IsCoercible(Q,jInvariant(E));
for row in [[5,2,16],[11,2,112],[17,1,24]] do
    p,d,N:=Explode(row);
    k:=GF(p,d); S<z>:=PolynomialRing(k);
    roots:=Roots(3*z^2+34*z+27);
    assert #roots eq 2;
    for r in roots do
        v:=r[1];assert Degree(MinimalPolynomial(v)) eq d;
        Ep:=EllipticCurve([k!0,1+v^2,0,v^2,0]);
        assert #Ep eq N;
        if p eq 11 then
            assert TraceOfFrobenius(Ep) eq 10;
            assert IsIrreducible(x^4-10*x^2+121);
        end if;
    end for;
    print "Reduction of E",row;
end for;
C:=SwapCurve(t);
example:=HyperellipticCurve(R![3060,16680,15235,-22330,-22265,1680,3060]);
assert IsIsomorphic(C,example);
p:=Check(C,[4,4]); assert p eq 11;
print "Conic example",C;

// Congruences and Kummer identities along the conic.
L<k>:=FunctionField(Q);
m:=1/2-4*(1+k)/(4+k^2); n:=2+k*(m-1/2);
assert 4*m^2+n^2 eq 5;
ss:=4/(m^2-1)-6;
assert Evaluate(ss,-1) eq -34/3 and not IsConstant(ss);
assert (ss+10) eq m^2*(ss+6) and (ss-10) eq n^2*(ss+6);
assert (ss+10)*(ss-10) eq ((ss+6)*m*n)^2;
Lx<y>:=PolynomialRing(L);
assert (y*(ss+10)-m^2*(y+3)^2) mod (y^2-ss*y+9) eq 0;
j:=256*(1-k^2+k^4)^3/(k^4*(1-k^2)^2);
assert j ne Evaluate(j,9/k);
print "CERTIFIED: [4,4] family, conic identities, reductions and example";
quit;
