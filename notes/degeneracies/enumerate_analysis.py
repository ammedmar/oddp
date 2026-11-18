import pickle, collections
p=7
res=pickle.load(open("res7.pkl","rb"))
n=len(res[0][0])
def runs(F): return sum(1 for x in F if (x-1)%p not in F)
idx3=[i for i in range(n) if runs(res[0][0][i])==3]
bykey=collections.defaultdict(list)
for c,b in res: bykey[tuple(c[i] for i in idx3)].append((c,bool(b)))
for key,L in bykey.items():
    if not any(b for _,b in L): continue
    # which single orbits matter
    dep=[]
    for i in range(n):
        if i in idx3: continue
        vals=collections.defaultdict(set)
        for c,b in L: vals[c[i]].add(b)
        tabs={v:sum(b for c,b in L if c[i]==v) for v in vals}
        if len(set(tabs.values()))>1: dep.append(tabs)
    print(key); [print("    ",t) for t in dep]
    i_dep=[i for i in range(n) if i not in idx3 and len(set(sum(b for c,b in L if c[i]==v) for v in set(c[i] for c,_ in L)))>1]
    combos=collections.Counter((tuple(c[i] for i in i_dep),b) for c,b in L)
    print("     joint:",dict(combos))
