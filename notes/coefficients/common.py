"""Integral models of h_W, phi, gamma for sec/minimal-and-simplex.tex.

Faces of Gbar: sorted tuples of exponents 0..d (vertex rho^k <-> k).
Elements of Sigma^d (W_<d>)_L: dict (q, g) -> int, meaning rho^g e_q; (-1, 0) is the copy of k.
Elements of (W_<d>)_R: same keys, (d, 0) is the top copy of k (source of eta).
Elements of A: dict face -> int.  Coefficients are integers unless reduced explicitly.
"""
import itertools, random
from math import factorial


def sort_sign(lst):
    lst = list(lst)
    if len(set(lst)) < len(lst):
        return 0, None
    s = 1
    for i in range(len(lst)):
        for j in range(i + 1, len(lst)):
            if lst[i] > lst[j]:
                s = -s
    return s, tuple(sorted(lst))


def add(D, k, c):
    if c == 0:
        return
    v = D.get(k, 0) + c
    if v:
        D[k] = v
    else:
        D.pop(k, None)


def lin(D, X, c=1):
    for k, v in X.items():
        add(D, k, c * v)
    return D


def representatives(p, rule="lex", seed=0):
    """face (frozenset) -> (t, F) with face = rho^t F.  rule: 'lex' (lexicographically
    minimal, satisfies eq:representatives) or 'random' (any element of the orbit)."""
    rng = random.Random(seed)
    rep, seen = {}, set()
    for k in range(1, p):
        for F in itertools.combinations(range(p), k):
            orb = sorted(tuple(sorted((x + t) % p for x in F)) for t in range(p))
            if orb[0] in seen:
                continue
            seen.add(orb[0])
            Fr = orb[0] if rule == "lex" else rng.choice(orb)
            for t in range(p):
                rep[frozenset((x + t) % p for x in Fr)] = (t, Fr)
    return rep


class Simplex:
    def __init__(self, p):
        self.p, self.d, self.m = p, p - 1, (p - 1) // 2
        self.full = tuple(range(p))

    def act(self, t, f):
        return sort_sign([(x + t) % self.p for x in f])

    def mul(self, a, b):
        return sort_sign(list(a) + list(b))

    def bd(self, f):
        return [((-1) ** l, f[:l] + f[l + 1:]) for l in range(len(f))]

    def bdA(self, X):
        Y = {}
        for f, c in X.items():
            for s, g in self.bd(f):
                add(Y, g, s * c)
        return Y

    def actA(self, t, X):
        Y = {}
        for f, c in X.items():
            s, g = self.act(t, f)
            add(Y, g, s * c)
        return Y

    def z(self):
        return {g: s for s, g in self.bd(self.full)}

    def faces(self, k):
        return list(itertools.combinations(range(self.p), k))


class WL:
    """Sigma^d (W_<d>)_L: degree 0 is k = (-1,0), degree q+1 is R e_q, 0 <= q <= d-1."""
    def __init__(self, p):
        self.p, self.d = p, p - 1

    def act(self, t, X):
        Y = {}
        for (q, g), c in X.items():
            add(Y, (q, g if q < 0 else (g + t) % self.p), c)
        return Y

    def bd(self, X):
        Y, p = {}, self.p
        for (q, g), c in X.items():
            if q == -1:
                continue
            if q == 0:
                add(Y, (-1, 0), c)
            elif q % 2 == 1:
                add(Y, (q - 1, (g + 1) % p), c); add(Y, (q - 1, g), -c)
            else:
                for i in range(p):
                    add(Y, (q - 1, (g + i) % p), c)
        return Y

    def h(self, X):
        Y, d = {}, self.d
        for (q, g), c in X.items():
            if q == -1:
                add(Y, (0, 0), c)
            elif q % 2 == 0:
                if q < d - 1 or True:
                    for i in range(g):
                        add(Y, (q + 1, i), c)
            else:
                if g == d and q < d - 1:
                    add(Y, (q + 1, 0), c)
        # h has degree 1: nothing above e_{d-1}
        return {k: v for k, v in Y.items() if k[0] <= d - 1}

    def N(self, q):
        return {(q, g): 1 for g in range(self.p)}

    def basis(self, deg):
        if deg == 0:
            return [(-1, 0)]
        return [(deg - 1, g) for g in range(self.p)]


class Phi:
    """phi of st:inverse-factorial-comparison over Z, by st:recursion."""
    def __init__(self, p, rep):
        self.S, self.W, self.rep, self.p = Simplex(p), WL(p), rep, p
        self.cache = {}

    def __call__(self, f):
        if f in self.cache:
            return self.cache[f]
        if len(f) == 0:
            res = {(-1, 0): 1}
        else:
            t, F = self.rep[frozenset(f)]
            if tuple(F) == f:
                acc = {}
                for s, g in self.S.bd(f):
                    lin(acc, self(g), s)
                res = self.W.h(acc)
            else:
                s, f0 = self.S.act(-t, f)
                # f = rho^t f0 up to sign: rho^t f0 = s' f with s' = sign
                s2, _ = self.S.act(t, f0)
                res = {k: s2 * v for k, v in self.W.act(t, self(F)).items()}
        self.cache[f] = res
        return res

    def on(self, X):
        Y = {}
        for f, c in X.items():
            lin(Y, self(f), c)
        return Y


class Gamma:
    """gamma of st:factorial-comparison over Z: (W_<d>)_R -> (A_<p>)_R.
    Degree i < d: R e_i -> faces with i+1 vertices; degree d: k -> k, scalar a_gamma."""
    def __init__(self, p):
        self.S, self.p, self.d = Simplex(p), p, p - 1
        self.cache = {}

    def bdW(self, q, g):
        p = self.p
        if q == 0:
            return None
        if q % 2 == 1:
            return {(q - 1, (g + 1) % p): 1, (q - 1, g): -1}
        return {(q - 1, (g + i) % p): 1 for i in range(p)}

    def hA(self, X):
        Y = {}
        for f, c in X.items():
            s, g = self.S.mul((0,), f)
            if s:
                add(Y, g, s * c)
        return Y

    def e(self, q, g=0):
        if (q, g) in self.cache:
            return self.cache[(q, g)]
        if g:
            res = self.S.actA(g, self.e(q, 0))
        elif q == 0:
            res = {(0,): 1}
        else:
            acc = {}
            for (q1, g1), c in self.bdW(q, 0).items():
                lin(acc, self.e(q1, g1), c)
            res = self.hA(acc)
        self.cache[(q, g)] = res
        return res

    def terminal(self):
        """a_gamma with N gamma(e_{d-1}) = a_gamma z."""
        acc = {}
        for g in range(self.p):
            lin(acc, self.e(self.d - 1, g))
        z = self.S.z()
        f0 = next(iter(z))
        a = acc.get(f0, 0) * z[f0]
        assert acc == {f: a * v for f, v in z.items() if a * v}, "not a multiple of z"
        return a
