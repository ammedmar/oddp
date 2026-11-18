"""Chains of leads (degeneracies.md, section 6).  Stage A: chains sigma = s_0 > s_1 > ... > s_j with distinct
   leads, giving Q, and W nonempty with W in sigma, rho W in Q, W not in Q.  Stage B: chains with distinct leads from
   the complement of W, removing the elements of rho^{-1}Q not in W.  A nonzero term of (L) needs a stage B survivor.
   Usage: chains.py p rule   (rule = lexmin | lexmax | lr<seed>, longest run with random ties | any other string as random seed)."""
import sys, itertools, random, collections
sys.setrecursionlimit(100000)
p=int(sys.argv[1]); rule=sys.argv[2]; G=frozenset(range(p))
def word(s,v): return tuple(1 if (v+i)%p in s else 0 for i in range(p))
cache={}
rng=random.Random(rule)
def lead(s):
    if s in cache: return cache[s]
    starts=[v for v in s if (v-1)%p not in s]
    if rule=="lexmin": l=max(starts,key=lambda v:word(s,v))
    elif rule=="lexmax": l=min(starts,key=lambda v:word(s,v))
    elif rule.startswith("lr"):
        rl=lambda v:word(s,v).index(0); m=max(map(rl,starts)); l=rng.choice(sorted(v for v in starts if rl(v)==m))
    else:
        l=rng.choice(sorted(starts))
    for t in range(p): cache[frozenset((x+t)%p for x in s)]=(l+t)%p
    return cache[s]
def chains(s,I,used):
    """yield lead sets (frozenset) of chains removing all of I from s, distinct leads; 'used' = leads so far (incl. lead(s))"""
    if not I:
        yield used; return
    for t in I:
        s2=s-{t}; l=lead(s2)
        if l in used: continue
        yield from chains(s2,I-{t},used|{l})
stA=stB=0; exA=[]; exB=[]; whyfail=collections.Counter()
for k in range(1,p):
    for rest in itertools.combinations(range(1,p),k-1):
        sig=frozenset((0,)+rest)
        if lead(sig)!=0: continue
        for kk in range(1,k):
            for I in itertools.combinations(sorted(sig),kk):
                Qs=set(chains(sig,frozenset(I),frozenset([0])))
                for Q in Qs:
                    pre=[(q-1)%p for q in Q if (q-1)%p in sig]
                    for m in range(1,len(pre)+1):
                        for W in itertools.combinations(pre,m):
                            W=frozenset(W)
                            if W<=Q: whyfail["W in Q"]+=1; continue
                            stA+=1
                            if len(exA)<3: exA.append((sorted(sig),I,sorted(Q),sorted(W)))
                            tau=G-W; Ip=frozenset((q-1)%p for q in Q)-W
                            l0=lead(tau)
                            if l0 not in Q: whyfail["lead(W^c) not in Q"]+=1; continue
                            Rs=set(chains(tau,Ip,frozenset([l0])))
                            if Rs:
                                stB+=1
                                if len(exB)<5: exB.append((sorted(sig),I,sorted(Q),sorted(W),[sorted(R) for R in Rs]))
                            else: whyfail["no distinct outer chain"]+=1
print(p,rule,"stage A configs",stA,"stage B survivors",stB,dict(whyfail))
for e in exA: print("  A:",e)
for e in exB: print("  B:",e)
