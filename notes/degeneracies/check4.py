"""Termwise test at the level of phi^{o r} c_r."""
import itertools, sys
from xi import Model
from phi import Phi
from check1 import faces

def phir(Ph, U):
    out={}
    for (j,f),c in U.items():
        for k,c2 in Ph.phi(f).items():
            Ph.add(out,(j,)+k,c*c2)
    return out

def run(p,n,seed,phiseed=None,show=2):
    M=Model(p,seed); Ph=Phi(M,phiseed); F=faces(p); full=set(range(p))
    tot=nzc=nzp=0; ex=[]
    for tup in itertools.product(F,repeat=n+1):
        if set.intersection(*[set(t) for t in tup]): continue
        if not any(set(tup[j])|set(tup[j+1])==full for j in range(n)): continue
        tot+=1
        U=M.c(tup)
        if U:
            nzc+=1
            V=phir(Ph,U)
            if V:
                nzp+=1
                if len(ex)<show: ex.append((tup,U,V))
    print(f"p={p} n={n} seed={seed} phiseed={phiseed}: tuples {tot}, c!=0: {nzc}, phi c!=0: {nzp}")
    for e in ex: print("   ",e)

if __name__=="__main__":
    a=[int(x) for x in sys.argv[1:]]
    run(a[0],a[1],a[2],a[3] if len(a)>3 else None)
