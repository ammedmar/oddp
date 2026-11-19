"""The Frobenius transpose psi of gamma, over Z.

psi(sigma) = s_j sum_g tr(sigma . gamma(rho^g e_{d-j})) rho^{g+c_j} e_{j-1}   (|sigma| = j >= 1),
psi(empty) = s_0 a_gamma = m!  (the copy of k).
The signs s_j and shifts c_j are found by a depth-first search (the first solution is kept) so that psi is a chain map
Sigma^d (A_<p>)_L -> Sigma^d (W_<d>)_L; the script reports them, the terminal value
psi(z), and compares psi with m! phi (integrally and mod p) for the given representatives.

Usage: python3 psi.py p [rule] [seed]
"""
import sys
from math import factorial
from common import *

p = int(sys.argv[1]); rule = sys.argv[2] if len(sys.argv) > 2 else "lex"
seed = int(sys.argv[3]) if len(sys.argv) > 3 else 0
S, W, G = Simplex(p), WL(p), Gamma(p); d, m = p - 1, (p - 1) // 2
a = G.terminal(); assert a == factorial(m)

def tr(X):
    return X.get(S.full, 0)

def raw(f):  # without s_j, c_j: dict g -> coefficient
    j = len(f)
    out = {}
    for g in range(p):
        prod = {}
        for t, c in G.e(d - j, g).items():
            s, u = S.mul(f, t)
            if s:
                add(prod, u, s * c)
        v = tr(prod)
        if v:
            out[g] = v
    return out

signs, shifts = {0: 1}, {0: 0}

def psi_with(f, s, c):
    j = len(f)
    if j == 0:
        return {(-1, 0): a}
    return {(j - 1, (g + c) % p): s * v for g, v in raw(f).items()}

def psi(f):
    return psi_with(f, signs[len(f)], shifts[len(f)])

def psi_on(X):
    Y = {}
    for f, c in X.items():
        lin(Y, psi(f), c)
    return Y

def search(j):
    """depth-first search for the signs and shifts in degrees >= j."""
    if j > d:
        return True
    for s in (1, -1):
        for c in range(p):
            if all(W.bd(psi_with(f, s, c)) == psi_on(S.bdA({f: 1})) for f in S.faces(j)):
                signs[j], shifts[j] = s, c
                if search(j + 1):
                    return True
    signs.pop(j, None); shifts.pop(j, None)
    return False

assert search(1), "no signs and shifts"
# equivariance
for j in range(d + 1):
    for f in S.faces(j):
        s, g = S.act(1, f)
        assert W.act(1, psi(f)) == {k: s * v for k, v in psi(g).items()}, ("equiv", f)
term = psi_on(S.z())
print(f"p={p}: signs={[signs[j] for j in range(d+1)]}, shifts={[shifts[j] for j in range(d+1)]}, psi(z)={term}")

rep = representatives(p, rule, seed)
phi = Phi(p, rep)
diffZ = diffp = 0; total = 0
for j in range(1, d + 1):
    for f in S.faces(j):
        D = lin(dict(psi(f)), phi(f), -a)
        total += 1
        if D: diffZ += 1
        if any(v % p for v in D.values()): diffp += 1
print(f"  rule={rule} seed={seed}: faces with psi != m! phi over Z: {diffZ}/{total}, mod p: {diffp}/{total}")
# normalization of psi w.r.t. h_W on the basis of representatives
bad = sum(1 for F in set(v[1] for v in rep.values()) if W.h(psi(tuple(F))))
print(f"  representatives F with h_W psi(F) != 0: {bad}")
# number of terms
mx = max(len(psi(f)) for j in range(1, d + 1) for f in S.faces(j))
mxphi = max(len(phi(f)) for j in range(1, d + 1) for f in S.faces(j))
print(f"  max terms on a face: psi {mx}, phi {mxphi}; coefficients of psi: {sorted(set(v for j in range(1,d+1) for f in S.faces(j) for v in psi(f).values()))}")
