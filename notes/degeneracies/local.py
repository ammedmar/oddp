import itertools, sys
from xi import Model, sort_sign
from check1 import faces
def sg(a,b): return sort_sign(list(a)+list(b))[0]
def Lam(M,S,U,twist=True):
    p=M.p; G=tuple(range(p)); rest=[x for x in G if x not in S]; tot={}
    for k in range(len(rest)+1):
        for T in itertools.combinations(rest,k):
            Sp=tuple(sorted(S+T)); Tc=tuple(x for x in G if x not in T)
            if len(Sp)==p or len(Tc)==p: continue
            s=(-1)**len(T)*sg(T,Tc)*sg(S,T)
            inner=M.xir(Tc, M.rho_inv(U) if twist else U)
            out=M.xir(Sp, M.rho_inv(inner) if twist else inner)
            for kk,c in out.items(): M.add(tot,kk,s*c)
    return tot
if __name__ == "__main__":
    p=int(sys.argv[1]); seed=int(sys.argv[2])
    M=Model(p,seed); allS=faces(p,proper=False)
    bad=0; n=0
    for S in allS:
        for v in faces(p):
            for cp in [0,1]:
                if cp==1 and len(v)==0: continue
                n+=1
                if Lam(M,S,{(cp,v):1}): bad+=1
    print(p,seed,"cases",n,"nonzero",bad)
