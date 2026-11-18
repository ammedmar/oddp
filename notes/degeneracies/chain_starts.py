"""Which starting sets admit a chain (degeneracies.md, section 6), lexicographically minimal representatives.
   For a chain of b with distinct leads Q and every nonempty proper P0 in Q: is there a chain with distinct leads from
   the complement of P0 down to the complement of Q?  P0 is classified by whether it contains lead(b) and whether it
   contains an old element (q with q-1 not in b).  Usage: chain_starts.py p show."""
import sys, itertools, collections, signal
sys.setrecursionlimit(100000)
p=int(sys.argv[1]); G=frozenset(range(p)); show=int(sys.argv[2]); signal.alarm(500)
def word(s,v): return tuple(1 if (v+i)%p in s else 0 for i in range(p))
cache={}
def lead(s):
    if s not in cache:
        cache[s]=max((v for v in s if (v-1)%p not in s),key=lambda v:word(s,v))
    return cache[s]
def chains(s,I,leads):
    if not I:
        yield leads; return
    for t in sorted(I):
        s2=s-{t}; l=lead(s2)
        if l in leads: continue
        yield from chains(s2,I-{t},leads+[l])
def exists(c,I,leads):
    for _ in chains(c,I,leads): return True
    return False
st=collections.Counter(); shown=0
import atexit; atexit.register(lambda: print(p,dict(st)))
for k in range(1,p):
    for rest in itertools.combinations(range(1,p),k-1):
        b=frozenset((0,)+rest)
        if lead(b)!=0: continue
        Qs=set()
        for kk in range(1,k):
            for I in itertools.combinations(sorted(b),kk):
                for leads in chains(b,frozenset(I),[0]): Qs.add(frozenset(leads))
        for Q in Qs:
            old={q for q in Q if (q-1)%p not in b}
            for m in range(1,len(Q)):
                for P0 in itertools.combinations(sorted(Q),m):
                    P0=frozenset(P0); c0=G-P0
                    ok=exists(c0,Q-P0,[lead(c0)])
                    key=("has l0" if 0 in P0 else "no l0", "has old" if P0&old else "all new")
                    st[key+("chain exists" if ok else "none",)]+=1
                    if ok and 0 not in P0 and shown<show:
                        shown+=1; print("b",sorted(b),"Q",sorted(Q),"old",sorted(old),"P0",sorted(P0))
