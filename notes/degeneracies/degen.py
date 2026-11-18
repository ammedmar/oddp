"""Signed test: does Psi = phi^{o r} c_r pi kill the images of the degeneracies?

Original coordinates of L^p_{[n]}: p-tuples (tau_1, ..., tau_p) of nonempty faces of Delta^n,
standing for tau_1^vee (x) ... (x) tau_p^vee.  Degeneracies have only + signs there.
Frobenius coordinates: (S_0, ..., S_n), S_v = {k : v not in tau_k}.
The sign eps of the identification is fixed, up to one global sign per n, by requiring that it
intertwines the vertical differentials (cochain coboundary in each factor, Koszul signs;
ordinary tensor differential of faces of Gbar on the Frobenius side).
"""
import itertools, sys
from collections import deque
from xi import Model, sort_sign
from phi import Phi
from check4 import phir


def nonempty_faces(n):
    out = []
    for k in range(1, n + 2):
        out += list(itertools.combinations(range(n + 1), k))
    return out


def to_frob(taus, n, p):
    return tuple(tuple(k for k in range(p) if v not in taus[k]) for v in range(n + 1))


def orig_bd(taus, n):
    """Coboundary of tau_1^vee (x) ... ; returns list of (sign, taus')."""
    res = []
    pre = 0  # sum of degrees of earlier factors, degree of tau^vee = -(|tau|-1)
    for k, t in enumerate(taus):
        deg = -(len(t) - 1)
        for v in range(n + 1):
            if v in t:
                continue
            s_new = tuple(sorted(t + (v,)))
            l = s_new.index(v)
            coef = -((-1) ** deg) * ((-1) ** l)
            res.append(((-1) ** pre * coef, taus[:k] + (s_new,) + taus[k + 1:]))
        pre += deg
    return res


def frob_bd(S):
    res = []
    pre = 0
    for i, f in enumerate(S):
        for l in range(len(f)):
            res.append(((-1) ** (pre + l), S[:i] + (f[:l] + f[l + 1:],) + S[i + 1:]))
        pre += len(f)
    return res


def eps_table(n, p):
    """BFS from all-full tuple; eps[taus] with Phi(taus) = eps * frob(taus)."""
    full = tuple(range(n + 1))
    start = (full,) * p
    eps = {start: 1}
    # Phi(d x) = d Phi(x).  Go downward in Frobenius = upward in taus? The coboundary adds
    # vertices to tau, i.e. removes elements of S.  So from x, each term (s, y) of orig_bd(x)
    # must match the term of frob_bd(frob(x)) giving frob(y) with sign s':
    #   s * eps[y] = eps[x] * s'.
    # Traverse in reverse: from start (all full taus, S all empty) go to smaller taus.
    # Easier: iterate over all x, propagate from x to y; order by total size of taus descending
    # does not reach smaller ones, so instead propagate from y to x: eps[x] = s*eps[y]/s'.
    allx = list(itertools.product(nonempty_faces(n), repeat=p))
    allx.sort(key=lambda t: -sum(len(a) for a in t))
    conflicts = 0
    for x in allx:
        if x == start:
            continue
        Fx = to_frob(x, n, p)
        fb = {}
        for s2, T in frob_bd(Fx):
            fb[T] = fb.get(T, 0) + s2
        val = None
        for s, y in orig_bd(x, n):
            Fy = to_frob(y, n, p)
            e = s * eps[y] * fb[Fy]  # fb[Fy] is +-1
            if val is None:
                val = e
            elif val != e:
                conflicts += 1
        eps[x] = val
    return eps, conflicts


def run(p, n, seed, phiseed=None, verbose=2):
    """Test images of s_j : L_{[n-1]} -> L_{[n]}."""
    M = Model(p, seed)
    Ph = Phi(M, phiseed)
    eps, conf = eps_table(n, p)
    print(f"p={p} n={n}: sign table conflicts {conf}")
    full = tuple(range(p))
    bad = tot = 0
    shown = 0
    for x in itertools.product(nonempty_faces(n - 1), repeat=p):
        for j in range(n):
            # lifts of each tau_k under s^j : [n] -> [n-1]
            lifts_k = []
            for t in x:
                L = []
                pre = [v if v <= j else v + 1 for v in t]
                if j in t:
                    L.append(tuple(sorted(pre)))  # contains j, not j+1
                    L.append(tuple(sorted([v if v != j else j + 1 for v in pre])))
                else:
                    L.append(tuple(sorted(pre)))
                lifts_k.append(L)
            total = {}
            for y in itertools.product(*lifts_k):
                S = to_frob(y, n, p)
                if any(f == full for f in S):
                    continue  # killed by pi
                U = M.c(S)
                V = phir(Ph, U)
                for k, c in V.items():
                    M.add(total, k, eps[y] * c)
            tot += 1
            if total:
                bad += 1
                if shown < verbose:
                    shown += 1
                    print("   nonzero:", x, "j=", j, total)
    print(f"p={p} n={n} seed={seed} phiseed={phiseed}: degenerate generators {tot}, Psi != 0 on {bad}")


if __name__ == "__main__":
    a = [int(v) for v in sys.argv[1:]]
    run(a[0], a[1], a[2], a[3] if len(a) > 3 else None)
