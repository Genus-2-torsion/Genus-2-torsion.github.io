"""Run with python3 check432.py. All groups, matrices and residues are finite."""
from itertools import product
from collections import Counter


def mul(n,x):
    return (n*x[0] % 8,n*x[1] % 2)


def add(x,y):
    return ((x[0]+y[0]) % 8,(x[1]+y[1]) % 2)


T = set(product(range(8),range(2)))
O, P, U = (0,0), (1,0), (0,1)
T2 = {x for x in T if mul(2,x)==O}
T4 = {x for x in T if mul(4,x)==O}
twoT = {mul(2,x) for x in T}
assert len(T4)==8 and len(twoT)==4


def span(a,b):
    return {add(mul(i,a),mul(j,b)) for i in range(8) for j in range(8)}


# Enumerate the projections [32,4] -> T on the two generators.
# For each image S use the standardized generators P,U or 2P,U.
# If |H|=8 try every identification of its kernel with an index-two
# subgroup of T. Thus no choice of basis of that kernel is assumed.
G = list(product(range(32),range(4)))
def Gmul(n,x):
    return ((n*x[0]) % 32,(n*x[1]) % 4)


counts = Counter()
for r,s in product(T,T4):
    S = span(r,s)
    if len(S)<8:
        continue
    proj = {v:add(mul(v[0],r),mul(v[1],s)) for v in G}
    ker = [v for v in G if proj[v]==O]
    assert len(ker)*len(S)==128
    if any(Gmul(8,v)!=O for v in ker):
        continue
    if len(S)==8:
        if S!=T4:
            assert mul(4,r)!=O
            # 8R=2P inside T would put 4R-P in G[2] <= ker.
            assert all(v in ker for v in G if Gmul(2,v)==O)
            assert Gmul(4,(1,0)) not in ker
            counts['cyclic image']+=1
        else:
            assert all(Gmul(16,v)!=O for v in G if proj[v]==mul(2,P))
            counts['image T[4]']+=1
        continue
    assert S==T
    # Find generators of the kernel and their multiples.
    def coords(x,y):
        return {((i*x[0]+j*y[0])%32,(i*x[1]+j*y[1])%4):(i,j)
                for i in range(8) for j in range(8)}
    x,y = next((x,y) for x,y in product(ker,repeat=2) if len(coords(x,y))==8)
    ij = coords(x,y)
    a = next(Gmul(8,v) for v in G if proj[v]==P)
    b = next(Gmul(2,v) for v in G if proj[v]==U)
    assert all(v[0]%2==v[1]%2==0 for v in ker)
    found = False
    for X,Y in product(T,T):
        if len(span(X,Y))!=8:
            continue
        phi = {v:add(mul(i,X),mul(j,Y)) for v,(i,j) in ij.items()}
        if len(set(phi.values()))!=8:
            continue
        if any(phi[((v[0]+w[0])%32,(v[1]+w[1])%4)]!=add(phi[v],phi[w])
               for v in ker for w in (x,y)):
            continue
        found = True
        H = set(phi.values())
        assert twoT <= H
        A,B = phi[a],phi[b]
        assert span(A,B)==H
        if A[0]%2:
            counts['first entry odd']+=1
        elif A[1] or B[0]%2:
            assert A[1]+B[0]%2==1
            counts['one off-diagonal entry odd']+=1
        else:
            assert B[1] and H==T4 and A in twoT
            counts['last case']+=1
    assert found
print('Projection and kernel checks',dict(counts))
assert counts['last case']>0

# If sigma P=P+W, then (1+sigma)P is 2P+W.
for W in T2-{O}:
    if add(mul(2,P),W) in twoT:
        assert W==mul(4,P) and add(P,W)==mul(5,P)

# All possible g mod 16 for complex conjugation, h=g^-1.
number = 0
for a,b,c,d in product(range(3,16,8),range(0,16,2),range(0,16,8),range(3,16,8)):
    if (a*d-b*c)%16!=1:
        continue
    number += 1
    assert (a-d)%16==8
    for k,j in product(range(8),range(4)):
        assert (2*k*c+4*j*(1+d))%16==0
print('Remaining matrices before the second lift',number)
assert number>0
print('ALL CHECKS PASSED')
