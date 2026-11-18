"""Check  d Theta(S(x)y) = Theta(dS (x) y) + (-1)^{|S|+1} Theta(S (x) dy)  for all proper S, y (y in copy 0)."""
import sys, itertools
from xi import Model
from check1 import faces
from local import sg
def theta(M,S,y):
    p=M.p; G=tuple(range(p)); Sc=[x for x in G if x not in S]; tot={}
    for kk in range(0,len(Sc)+1):
        for T in itertools.combinations(Sc,kk):
            Sp=tuple(sorted(S+T)); Tc=tuple(x for x in G if x not in T)
            if len(Sp)==p or len(Tc)==p: continue
            s=(-1)**len(T)*sg(T,Tc)*sg(S,T)
            out=M.xir(Sp, M.rho_inv(M.xir(Tc, M.rho_inv({(0,y):1}))))
            for a,c in out.items(): M.add(tot,a,s*c)
    return tot
def bdD(M,X):
    Y={}
    for (j,f),c in X.items():
        for s,g in M.bd(f): M.norm_add(Y,j,g,s*c)
    return Y
for p,seeds in [(3,[0]),(5,[0,1,2,3]),(7,[0,1,10,11])]:
    for seed in seeds:
        M=Model(p,seed); bad=n=nz=0
        for S in faces(p):
            for y in faces(p):
                n+=1
                th=theta(M,S,y); nz+=bool(th)
                lhs=bdD(M,th); rhs={}
                for s,g in M.bd(S):
                    for a,c in theta(M,g,y).items(): M.add(rhs,a,s*c)
                for s,g in M.bd(y):
                    for a,c in theta(M,S,g).items(): M.add(rhs,a,(-1)**(len(S)+1)*s*c)
                bad+= lhs!=rhs
        print(f"p={p} seed={seed}: pairs {n}, chain identity failures {bad}, Theta nonzero on {nz}")
