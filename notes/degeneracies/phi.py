import random, itertools
from xi import Model, sort_sign

class Phi:
    def __init__(self, M, seed=None):
        self.M=M; p=M.p; self.p=p; self.d=p-1
        if seed is None:
            self.rep_of=M.rep_of
        else:
            rng=random.Random(seed); self.rep_of={}; seen=set()
            for k in range(1,p):
                for F in itertools.combinations(range(p),k):
                    orb=[tuple(sorted((x+t)%p for x in F)) for t in range(p)]
                    key=min(orb)
                    if key in seen: continue
                    seen.add(key); Fr=rng.choice(orb)
                    for t in range(p):
                        self.rep_of[frozenset((x+t)%p for x in Fr)]=(t,Fr)
        self.cache={}
    def add(self,D,k,c): self.M.add(D,k,c)
    def act(self,t,X):
        Y={}
        for (q,g),c in X.items():
            self.add(Y,(q,g if q<0 else (g+t)%self.p),c)
        return Y
    def bdW(self,X):
        Y={}; p=self.p
        for (q,g),c in X.items():
            if q==-1: continue
            if q==0: self.add(Y,(-1,0),c)
            elif q%2==1:
                self.add(Y,(q-1,(g+1)%p),c); self.add(Y,(q-1,g),-c)
            elif q>=2:
                for i in range(p): self.add(Y,(q-1,(g+i)%p),c)
        return Y
    def hW(self,X):
        Y={}; p=self.p; d=self.d
        for (q,g),c in X.items():
            if q==-1: self.add(Y,(0,0),c)
            elif q%2==0:
                for i in range(g): self.add(Y,(q+1,i),c)
            else:
                if g==d and q<d-1: self.add(Y,(q+1,0),c)
        return Y
    def phi(self,f):
        if f in self.cache: return self.cache[f]
        if len(f)==0: res={(-1,0):1}
        else:
            t,F=self.rep_of[frozenset(f)]
            s,f0=sort_sign([(x-t)%self.p for x in f])
            if f0==f and t%self.p==0 or (f0==f and F==f):
                acc={}
                for s2,g in self.M.bd(f):
                    for k,c in self.phi(g).items(): self.add(acc,k,s2*c)
                res=self.hW(acc)
            else:
                res={k:(s*c)%self.p for k,c in self.act(t,self.phi(f0)).items()}
        self.cache[f]=res; return res
