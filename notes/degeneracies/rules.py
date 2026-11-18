"""(L), with termwise count, on all pairs (S,y) with 0 in S where a nonzero term is possible; rule = lexmin | lexmax | lr<seed> (a random representative in which the vertex 0 starts a longest run) | any other string (random seed). Usage: rules.py p rule [timeout seconds]."""
import sys, itertools, random, signal, time
sys.setrecursionlimit(100000)
from xi import Model
from local import sg
p=int(sys.argv[1]); rule=sys.argv[2]; d=p-1; G=tuple(range(p))
signal.alarm(int(sys.argv[3]) if len(sys.argv)>3 else 500)
def orbits():
    seen=set(); out=[]
    for k in range(1,p):
        for F in itertools.combinations(range(p),k):
            orb=[tuple(sorted((x+t)%p for x in F)) for t in range(p)]
            key=min(orb)
            if key in seen: continue
            seen.add(key); out.append(sorted(o for o in orb if 0 in o and p-1 not in o))
    return out
rng=random.Random(rule)
def runlen(F,v):
    r=0
    while (v+r)%p in F: r+=1
    return r
def longrun(c):
    return rng.choice([F for F in c if runlen(F,0)==max(runlen(F,v) for v in F)])
pick={"lexmin":lambda c:c[0],"lexmax":lambda c:c[-1]}.get(rule,longrun if rule.startswith("lr") else (lambda c:rng.choice(c)))
M=Model.__new__(Model); M.p=p; M.d=d; M.P=p; M.full=G; M.rep_of={}; M.xi_cache={}
for c in orbits():
    Fr=pick(c)
    for t in range(p): M.rep_of[frozenset((x+t)%p for x in Fr)]=(t,Fr)
t0=time.time(); n=bad=nzterm=0; ex=[]
for ks in range(1,p):
  for rest in itertools.combinations(range(1,p),ks-1):
    S=(0,)+rest; Sc=[x for x in G if x not in S]; need=set((x+1)%p for x in Sc)
    others=[x for x in G if x not in need]
    for ky in range(0,len(others)+1):
        k=len(S)+len(need)+ky-d+1
        for extra in itertools.combinations(others,ky):
            y=tuple(sorted(need|set(extra)))
            if len(y)==p or len(set(S)&set(y))<k: continue
            n+=1; tot={}; ys=set(y)
            Tpool=[x for x in Sc if (x+1)%p in ys]
            for kk in range(1,len(Tpool)+1):
                for T in itertools.combinations(Tpool,kk):
                    if len(T)==len(Sc): continue
                    Sp=tuple(sorted(S+T)); Tc=tuple(x for x in G if x not in T)
                    s=(-1)**len(T)*sg(T,Tc)*sg(S,T)
                    out=M.xir(Sp, M.rho_inv(M.xir(Tc, M.rho_inv({(0,y):1}))))
                    nzterm+=bool(out)
                    for a,c in out.items(): M.add(tot,a,s*c)
            if tot:
                bad+=1
                if len(ex)<3: ex.append((S,y,tot))
print(f"p={p} rule={rule}: candidate pairs {n}, nonzero terms {nzterm}, Theta nonzero on {bad}, time {time.time()-t0:.0f}s, xi cache {len(M.xi_cache)}")
for e in ex: print("   ",e)
