import itertools
from xi import sort_sign
from degen import nonempty_faces, to_frob, eps_table
def sg(a,b): return sort_sign(list(a)+list(b))[0]
def cands(S,Sp,Spp,p):
    G=tuple(range(p)); T=tuple(x for x in Sp if x not in S); Tc=tuple(x for x in G if x not in T)
    return {
     "A": sg(T,Tc)*sg(S,T),
     "B": sg(T,Tc)*sg(T,S),
     "C": sg(Tc,T)*sg(S,T),
     "D": sg(T,Tc)*sg(S,T)*(-1)**len(T),
     "E": sg(T,Tc)*sg(T,S)*(-1)**len(T),
     "F": sg(Tc,T)*sg(T,S),
    }
for p,n in [(3,2),(5,2),(3,3)]:
    eps,_=eps_table(n,p); G=tuple(range(p))
    ok={k:True for k in "ABCDEF"}
    for x in itertools.product(nonempty_faces(n-1),repeat=p):
        X=to_frob(x,n-1,p)
        for j in range(n):
            lifts_k=[]
            for t in x:
                pre=[v if v<=j else v+1 for v in t]; L=[tuple(sorted(pre))]
                if j in t: L.append(tuple(sorted([v if v!=j else j+1 for v in pre])))
                lifts_k.append(L)
            ratios={k:set() for k in ok}
            for y in itertools.product(*lifts_k):
                S=to_frob(y,n,p)
                for k,v in cands(X[j],S[j],S[j+1],p).items():
                    ratios[k].add(eps[y]*v)
            for k in ok:
                if len(ratios[k])>1: ok[k]=False
    print(p,n,ok)
