// Arithmetic checks for Two torsion groups and the perfect cuboid problem.
// Run with magma -b cuboid-check.m. No libraries or data files required.
SetColumns(0);
K<i> := QuadraticField(-1);
L<t> := FunctionField(K);
u:=2*t/(1+t^2); v:=(1-t^2)/(1+t^2);
assert u^2+v^2 eq 1;
E:=EllipticCurve([L|0,-(1+u^2),0,u^2,0]);
P:=E![u,i*u*(u-1)]; Q:=E![1+v,v*(1+v)];
assert 2*P eq E![0,0] and 2*Q eq E![1,0];
assert jInvariant(E) eq 16*(t^8+14*t^4+1)^3/(t^4*(t^4-1)^4);
function tangent_function(T,R)
    a:=T[1]; b:=T[2]; e:=(2*T)[1];
    slope:=(3*a^2-2*(1+u^2)*a+u^2)/(2*b);
    assert slope eq b/(a-e);
    return (R[2]-slope*(R[1]-e))^2/(R[1]-e);
end function;
assert tangent_function(P,-P) eq -4*u*(u-1)^2;
assert tangent_function(Q,P) eq (u-1)*(i*u-1-v)^2;
print "Torsion points, j-invariant and both fourth-power tests verified.";
R<x,y>:=FunctionField(K,2);
a:=x+i*y; b:=x-i*y;
X:=2*x; Y:=2*y; Z:=1-a*b; D:=1+a*b;
assert X^2+Y^2+Z^2 eq D^2;
assert (X+i*Y)/(D+Z) eq a;
assert X^2+Y^2 eq 4*a*b;
assert X^2+Z^2 eq (1+a^2)*(1+b^2);
assert Y^2+Z^2 eq (1-a^2)*(1-b^2);
assert 2*a/(1+a^2) eq (X*D+i*Y*Z)/(X^2+Z^2);
print "Cuboid identities verified.";
B:=EllipticCurve([Rationals()|0,0,0,-1,0]);
lo,hi:=RankBounds(B);
assert lo eq 0 and hi eq 0;
for p in [5,13] do assert #ChangeRing(B,GF(p)) eq 8; end for;
assert not IsSquare(i) and not IsSquare(-i);
print "Rank zero and both point counts for Y^2=X^3-X verified.";
for p in [3,7] do
    F:=GF(p^2); j:=Sqrt(F!-1);
    good:=[s:s in F|s*(s^4-1) ne 0 and
                    &and[IsSquare(d):d in [s,1+s^2,1-s^2]]];
    extra:=[];
    for s in good do
        h:=2*s/(1+s^2); k:=(1-s^2)/(1+s^2);
        if &and[d^((p^2-1) div 4) eq 1:
            d in [-4*h*(h-1)^2,(h-1)*(j*h-1-k)^2]] then
            Append(~extra,s);
        end if;
    end for;
    assert #good eq ((p eq 3) select 0 else 12);
    assert #extra eq 0;
    print "Inert prime, noncuspidal residues passing (5), also passing (7):",p,#good,#extra;
end for;
assert forall{s:s in GF(5)|s*(s^4-1) eq 0};
// The sign of the graph is essential at level four. For the graph
// (U,eps*cU), use coordinates (qX,Y-eps*X) in conjugate Tate bases.
// Test every class killed by 4, with c(X,Y)=(Y,X).
S:=Integers(4); V:=RSpace(S,2); zero:=V!0;
for r in [<2,1>,<4,-1>] do
    q:=r[1]; eps:=r[2];
    fixed:=[<x,z>:x,z in V|eps*x+q*z eq x and -eps*z eq z];
    n2:=#[a:a in fixed|2*a[1] eq zero and 2*a[2] eq zero];
    assert #fixed eq 64 and n2 eq 16;
    print "Level, c-fixed classes killed by 4 and by 2:",q,#fixed,n2;
end for;
print "ALL CHECKS PASSED";
quit;
