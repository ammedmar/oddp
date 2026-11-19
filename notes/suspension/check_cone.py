"""The cones of Delta^n are the insertions of the empty face.

Original coordinates of L^p_[n]: p-tuples of nonempty faces tau_k of Delta^n (for tau_1^vee (x) ... ).
Left cone: tau -> 0 * tau (vertices shifted by 1); right cone: tau -> tau * (n+1).
Checks, with the sign tables eps_n of degen.py (each fixed up to one global sign per n):
 1. in Frobenius coordinates the cones are (S_0..S_n) -> (empty, S_0..S_n), resp. (S_0..S_n, empty);
 2. cone * s is a chain map for the vertical differentials, for s(x) = (-1)^{sum_k (k-1)(|tau_k|-1)}
    (left cone), resp. (-1)^{sum_k k(|tau_k|-1)} (right cone), k = 1..p;
 3. eps_{n+1}(cone x) * s(x) * eps_n(x) is independent of x (so the cone is +-(L or R) for each n).
Usage: python3 check_cone.py p nmax"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "degeneracies"))
import itertools
from degen import nonempty_faces, to_frob, orig_bd, eps_table

def coneL(x): return tuple((0,) + tuple(v + 1 for v in t) for t in x)
def coneR(x, n): return tuple(t + (n + 1,) for t in x)
def sL(x): return (-1) ** sum(k * (len(t) - 1) for k, t in enumerate(x))
def sR(x): return (-1) ** sum((k + 1) * (len(t) - 1) for k, t in enumerate(x))

def lin(terms):
    D = {}
    for c, y in terms:
        D[y] = D.get(y, 0) + c
    return {k: v for k, v in D.items() if v}

def run(p, nmax):
    eps = {n: eps_table(n, p)[0] for n in range(nmax + 2)}
    for n in range(nmax + 1):
        X = list(itertools.product(nonempty_faces(n), repeat=p))
        res = {}
        for name, cone, s in (("L", coneL, sL), ("R", lambda x: coneR(x, n), sR)):
            frob_ok = all(to_frob(cone(x), n + 1, p) ==
                          ((((),) + to_frob(x, n, p)) if name == "L" else (to_frob(x, n, p) + ((),)))
                          for x in X)
            chain_ok = all(lin([(c * s(y), cone(y)) for c, y in orig_bd(x, n)]) ==
                           lin([(c * s(x), y) for c, y in orig_bd(cone(x), n + 1)]) for x in X)
            deltas = {int(eps[n + 1][cone(x)] * s(x) * eps[n][x]) for x in X}
            res[name] = (frob_ok, chain_ok, deltas)
        print(f"p={p} n={n}: " + "; ".join(f"{k}: frobenius {v[0]}, chain map {v[1]}, signs {sorted(v[2])}" for k, v in res.items()))

if __name__ == "__main__":
    run(*[int(a) for a in sys.argv[1:]])
