"""Variants: (a) signed sum at c level, (b) signed sum of the partial nest u_j, (c) negative control with eps=1."""
import itertools, sys
from xi import Model
from phi import Phi
from check4 import phir
from degen import nonempty_faces, to_frob, eps_table

def nest(M, faces):
    U = {(0, faces[-1]): 1}
    for a in reversed(faces[:-1]):
        U = M.xir(a, M.rho_inv(U))
    return U

def run(p, n, seed):
    M = Model(p, seed); Ph = Phi(M)
    eps, conf = eps_table(n, p)
    full = tuple(range(p))
    cnt = {"c": 0, "u_j": 0, "ctrl_phi": 0, "u_j_tailempty": 0}
    tot = 0
    for x in itertools.product(nonempty_faces(n - 1), repeat=p):
        for j in range(n):
            lifts_k = []
            for t in x:
                pre = [v if v <= j else v + 1 for v in t]
                L = [tuple(sorted(pre))]
                if j in t:
                    L.append(tuple(sorted([v if v != j else j + 1 for v in pre])))
                lifts_k.append(L)
            tc, tu, tctrl = {}, {}, {}
            tailempty = None
            for y in itertools.product(*lifts_k):
                S = to_frob(y, n, p)
                if any(f == full for f in S):
                    continue
                if tailempty is None:
                    tailempty = not set.intersection(*[set(f) for f in S[j:]])
                for k, c in M.c(S).items(): M.add(tc, k, eps[y] * c)
                for k, c in nest(M, S[j:]).items(): M.add(tu, k, eps[y] * c)
                for k, c in phir(Ph, M.c(S)).items(): M.add(tctrl, k, c)
            tot += 1
            cnt["c"] += bool(tc); cnt["u_j"] += bool(tu); cnt["ctrl_phi"] += bool(tctrl)
            if tailempty and tu: cnt["u_j_tailempty"] += 1
    print(p, n, seed, "generators", tot, cnt)

if __name__ == "__main__":
    a = [int(v) for v in sys.argv[1:]]
    run(*a)
