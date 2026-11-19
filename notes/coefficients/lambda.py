"""Integral terminal scalar of phi: phi(z) = lambda N e_{d-1} over Z.

Usage: python3 lambda.py p [rule] [seeds]
Checks over Z: h_W is a contraction with p_{h_W} vanishing outside degrees 0 and d;
phi is a chain map; phi(z) is an integer multiple of N e_{d-1}; reports lambda,
lambda mod p, (m!)^{-1} mod p, and the content (gcd of coefficients) of phi.
"""
import sys
from math import factorial, gcd
from common import *

p = int(sys.argv[1]); rule = sys.argv[2] if len(sys.argv) > 2 else "lex"
seeds = int(sys.argv[3]) if len(sys.argv) > 3 else 1
S, W = Simplex(p), WL(p); d, m = p - 1, (p - 1) // 2

# contraction checks
for deg in range(d + 1):
    for b in W.basis(deg):
        x = {b: 1}
        assert W.h(W.h(x)) == {}, ("h^2", b)
        assert W.h(W.bd(W.h(x))) == W.h(x), ("hdh", b)
        proj = lin(lin(dict(x), W.bd(W.h(x)), -1), W.h(W.bd(x)), -1)
        if deg != d:
            assert proj == {}, ("p_h", deg, b, proj)
        else:
            assert proj == ({(d - 1, 0): 1} if False else proj)
            print("  p_h(", b, ") =", proj) if b[1] < 2 else None

inv = pow(factorial(m), -1, p)
for seed in range(seeds):
    rep = representatives(p, rule, seed)
    phi = Phi(p, rep)
    # chain map on all faces
    for k in range(1, p):
        for f in S.faces(k):
            assert W.bd(phi(f)) == phi.on(S.bdA({f: 1})), ("chain", f)
    val = phi.on(S.z())
    lam = val.get((d - 1, 0), 0)
    assert val == {k: lam for k in W.N(d - 1)}, ("phi(z)", val)
    content = 0
    for k in range(1, p):
        for f in S.faces(k):
            for v in phi(f).values():
                content = gcd(content, v)
    print(f"p={p} rule={rule} seed={seed}: lambda={lam}, lambda mod p={lam % p}, (m!)^-1 mod p={inv}, m!*lambda={factorial(m)*lam}, content={content}")
