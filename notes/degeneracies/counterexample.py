"""One degenerate generator, original coordinates, lazy sign table (same rule as degen.eps_table)."""
import sys, itertools
sys.setrecursionlimit(10000)
from xi import Model
from phi import Phi
from check4 import phir
from degen import to_frob, orig_bd, frob_bd, eps_table

def make_eps(n,p):
    memo={(tuple(range(n+1)),)*p:1}
    def eps(x):
        if x in memo: return memo[x]
        Fx=to_frob(x,n,p); fb={}
        for s2,T in frob_bd(Fx): fb[T]=fb.get(T,0)+s2
        vals=set()
        for s,y in orig_bd(x,n):
            vals.add(s*eps(y)*fb[to_frob(y,n,p)])
        assert len(vals)==1, vals
        memo[x]=vals.pop(); return memo[x]
    return eps

def lifts(x,j):
    out=[]
    for t in x:
        pre=[v if v<=j else v+1 for v in t]; L=[tuple(sorted(pre))]
        if j in t: L.append(tuple(sorted([v if v!=j else j+1 for v in pre])))
        out.append(L)
    return itertools.product(*out)

def test(p,n,seed,x,j,phiseeds=(None,1,2,3)):
    M=Model(p,seed); eps=make_eps(n,p); full=tuple(range(p))
    tc={}; terms=[]
    for y in lifts(x,j):
        S=to_frob(y,n,p)
        if any(f==full for f in S): continue
        U=M.c(S)
        for k,c in U.items(): M.add(tc,k,eps(y)*c)
        if U: terms.append((S,eps(y),U))
    res=[]
    for ps in phiseeds:
        Ph=Phi(M,ps); res.append(bool(phir(Ph,tc)))
    return tc,terms,res

if __name__=="__main__":
    # sanity: lazy eps agrees with the table for p=3,n=3
    e=make_eps(3,3); tab,conf=eps_table(3,3)
    assert conf==0 and all(e(x)==v for x,v in tab.items()); print("lazy sign table agrees with degen.eps_table (p=3,n=3)")
    p,n=7,3
    Fro=((0,2,4),(6,),(1,3,5))
    x=tuple(tuple(v for v in range(3) if k not in Fro[v]) for k in range(p))
    print("x =",x,"frob",to_frob(x,2,p))
    for seed in [0,1,10,11]:
        tc,terms,res=test(p,n,seed,x,0)
        print("seed",seed,"signed sum of c_4 over the degenerate image:",tc,"| nonzero after phi (4 choices):",res)
        for t in terms: print("     ",t)
