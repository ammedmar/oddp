"""Checks for even_prime.md (p = 2).

1. c_r of sec/tensor-and-splice.tex, computed with the model of ../degeneracies/xi.py at p = 2,
   agrees with the closed formula of even_prime.md, section 3, on all tensors of faces of S(G).
2. The composite of Theorem 15 at p = 2, dualized, sends e_i to the surjection element
   (rho, 1, rho, 1, ...) of length i + 2, for all pairs of faces of Delta^n, n <= NMAX;
   e_{-1} goes to 0.
3. The resulting maps D_i : N(Delta^n) -> N(Delta^n)^{(x)2} satisfy, over F_2,
   d D_i + D_i d = (1 + T) D_{i-1}, D_{-1} = 0, and D_0 is the Alexander-Whitney diagonal with the front face on input rho.
4. Termwise vanishing on degenerate elements: no nonzero term has two consecutive vertex columns
   with union Gbar.
Usage: python3 check.py [NMAX]
"""
import sys, itertools
sys.path.insert(0, '../degeneracies')
from xi import Model

NMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 6
M = Model(2)
faces = [(), (0,), (1,)]  # faces of S(G): empty, {1}, {rho}

# ---------- 1. c_r against the closed formula
def closed_c(t):
    """t: tuple of faces; returns dict like Model.c, mod 2."""
    e = 0; eff = []
    for a in t:
        if a == ():
            e += 1
        else:
            eff.append((a[0] + e) % 2)
    k = len(eff)
    if k == 0:
        return {(0, ()): 1}
    if len(set(eff)) > 1:
        return {}
    return {(k - 1, (eff[0],)): 1}

for r in range(1, 9):
    for t in itertools.product(faces, repeat=r):
        assert M.c(list(t)) == closed_c(t), (t, M.c(list(t)), closed_c(t))
print("1. c_r = closed formula for r <= 8")

# ---------- 2. composite versus surjection elements
def composite(s1, s2, n):
    """s1, s2: faces of Delta^n (vertex sets) on inputs 1 and rho.
    Returns dict {(i, g): 1}: the coefficient of (g e_i)^vee in the image of the predual
    basis element, g in {0, 1} (rho^g)."""
    S = []
    for v in range(n + 1):
        Sv = tuple(x for x, s in ((0, s1), (1, s2)) if v not in s)
        S.append(Sv)
    if any(len(Sv) == 2 for Sv in S):   # pi kills Gbar
        return {}
    U = M.c(S)
    out = {}
    for (j, f), c in U.items():
        r = n + 1
        if f == ():          # bottom copy of k, maps to N e_r^vee in the next stage
            q = r
            for g in (0, 1):
                out[(q - 1, g)] = 1
        else:
            q = r - 1 - j
            out[(q - 1, f[0])] = 1
    return out

def surjection(i, n, first):
    """Terms of the surjection element (first, other, first, ...) of length i+2 on Delta^n, over F_2.
    Returns set of pairs (face on input 1, face on input rho) as frozensets."""
    word = [(first + j) % 2 for j in range(i + 2)]
    res = {}
    for cuts in itertools.combinations_with_replacement(range(n + 1), i + 1):
        pts = (0,) + cuts + (n,)
        fs = [[], []]
        ok = True
        for j in range(i + 2):
            iv = list(range(pts[j], pts[j + 1] + 1))
            fs[word[j]] += iv
        for f in fs:
            if len(set(f)) < len(f): ok = False   # repeated vertex: degenerate
        if not ok: continue
        key = (frozenset(fs[0]), frozenset(fs[1]))
        res[key] = res.get(key, 0) ^ 1
    return {k for k, v in res.items() if v}

def allfaces(n):
    for k in range(1, n + 2):
        for f in itertools.combinations(range(n + 1), k):
            yield frozenset(f)

D = {}   # D[(n, i)] = set of (s1, s2) with coefficient 1 for e_i
for n in range(NMAX + 1):
    ops = {}
    for s1 in allfaces(n):
        for s2 in allfaces(n):
            for (i, g), c in composite(s1, s2, n).items():
                ops.setdefault((i, g), set()).add((s1, s2))
    assert not any(i < 0 for (i, g) in ops), "nonzero e_{-1} component"
    for i in range(0, n + 1):
        for g in (0, 1):
            got = ops.get((i, g), set())
            # (g e_i) operation: g = 0 -> word starts with rho (input index 1); g = 1 -> starts with 1
            want = surjection(i, n, 1 - g)
            assert got == want, (n, i, g, sorted(map(lambda x: (sorted(x[0]), sorted(x[1])), got ^ want)))
        D[(n, i)] = ops.get((i, 0), set())
print("2. e_i -> surjection (rho,1,rho,...) and rho e_i -> (1,rho,1,...), n <=", NMAX, "; e_{-1} -> 0")

# ---------- 3. chain relations over F_2 on Delta^n
def Dfun(i, n, simplex):
    """D_i on a face 'simplex' (sorted tuple) of Delta^n, by naturality (relabel)."""
    m = len(simplex) - 1
    out = {}
    for s1, s2 in D.get((m, i), set()) if i >= 0 else set():
        key = (tuple(simplex[v] for v in sorted(s1)), tuple(simplex[v] for v in sorted(s2)))
        out[key] = out.get(key, 0) ^ 1
    return {k for k, v in out.items() if v}

def bd(f): return [f[:l] + f[l + 1:] for l in range(len(f)) if len(f) > 1]
def xor(A, B): return A ^ B

for n in range(1, NMAX + 1):
    top = tuple(range(n + 1))
    for i in range(0, n + 1):
        lhs = set()
        for a, b in Dfun(i, n, top):
            for a2 in bd(a): lhs ^= {(a2, b)}
            for b2 in bd(b): lhs ^= {(a, b2)}
        for f in bd(top):
            lhs ^= Dfun(i, n, f)
        prev = Dfun(i - 1, n, top)
        rhs = prev ^ {(b, a) for a, b in prev}
        assert lhs == rhs, (n, i)
# pairs are (face on input 1, face on input rho): the front face goes to input rho
aw = {(frozenset(range(k, 3 + 1)), frozenset(range(0, k + 1))) for k in range(4)}
assert D[(3, 0)] == aw
print("3. d D_i + D_i d = (1+T) D_{i-1} on Delta^n, n <=", NMAX, "; D_0 = Alexander-Whitney with front face on input rho")

# ---------- 4. termwise degeneracy condition
for n in range(1, NMAX + 1):
    for s1 in allfaces(n):
        for s2 in allfaces(n):
            if not composite(s1, s2, n): continue
            S = [tuple(x for x, s in ((0, s1), (1, s2)) if v not in s) for v in range(n + 1)]
            for j in range(n):
                assert not (len(S[j]) == 1 and len(S[j + 1]) == 1 and S[j] != S[j + 1])
print("4. no nonzero term has consecutive columns {1},{rho}: termwise descent, n <=", NMAX)

# ---------- 5. U-form (vertex columns) of the operations
def uform(i, n):
    """Pairs (face on input 1, face on input rho) for e_i: U = {u_1 < ... < u_{n-i}} runs over the vertices
    lying in exactly one face, U^0 = {u_l : u_l = l mod 2} (l from 1), U^1 = U - U^0;
    input rho gets [n] - U^0 and input 1 gets [n] - U^1."""
    full = frozenset(range(n + 1)); res = set()
    for U in itertools.combinations(range(n + 1), n - i):
        U0 = frozenset(u for l, u in enumerate(U, 1) if (u - l) % 2 == 0)
        U1 = frozenset(U) - U0
        res.add((full - U1, full - U0))
    return res
for n in range(NMAX + 1):
    for i in range(n + 1):
        assert uform(i, n) == D[(n, i)], (n, i)
print("5. e_i -> sum over U of (d_{U^1} on input 1) (x) (d_{U^0} on input rho), n <=", NMAX)
