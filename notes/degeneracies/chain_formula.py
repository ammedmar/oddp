"""Chain formula for xi_1 above degree d (degeneracies.md, section 6): for sigma u sigma' = G,
   xi_1(sigma (x) sigma') = lead(sigma) ^ sum_{t in sigma n sigma'} (-1)^{pos(t)} xi_1(sigma - t (x) sigma'),
   with value +-{lead(sigma)} when sigma, sigma' are complementary.  Compared with the recursion of xi.py.
   Usage: chain_formula.py p rule   (rule = lexmin | lexmax | any string as random seed)."""
import sys, itertools
sys.setrecursionlimit(100000)
from xi import Model, sort_sign
import random
def make(p,rule):
    G=tuple(range(p)); rng=random.Random(rule)
    pick={"lexmin":lambda c:c[0],"lexmax":lambda c:c[-1]}.get(rule,lambda c:rng.choice(c))
    M=Model.__new__(Model); M.p=p; M.d=p-1; M.P=p; M.full=G; M.rep_of={}; M.xi_cache={}
    seen=set()
    for k in range(1,p):
        for F in itertools.combinations(range(p),k):
            orb=[tuple(sorted((x+t)%p for x in F)) for t in range(p)]
            if min(orb) in seen: continue
            seen.add(min(orb)); Fr=pick(sorted(o for o in orb if 0 in o and p-1 not in o))
            for t in range(p): M.rep_of[frozenset((x+t)%p for x in Fr)]=(t,Fr)
    return M
def chain_formula(M,sig,sigp):
    """returns dict face->coeff, computed as  xi(s (x) s') = l(s) ^ sum_{t in s n s'} (-1)^{pos_s(t)} xi(s-t (x) s'), base sgn."""
    p=M.p
    I=[t for t in sig if t in sigp]
    l=M.rep_of[frozenset(sig)][0]
    if not I:
        # disjoint cover: xi = sign * {l};   value = rho^l applied to sgn(F,sigma'_0){0}
        s1,a0=M.act(-l,sig); s2,b0=M.act(-l,sigp)
        s=s1*s2*sort_sign(list(a0)+list(b0))[0]
        return {(l,):s%p}
    out={}
    for t in I:
        pos=sig.index(t); rest=sig[:pos]+sig[pos+1:]
        for f,c in chain_formula(M,rest,sigp).items():
            s,g=sort_sign((l,)+f)
            if s: M.add(out,g,((-1)**pos)*s*c)
    return out
if __name__=="__main__":
    p=int(sys.argv[1]); rule=sys.argv[2]; M=make(p,rule); G=tuple(range(p)); bad=n=0
    for k in range(1,p):
        for sig in itertools.combinations(G,k):
            sc=[x for x in G if x not in sig]
            for kk in range(0,k):
                for ex in itertools.combinations(sig,kk):
                    sp=tuple(sorted(sc+list(ex)))
                    v={f:c for (b,f),c in M.xi1(sig,sp).items()}
                    n+=1; bad+= v!=chain_formula(M,sig,sp)
    print(p,rule,"pairs",n,"mismatches",bad)
