// Tested with Magma V2.30-1: magma -b gsplit_75_checks.m.
// Uses unconditional class-group bounds and rank-one Chabauty with saturation.
Q:=Rationals();
F<d>:=RationalFunctionField(Q);
P<x>:=PolynomialRing(F);
// A uniformizer x at P=(0,0). Check the order of vanishing of the Miller
// function f(x,y)=y-x^2+xy. Its only pole is at O, of order 5.
ys:=P!0;
for j in [1..4] do
    c:=Coefficient(ys^2+(1-d)*x*ys-d*ys-x^3+d*x^2,j);
    ys+:=c/d*x^j;
end for;
assert (ys^2+(1-d)*x*ys-d*ys-x^3+d*x^2) mod x^5 eq 0;
assert (ys-x^2+x*ys) mod x^5 eq 0;
E:=EllipticCurve([1-d,-d,-d,0,0]); T:=E![0,0,1];
assert Order(T) eq 5;
f:=func<A|A[2]-A[1]^2+A[1]*A[2]>;
assert f(3*T)/f(2*T) eq -1/d;
print "Self Tate pairing: -1/d.";

// Check the rank-zero modular curve, degree-two quotient maps and cusps.
W:=EllipticCurve([Q|1,1,1,0,0]); Wc:=Curve(W);
MW,mu:=TorsionSubgroup(W);
lo,hi:=RankBounds(W); assert [lo,hi] eq [0,0] and #MW eq 4;
assert &and[ Order(mu(a)) in [1,2,4]: a in MW ];
FW<x,y>:=FunctionField(Wc);
dW:=x^3*(1-x^2+(x+2)*y)/((x+1)^2*(x^2+x+1));
ts:=[y/(x+y+1),x+1,y/x,-(x+y+1)/x];
assert [Degree(t):t in ts] eq [2,2,2,2];
cuspidal:=func<p|Valuation(dW,p) ne 0 or
    (Valuation(dW^2-11*dW-1,p) gt 0)>;
assert &and[cuspidal(Place(Wc!(W!mu(a)))):a in MW];
exceptional:=[Q!(-1),-1,1,1]; values:=[-1/8,8,1/2,-2];
for j in [1..4] do
    for t0 in [Q|-1,0,1] do
        fibre:=Zeros(ts[j]-t0);
        if t0 eq exceptional[j] then
            assert #fibre eq 1 and Degree(fibre[1]) eq 2;
            assert Evaluate(dW,fibre[1]) eq values[j];
        else
            assert &and[cuspidal(p):p in fibre];
        end if;
    end for;
    assert &and[cuspidal(p):p in Poles(ts[j])];
end for;
print "Exceptional noncuspidal fibres: d =",values;

// Four quadratic parameter families from Section 7 of the order-45 proof.
Ft<t>:=RationalFunctionField(Q); P<z>:=PolynomialRing(Ft);
qrel:=[z^2-t/(1-t)^2*z-t/(1-t)^2, z^2+t*z-t*(t-1)^2,
       z^2+(1-t-t^2)*z-t, z^2+(1-t-t^2)*z-t];
D3:=func<r|r^3-3*r>; D5:=func<r|r^5-5*r^3+5*r>;
for j in [1..4] do
    assert IsIrreducible(qrel[j]); K<w>:=ext<Ft|qrel[j]>;
    case j:
      when 1: x:=w; y:=t*(w+1)/(1-t);
      when 2: x:=K!(t-1); y:=w;
      when 3: x:=w; y:=t*w;
      when 4: x:=w; y:=-(t+1)*w-1;
    end case;
    assert y^2+x*y+y eq x^3+x^2;
    d0:=x^3*(1-x^2+(x+2)*y)/((x+1)^2*(x^2+x+1));
    s:=Trace(d0)^2/Norm(d0)-2;
    u:=t+1/t;
    if j le 2 then
        assert (s+2)*(u-1)^2 eq -9*(u-2);
        assert (2*(s+2)*(u-1)+9)^2 eq 9*(4*s+17);
    else
        b:=u^2+u-4;
        assert s eq D3(b);
        assert (2*u+1)^2 eq 4*b+17;
    end if;
    rhs:= &join[{v[1]:v in Roots(Numerator(s-sign))}:sign in [-2,2]];
    assert rhs eq (j le 2 select {Q|-1,0,1} else {Q|-1,1});
end for;
assert D5(D3(t)) eq D3(D5(t));
print "All four Dickson identities and rational exceptional parameters verified.";

// Chabauty without fixing the prime computes every rational point in rank 1.
P<r>:=PolynomialRing(Q);
C:=HyperellipticCurve(4*D5(r)+17);
assert Genus(C) eq 2;
J:=Jacobian(C); lo,hi:=RankBounds(J); assert [lo,hi] eq [1,1];
assert TorsionBound(J,20) eq 1;
T:=J![r+2,3]; assert T ne J!0;
pts:=Chabauty(T);
assert {<P[1],P[2]>:P in pts|P[3] eq 1} eq
       {<-2,-3>,<-2,3>,<2,-5>,<2,5>};
assert #pts eq 5 and #{P:P in pts|P[3] eq 0} eq 1;
printf "Rank = %o, torsion trivial. Rational points: %o\n",hi,pts;
print "ALL_CHECKS_PASSED";
quit;
