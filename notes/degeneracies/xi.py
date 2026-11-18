"""Model of xi_1, xi_r, c_r of sec/tensor-and-splice.tex over F_p (p odd).

Faces of Gbar are sorted tuples of exponents 0..d (vertex rho^k <-> k).
All suspensions are by multiples of d (even), so they introduce no signs.
"""
import itertools, random, sys
from functools import lru_cache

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


class Model:
    def __init__(self, p, seed=0):
        self.p = p
        self.d = p - 1
        self.P = p  # coefficients mod p
        self.full = tuple(range(p))
        rng = random.Random(seed)
        # representatives: 0 in F, p-1 (= rho^{-1}) not in F
        self.rep_of = {}  # frozenset face -> (t, F) with face = rho^t F as sets
        seen = set()
        for k in range(1, p):
            for F in itertools.combinations(range(p), k):
                orb = [frozenset((x + t) % p for x in F) for t in range(p)]
                key = min(tuple(sorted(o)) for o in orb)
                if key in seen:
                    continue
                seen.add(key)
                cands = [o for o in orb if 0 in o and (p - 1) not in o]
                Fr = rng.choice(cands)
                for t in range(p):
                    self.rep_of[frozenset((x + t) % p for x in Fr)] = (t, tuple(sorted(Fr)))
        self.xi_cache = {}

    # --- faces
    def act(self, t, face):
        return sort_sign([(x + t) % self.p for x in face])

    def mul(self, a, b):
        return sort_sign(list(a) + list(b))

    def bd(self, face):
        return [((-1) ** l, face[:l] + face[l + 1:]) for l in range(len(face))]

    def z(self):
        return self.bd(self.full)

    # --- elements: dict key -> coeff mod P
    def add(self, D, k, c):
        c %= self.P
        if c == 0:
            return
        v = (D.get(k, 0) + c) % self.P
        if v:
            D[k] = v
        else:
            D.pop(k, None)

    # --- two-block target T2: keys (block, face); block 1 any proper face, block 2 nonempty proper
    def T2_act(self, t, X):
        Y = {}
        for (b, f), c in X.items():
            s, g = self.act(t, f)
            self.add(Y, (b, g), s * c)
        return Y

    def h(self, X):
        d = self.d
        Y = {}
        for (b, f), c in X.items():
            if b == 1 and len(f) < d:
                s, g = self.mul((0,), f)
                if s:
                    self.add(Y, (1, g), s * c)
            elif b == 1 and len(f) == d:
                s, g = self.mul((0,), f)
                if s:  # g = full, trace = s
                    self.add(Y, (2, (0,)), s * c)
            elif b == 2 and len(f) < d:
                s, g = self.mul((0,), f)
                if s:
                    self.add(Y, (2, g), s * c)
        return Y

    def T2_bd(self, X):
        Y = {}
        for (b, f), c in X.items():
            for s, g in self.bd(f):
                if b == 2 and len(g) == 0:
                    for s2, g2 in self.z():
                        self.add(Y, (1, g2), s * s2 * c)
                else:
                    self.add(Y, (b, g), s * c)
        return Y

    # --- xi_1 on pairs of proper faces
    def xi1(self, a, b):
        """xi_1(a (x) b) as T2 element."""
        key = (a, b)
        if key in self.xi_cache:
            return self.xi_cache[key]
        if len(a) == 0 and len(b) == 0:
            res = {(1, ()): 1}
        else:
            lead = a if len(a) else b
            t, F = self.rep_of[frozenset(lead)]
            s1, a0 = self.act(-t, a)
            s2, b0 = self.act(-t, b)
            if (a0, b0) == (a, b):
                # basis element: recursion xi(b) = h xi(d b)
                acc = {}
                for s, g in self.bd(a):
                    for kk, c in self.xi1(g, b).items():
                        self.add(acc, kk, s * c)
                sg = (-1) ** len(a)
                for s, g in self.bd(b):
                    for kk, c in self.xi1(a, g).items():
                        self.add(acc, kk, sg * s * c)
                res = self.h(acc)
            else:
                base = self.xi1(a0, b0)
                res = {}
                for kk, c in self.T2_act(t, base).items():
                    self.add(res, kk, s1 * s2 * c)
        self.xi_cache[key] = res
        return res

    # --- splice powers: keys (copy j, face); copy j>=1 has nonempty faces; (j, ()) = z in copy j-1
    def norm_add(self, D, j, f, c):
        if j >= 1 and len(f) == 0:
            for s, g in self.z():
                self.add(D, (j - 1, g), s * c)
        else:
            self.add(D, (j, f), c)

    def xir(self, a, U):
        """xi_r(a (x) U), U an element of the splice power."""
        Y = {}
        for (j, f), c in U.items():
            for (b, g), c2 in self.xi1(a, f).items():
                self.norm_add(Y, j + b - 1, g, c * c2)
        return Y

    def rho_inv(self, U):
        Y = {}
        for (j, f), c in U.items():
            s, g = self.act(-1, f)
            self.add(Y, (j, g), s * c)
        return Y

    def c(self, faces):
        """c_r(a_0 (x) ... (x) a_n), r = n+1, Koszul signs ignored (only zero-ness used)."""
        U = {(0, faces[-1]): 1}
        for a in reversed(faces[:-1]):
            U = self.xir(a, self.rho_inv(U))
        return U
