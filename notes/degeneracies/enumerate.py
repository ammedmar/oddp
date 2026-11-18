"""Enumerate all admissible choices of representatives for p=7 and test (L) on the candidate pairs."""
import sys, itertools, pickle
from xi import Model
from check1 import faces
from local import sg
p=int(sys.argv[1]); d=p-1; G=tuple(range(p))
def orbits():
    seen=set(); out=[]
    for k in range(1,p):
        for F in itertools.combinations(range(p),k):
            orb=[tuple(sorted((x+t)%p for x in F)) for t in range(p)]
            key=min(orb)
            if key in seen: continue
            seen.add(key)
            out.append((key,[o for o in orb if 0 in o and p-1 not in o]))
    return out
def model(choice):
    M=Model.__new__(Model); M.p=p; M.d=d; M.P=p; M.full=G; M.rep_of={}; M.xi_cache={}
    for Fr in choice:
        for t in range(p):
            M.rep_of[frozenset((x+t)%p for x in Fr)]=(t,Fr)
    return M
def theta(M,S,y):
    Sc=[x for x in G if x not in S]; tot={}
    for kk in range(1,len(Sc)):
        for T in itertools.combinations(Sc,kk):
            Sp=tuple(sorted(S+T)); Tc=tuple(x for x in G if x not in T)
            s=(-1)**len(T)*sg(T,Tc)*sg(S,T)
            out=M.xir(Sp, M.rho_inv(M.xir(Tc, M.rho_inv({(0,y):1}))))
            for a,c in out.items(): M.add(tot,a,s*c)
    return tot
cands=[]
for S in faces(p):
    Sc=[x for x in G if x not in S]
    if 0 not in S: continue   # equivariance: rotate so that 0 in S (S nonempty here)
    for y in faces(p):
        if not set((x+1)%p for x in Sc)<=set(y): continue
        if len(set(S)&set(y))>len(S)+len(y)-d+1: cands.append((S,y))
if __name__=="__main__":
    O=orbits(); print("orbits",len(O),"choices",eval("*".join(str(len(c)) for _,c in O)),"candidate pairs",len(cands))
    res=[]
    for choice in itertools.product(*[c for _,c in O]):
        M=model(choice)
        bad=[(S,y) for S,y in cands if theta(M,S,y)]
        res.append((choice,bad))
    pickle.dump(res,open(f"res{p}.pkl","wb"))
    good=[c for c,b in res if not b]
    print("choices with (L):",len(good),"of",len(res))
