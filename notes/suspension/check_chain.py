"""Sanity check of common.psi: it is a chain map Nat^c(p) -> What^vee.
Total differential in Frobenius coordinates: ordinary tensor differential plus (eq:predual-trace-faces).
Differential of What^vee (as in the proof of Lemma 6): d e_q^vee = rho^{-1} T e_{q+1}^vee (q even),
N e_{q+1}^vee (q odd).  Usage: python3 check_chain.py p nmax seed"""
import sys, itertools
from common import Model, Phi, psi

def all_tuples(p, n):
    F = [f for k in range(p + 1) for f in itertools.combinations(range(p), k)]
    for S in itertools.product(F, repeat=n + 1):
        if not set.intersection(*[set(s) for s in S]):
            yield S

def psi_full(M, Ph, S):
    if any(len(f) == M.p for f in S):
        return {}
    return psi(M, Ph, S)

def total_bd(M, S):
    p = M.p; n = len(S) - 1; res = []
    pre = 0
    for i, f in enumerate(S):
        for l in range(len(f)):
            res.append(((-1) ** (pre + l), S[:i] + (f[:l] + f[l + 1:],) + S[i + 1:]))
        pre += len(f)
    if n >= 1:
        pre = 0
        for i, f in enumerate(S):
            if len(f) == p:
                res.append(((-1) ** (n + pre), S[:i] + S[i + 1:]))
            pre += len(f)
    return res

def bdW(M, X):
    p = M.p; Y = {}
    for (Q, g), c in X.items():
        if Q % 2 == 0:   # rho^{-1}(rho - 1) = 1 - rho^{-1}
            M.add(Y, (Q + 1, g), c); M.add(Y, (Q + 1, (g - 1) % p), -c)
        else:
            for h in range(p): M.add(Y, (Q + 1, (g + h) % p), c)
    return Y

def run(p, nmax, seed):
    M = Model(p, seed); Ph = Phi(M)
    bad = tot = 0
    for n in range(nmax + 1):
        for S in all_tuples(p, n):
            tot += 1
            lhs = {}
            for s, T in total_bd(M, S):
                for k, c in psi_full(M, Ph, T).items(): M.add(lhs, k, s * c)
            rhs = bdW(M, psi_full(M, Ph, S))
            if lhs != rhs:
                bad += 1
                if bad <= 3: print("   ", S, lhs, rhs)
    print(f"p={p} n<={nmax} seed={seed}: generators {tot}, chain-map failures {bad}")

if __name__ == "__main__":
    run(*[int(x) for x in sys.argv[1:]])
