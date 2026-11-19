"""Check the identities of the note, section 3:
  xi_1(empty (x) y) = y = xi_1(y (x) empty) in the first block,
  c_{r+1}(empty (x) x) = beta rho^{-1} c_r(x),  c_{r+1}(x (x) empty) = beta c_r(x),
and, for the whole composite Psi of Theorem 15 (in What^vee coordinates),
  Psi(L x) = m! rho^{-1} B Psi(x),   Psi(R x) = m! B Psi(x),
with L x = (-1)^n (empty, x), R x = (-1)^n (x, empty), B(e_q^vee) = rho^{-m} e_{q+d}^vee.
Usage: python3 check_insertion.py p nmax seed [phiseed]"""
import sys, math
from common import Model, Phi, faces, frob_tuples, psi, shift

def run(p, nmax, seed, phiseed=None):
    M = Model(p, seed); Ph = Phi(M, phiseed)
    d = p - 1; m = d // 2; mf = math.factorial(m) % p
    bad_xi = sum(M.xi1((), f) != {(1, f): 1} or M.xi1(f, ()) != {(1, f): 1} for f in faces(p))
    bad = {"cL": 0, "cR": 0, "PsiL": 0, "PsiR": 0}
    tot = 0; nonzero = 0
    for n in range(nmax + 1):
        for S in frob_tuples(p, n):
            tot += 1
            U = M.c(S)
            if M.c(((),) + S) != M.rho_inv(U): bad["cL"] += 1
            if M.c(S + ((),)) != U: bad["cR"] += 1
            P = psi(M, Ph, S)
            nonzero += bool(P)
            BP = shift(M, P, d, -m, mf)
            sL = shift(M, psi(M, Ph, ((),) + S), 0, 0, (-1) ** n)
            sR = shift(M, psi(M, Ph, S + ((),)), 0, 0, (-1) ** n)
            if sL != shift(M, BP, 0, -1): bad["PsiL"] += 1
            if sR != BP: bad["PsiR"] += 1
    print(f"p={p} n<={nmax} seed={seed} phiseed={phiseed}: xi_1 unit failures {bad_xi}; "
          f"generators {tot} (Psi != 0 on {nonzero}); failures {bad}")

if __name__ == "__main__":
    a = [int(x) for x in sys.argv[1:]]
    run(a[0], a[1], a[2], a[3] if len(a) > 3 else None)
