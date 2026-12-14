// g++ -O3 -std=c++17 check54.cpp -o check54 && ./check54
// Tests every pair of reduced parameters t=a/b, A=k/l of height <= H
// that satisfies the necessary Kummer condition A = (+/-) M^{+/-1} * cube.
// All counts are exact. No point-count test is imposed at a bad model.
#ifdef NDEBUG
#error "Run with assertions enabled."
#endif
#include <algorithm>
#include <cassert>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <numeric>
#include <vector>
using namespace std;
using Z = int64_t;
constexpr int H=25000;
constexpr int maxval=max(2*H,251);
int smallest[maxval+1];

// A residue at p is admissible on a smooth pair if the determinant
// congruence with the same sign as at all preceding primes holds.
struct Test {
    int p;
    vector<int> inv, ec, fc;
    explicit Test(int prime):p(prime),inv(p),ec(p,-1),fc(p,-1) {
        vector<int> roots(p);
        for(int x=0;x<p;x++) roots[x*x%p]++;
        for(int a=1;a<p;a++) for(int b=1;b<p;b++) if(a*b%p==1) inv[a]=b;
        auto count=[&](int a1,int a2,int a3){
            int n=1;
            for(Z x=0;x<p;x++){
                Z r=a1*x+a3;
                n+=roots[mod(r*r+4*x*x*(x+a2))];
            }
            return n;
        };
        for(Z t=0;t<p;t++){
            if(mod(t*(t-1)*(t*t-t+1)*(t*t*t-6*t*t+3*t+1))){
                int c=mod(t*t*(t-1)), b=mod(c*(t*t-t+1));
                ec[t]=count(1-c,-b,-b);
                assert(ec[t]%9==0);
            }
            if(mod(t*(t-8)*(t+1))){
                fc[t]=count(t-2,0,t);
                assert(fc[t]%6==0);
            }
        }
    }
    int mod(Z a) const {return (a%p+p)%p;}
    int filter(int a,int b,int k,int l,int mask) const {
        if(b%p==0 || l%p==0) return mask;
        int e=ec[mod(a*inv[b%p])], f=fc[mod(k*inv[l%p])];
        if(e<0 || f<0) return mask;
        if((e-3*f)%27) mask &= ~1;
        if((e+3*f)%27) mask &= ~2;
        return mask;
    }
};
vector<Test> tests;
Z pairs=0, survivors=0, params=0;
int last=0;
void check(int a,int b,int k,int l){
    if(k==8*l || k==-l || gcd(k,l)!=1) return;
    pairs++;
    int mask=3;
    for(const Test& test:tests){
        mask=test.filter(a,b,k,l,mask);
        if(!mask){last=max(last,test.p);return;}
    }
    survivors++;
    if(survivors<=30) cout<<"left "<<a<<" "<<b<<" "<<k<<" "<<l<<" "<<mask<<"\n";
}
void enumerate_A(int a,int b,Z r,Z s){
    if(r>H || s>H) return;
    for(Z x=1;r*x*x*x<=H;x++) for(Z y=1;s*y*y*y<=H;y++){
        int k=r*x*x*x, l=s*y*y*y;
        for(int sign:{1,-1}){
            check(a,b,sign*k,l);
            check(a,b,sign*l,k);
        }
    }
}
// a, b and a-b are pairwise coprime. A prime of valuation 1 mod 3
// in M contributes p to |k| or p^2 to l, and vice versa for 2 mod 3.
void options(int a,int b,int n,int stage,Z r,Z s){
    if(r>H || s>H) return;
    if(n==1){
        if(stage==0) options(a,b,b,1,r,s);
        if(stage==1) options(a,b,abs(a-b),2,r,s);
        if(stage==2) enumerate_A(a,b,r,s);
        return;
    }
    Z p=smallest[n];
    int v=0;
    do {n/=p;v++;} while(n%p==0);
    if(v%3==0) options(a,b,n,stage,r,s);
    else {
        options(a,b,n,stage,r*(v%3==1?p:p*p),s);
        options(a,b,n,stage,r,s*(v%3==1?p*p:p));
    }
}
int main(){
    for(int p=2;p<=maxval;p++) if(!smallest[p])
        for(int j=p;j<=maxval;j+=p) if(!smallest[j]) smallest[j]=p;
    for(int p=5;p<=251;p++) if(smallest[p]==p) tests.emplace_back(p);
    for(int b=1;b<=H;b++) for(int a=-H;a<=H;a++){
        if(a==0 || a==b || gcd(a,b)!=1) continue;
        params++;
        options(a,b,abs(a),0,1,1);
    }
    cout<<"H = "<<H<<"\nE parameters = "<<params<<"\nKummer tests (with multiplicity) = "<<pairs
        <<"\nLargest rejecting prime = "<<last<<"\nSurvivors = "<<survivors<<"\n";
    assert(survivors==0);
}
