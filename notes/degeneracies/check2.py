"""Termwise test: c_r on basis tuples with an adjacent pair S_j cup S_{j+1} = Gbar."""
import itertools, sys
from xi import Model
from check1 import faces

def run(p, nmax, seed=0, show=3):
    M = Model(p, seed)
    F = faces(p)
    full = set(range(p))
    for n in range(1, nmax + 1):
        tot = nz = 0
        ex = []
        for tup in itertools.product(F, repeat=n + 1):
            if set.intersection(*[set(t) for t in tup]):
                continue
            js = [j for j in range(n) if set(tup[j]) | set(tup[j + 1]) == full]
            if not js:
                continue
            tot += 1
            U = M.c(tup)
            if U:
                nz += 1
                if len(ex) < show:
                    ex.append((tup, js, U))
        print(f"p={p} seed={seed} n={n}: degenerate-type basis tuples {tot}, with c_r != 0: {nz}")
        for e in ex:
            print("   ", e)

if __name__ == "__main__":
    p = int(sys.argv[1]); nmax = int(sys.argv[2]); seed = int(sys.argv[3]) if len(sys.argv) > 3 else 0
    run(p, nmax, seed)
