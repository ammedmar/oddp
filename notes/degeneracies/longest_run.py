"""Longest-run representatives (degeneracies.md, section 6): the lead of a face is the first vertex of one of its
   longest runs.  Nondeterministic model: at every step any such vertex may be the lead, so all tie-breakings are
   covered at once.  Enumerates all configurations 1 to 3 of section 6(b) and checks the claim of the proof:
   the last set of the outer chain equals X_Theta, the first set of the inner chain whose longest run has the
   final length, and the two chains give it different leads.  Usage: longest_run.py p."""
import sys, itertools, collections
sys.setrecursionlimit(100000)
p=int(sys.argv[1]); G=frozenset(range(p))
def longest(s):
    """(length of the longest runs, their first vertices)"""
    out=[]; m=0
    for v in s:
        if (v-1)%p not in s:
            r=0
            while (v+r)%p in s: r+=1
            if r>m: m=r; out=[v]
            elif r==m: out.append(v)
    return m,out
def chains(s,I,used,hist):
    if not I:
        yield hist; return
    for t in I:
        s2=s-{t}
        for l in longest(s2)[1]:
            if l in used: continue
            yield from chains(s2,I-{t},used|{l},hist+((s2,l),))
stageA=n=bad=0; plateau=collections.Counter()
for k in range(1,p):
    for rest in itertools.combinations(range(1,p),k-1):
        X0=frozenset((0,)+rest)
        if 0 not in longest(X0)[1]: continue
        for kk in range(1,k):
            for I in itertools.combinations(sorted(X0),kk):
                for inner in chains(X0,frozenset(I),frozenset([0]),((X0,0),)):
                    Q=frozenset(l for s,l in inner)
                    final=longest(inner[-1][0])[0]
                    theta=min(i for i,(s,l) in enumerate(inner) if longest(s)[0]==final)
                    pre=[(q-1)%p for q in Q if (q-1)%p in X0]
                    for m in range(1,len(pre)+1):
                        for W in itertools.combinations(pre,m):
                            W=frozenset(W); stageA+=1; Y0=G-W; P=frozenset((q-1)%p for q in Q)-W
                            for l0 in longest(Y0)[1]:
                                for outer in chains(Y0,P,frozenset([l0]),((Y0,l0),)):
                                    n+=1; plateau[len(inner)-theta]+=1
                                    if not (outer[-1][0]==inner[theta][0] and outer[-1][1]!=inner[theta][1]): bad+=1
print(f"p={p}: inner chains with W: {stageA}; nondeterministic configurations: {n}; "
      f"not of the form 'last outer set = X_Theta with a different lead': {bad}")
print("   number of inner sets from X_Theta on:",dict(sorted(plateau.items())))
