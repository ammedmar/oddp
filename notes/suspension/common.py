"""Shared code for the suspension checks: the composite of Theorem 15 in W^vee coordinates.

Uses Model (xi_1, xi_r, c_r) and Phi (phi) from ../degeneracies.
Frobenius tuples S = (S_0, ..., S_n) of faces of Gbar (sorted tuples of exponents).
"""
import sys, os, itertools, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "degeneracies"))
from xi import Model, sort_sign
from phi import Phi


def faces(p):
    out = []
    for k in range(0, p):
        out += list(itertools.combinations(range(p), k))
    return out


def frob_tuples(p, n):
    """All Frobenius generators of L^p_[n]: proper faces with empty total intersection.
    Tuples containing Gbar are killed by pi and are omitted."""
    F = faces(p)
    for S in itertools.product(F, repeat=n + 1):
        if not set.intersection(*[set(s) for s in S]):
            yield S


def psi(M, Ph, S):
    """Image of Sigma^{-nd} S under (eq:predual-finite-stage), as a dict
    {(Q, g): c} meaning sum c * rho^g e_Q^vee in What^vee (Q >= -d)."""
    p, d = M.p, M.d
    m = d // 2
    mf = math.factorial(m) % p
    n = len(S) - 1
    r = n + 1
    sign = (-1) ** (n * (n - 1) // 2)          # kappa_n
    U = M.c(S)
    out = {}
    for (j, f), c in U.items():
        for (k, g), c2 in Ph.phi(f).items():
            if k == -1:
                # bottom copy of k in block r-1 from degree 0: eta = N * (copy of e_{d-1} in block r)
                q = r * d
                w = pow(mf, r - 1, p)
                for h in range(p):
                    M.add(out, (q - d, (h - (q + 1) // 2) % p), sign * c * c2 * w)
            else:
                b = r - 1 - j                    # block counted from degree 0
                q = b * d + (d - 1 - k)          # Lemma 6: degree -q generator
                w = pow(mf, b, p)
                M.add(out, (q - d, (g - (q + 1) // 2) % p), sign * c * c2 * w)
    return out


def shift(M, X, dq, dg, scal=1):
    Y = {}
    for (Q, g), c in X.items():
        M.add(Y, (Q + dq, (g + dg) % M.p), scal * c)
    return Y
