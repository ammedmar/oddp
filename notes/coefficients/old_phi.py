"""Compare the old Phi (old/sec/7pertominimal.tex, Prop. 7.1, at commit 8bbd782) with psi.

Hypothesis: under the reflection k -> -k of vertices (which conjugates rho to rho^{-1}),
Phi = (m!)^{-1} u_j psi in each degree j, for a unit u_j = +-rho^k of R.
Old W indexing e_q is new e_{q-1}.  Computed mod p.  Usage: python3 old_phi.py p
"""
import sys
from math import factorial
sys.argv = [sys.argv[0], sys.argv[1]]
src = open('psi.py').read().split("rep = representatives")[0]
exec(src)
r = p; mt = m; inv = pow(factorial(m), -1, p)

def phi_e(a, b):
    return [a + 2 * i for i in range(1, (b - a) // 2 + 1)] if (b - a) % 2 == 0 else []
def phi_o(a, b):
    return [a + 2 * i + 1 for i in range(1, (b - a - 1) // 2 + 1)] if (b - a) % 2 == 1 else []
def varphi(q):
    return 1 if q == r - 1 else (r - q - 1) // 2

def old(A):  # A sorted tuple, q = len(A) >= 1; returns dict g -> coeff (mod p) of rho^g e_q(old)
    q = len(A); ab = list(A) + [A[0] + r]
    ev = [j for j in range(q) if (ab[j + 1] - ab[j]) % 2 == 0]
    out = {}
    c = factorial(varphi(q)) * inv
    if q % 2 == 0:
        if len(ev) == 1:
            j = ev[0]
            for g in phi_e(ab[j], ab[j + 1]):
                out[g % r] = (out.get(g % r, 0) + (-1) ** (j + 1) * c) % p
    else:
        if len(ev) == 0:
            for j in range(q):
                for g in phi_o(ab[j], ab[j + 1]):
                    out[g % r] = (out.get(g % r, 0) + c) % p
    return {g: v for g, v in out.items() if v}

ok = True
for j in range(1, d + 1):
    units = set()
    for A in S.faces(j):
        s, B = S.act(0, [(-a) % r for a in A])  # reflected face, with sign of sorting
        P = {(-g) % r: (s * v * inv) % p for (q, g), v in psi(B).items()}  # conjugate rho -> rho^{-1}
        O = old(A)
        cand = set()
        for sg in (1, -1):
            for k in range(r):
                if {(g + k) % r: (sg * v) % p for g, v in P.items()} == O:
                    cand.add((sg, k))
        units = cand if not units and A == S.faces(j)[0] else units & cand
    print(f"p={p} degree {j}: units u_j = (sign, rho-exponent) consistent with all faces: {sorted(units)}")
    ok &= bool(units)
print("old Phi = (m!)^{-1} u_j (reflected psi) in every degree:", ok)
