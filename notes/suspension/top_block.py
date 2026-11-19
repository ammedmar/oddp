"""Top-block lemma: the component of c_r(a_0 (x) ... (x) a_{r-1}) in the top copy r-1 is a combination
of faces contained in a_0 cap ... cap a_{r-1} (any tuple, r >= 2).  Hence, on the ordinary predual
(empty intersection), c_r kappa misses the top copy, and Psi has no component e_Q^vee with Q < 0.
Usage: python3 top_block.py p nmax seed"""
import sys, itertools
from common import Model, Phi, faces, frob_tuples, psi

def run(p, nmax, seed):
    M = Model(p, seed); Ph = Phi(M); F = faces(p)
    bad = tot = hit = 0
    for n in range(1, nmax + 1):
        for S in itertools.product(F, repeat=n + 1):
            tot += 1
            inter = set.intersection(*[set(s) for s in S])
            for (j, f), c in M.c(S).items():
                if j == n:
                    hit += 1
                    if not set(f) <= inter: bad += 1
    neg = sum(any(Q < 0 for (Q, g) in psi(M, Ph, S)) for n in range(nmax + 1) for S in frob_tuples(p, n))
    print(f"p={p} n<={nmax} seed={seed}: tuples {tot}, top-copy terms {hit}, violations {bad}; "
          f"ordinary generators with a component Q<0: {neg}")

if __name__ == "__main__":
    run(*[int(x) for x in sys.argv[1:]])
