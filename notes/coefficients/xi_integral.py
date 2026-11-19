"""xi_1 over Z: run the model of ../degeneracies/xi.py with a large prime modulus and lift
coefficients to (-P/2, P/2).  Checks that all coefficients are small integers, that xi_1 is a
chain map, and the insertion identities eq:xi-final-insertion, eq:xi-initial-insertion.
Usage: python3 xi_integral.py p [seed]
"""
import sys, itertools
sys.path.insert(0, '../degeneracies')
from xi import Model

p = int(sys.argv[1]); seed = int(sys.argv[2]) if len(sys.argv) > 2 else 0
M = Model(p, seed); BIG = (1 << 61) - 1; M.P = BIG
lift = lambda X: {k: (v if v < BIG // 2 else v - BIG) for k, v in X.items()}
faces = [f for k in range(p) for f in itertools.combinations(range(p), k)]
mx = 0
for a in faces:
    for b in faces:
        X = lift(M.xi1(a, b)); mx = max([mx] + [abs(v) for v in X.values()])
        # chain map: T2_bd xi(a(x)b) = xi(bd a (x) b) + (-1)^|a| xi(a (x) bd b)
        lhs = M.T2_bd(M.xi1(a, b)); rhs = {}
        for s, g in M.bd(a):
            for k, c in M.xi1(g, b).items(): M.add(rhs, k, s * c)
        for s, g in M.bd(b):
            for k, c in M.xi1(a, g).items(): M.add(rhs, k, (-1) ** len(a) * s * c)
        assert lift(lhs) == lift(rhs), ("chain", a, b)
z = M.z()
for x in faces:
    # xi(x (x) z) = eta(x): block 2 copy of x if nonempty, z (block 1) if empty
    L = {}
    for s, g in z:
        for k, c in M.xi1(x, g).items(): M.add(L, k, s * c)
    R = {(2, x): 1} if x else {(1, g): s for s, g in z}
    assert lift(L) == R, ("final", x, lift(L))
    # xi(z (x) rho^{-1} x) = eta(x)
    s0, y = M.act(-1, x)
    L = {}
    for s, g in z:
        for k, c in M.xi1(g, y).items(): M.add(L, k, s * s0 * c)
    assert lift(L) == R, ("initial", x, lift(L))
print(f"p={p} seed={seed}: xi_1 integral chain map, insertion identities hold over Z; max |coefficient| = {mx}")
