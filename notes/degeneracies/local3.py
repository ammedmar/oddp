import itertools, sys
from xi import Model
from check1 import faces
from local import sg
p=int(sys.argv[1]); seed=int(sys.argv[2]); M=Model(p,seed); G=tuple(range(p))
print(sorted(set(v[1] for v in M.rep_of.values())))
for S in faces(p,proper=False):
    for y in faces(p):
        rest=[x for x in G if x not in S]; terms=[]
        for k in range(len(rest)+1):
            for T in itertools.combinations(rest,k):
                Sp=tuple(sorted(S+T)); Tc=tuple(x for x in G if x not in T)
                if len(Sp)==p or len(Tc)==p: continue
                s=(-1)**len(T)*sg(T,Tc)*sg(S,T)
                inner=M.xir(Tc, M.rho_inv({(0,y):1}))
                out=M.xir(Sp, M.rho_inv(inner))
                if out: terms.append((s,Sp,Tc,inner,out))
        if terms:
            print("S",S,"y",y)
            for t in terms: print("   ",t)
