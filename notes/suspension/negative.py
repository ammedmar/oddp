"""Which mu(e_Q) are nonzero on Delta^n, and the terms of mu(e_Q) on Delta^n (original coordinates).
mu(e_Q) on [0..n] is sum_x <Psi(x), e_Q> x, over p-tuples x of nonempty faces of Delta^n
(x = tau_1 (x) ... (x) tau_p), with <rho^g e_Q^vee, e_Q> = [g = 0]; signs up to one global sign per n.
Usage: python3 negative.py p nmax seed [Q n]   (with Q n: list the terms of mu(e_Q) on Delta^n)"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "degeneracies"))
import itertools, collections
from common import Model, Phi, psi
from degen import nonempty_faces, to_frob, eps_table

def run(p, nmax, seed, Q=None, nQ=None):
    M = Model(p, seed); Ph = Phi(M)
    if Q is None:
        for n in range(nmax + 1):
            cnt = collections.Counter()
            for x in itertools.product(nonempty_faces(n), repeat=p):
                S = to_frob(x, n, p)
                if any(len(f) == p for f in S): continue
                for (q, g), c in psi(M, Ph, S).items():
                    if g == 0: cnt[q] += 1
            print(f"p={p} n={n}: number of terms of mu(e_Q) on Delta^n:", dict(sorted(cnt.items())))
    else:
        eps = eps_table(nQ, p)[0]
        for x in itertools.product(nonempty_faces(nQ), repeat=p):
            S = to_frob(x, nQ, p)
            if any(len(f) == p for f in S): continue
            c = psi(M, Ph, S).get((Q, 0), 0)
            if c: print("   ", (int(eps[x]) * c) % p, x)

if __name__ == "__main__":
    a = [int(v) for v in sys.argv[1:]]
    run(*a)
