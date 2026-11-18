import itertools, sys
from xi import Model, sort_sign
from check1 import faces
from local import sg
def parts(M,S,y):
    p=M.p; G=tuple(range(p)); rest=[x for x in G if x not in S]; P={}
    for k in range(len(rest)+1):
        for T in itertools.combinations(rest,k):
            Sp=tuple(sorted(S+T)); Tc=tuple(x for x in G if x not in T)
            if len(Sp)==p or len(Tc)==p: continue
            s=(-1)**len(T)*sg(T,Tc)*sg(S,T)
            inner=M.xir(Tc, M.rho_inv({(0,y):1}))
            for (jj,Q),c in inner.items():
                out=M.xir(Sp, M.rho_inv({(jj,Q):c}))
                for kk,c2 in out.items():
                    key=("inner",jj,"out",kk[0])
                    P.setdefault(key,{}); M.add(P[key],kk,s*c2)
    return P
p=int(sys.argv[1]); seed=int(sys.argv[2]); M=Model(p,seed)
from collections import Counter
cnt=Counter(); tot=Counter()
for S in faces(p,proper=False):
    for y in faces(p):
        for key,D in parts(M,S,y).items():
            tot[key]+=1
            if D: cnt[key]+=1
print(tot); print(cnt)
