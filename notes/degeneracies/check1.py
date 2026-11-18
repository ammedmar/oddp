import itertools, sys
from xi import Model

def faces(p, proper=True):
    out = []
    for k in range(0, p + (0 if proper else 1)):
        out += list(itertools.combinations(range(p), k))
    return out

def tensor_bd(M, a, b):
    res = []
    for s, g in M.bd(a):
        res.append((s, g, b))
    for s, g in M.bd(b):
        res.append(((-1) ** len(a) * s, a, g))
    return res

def check_chain(M):
    F = faces(M.p)
    bad = 0
    for a in F:
        for b in F:
            lhs = M.T2_bd(M.xi1(a, b))
            rhs = {}
            for s, g, h_ in tensor_bd(M, a, b):
                for k, c in M.xi1(g, h_).items():
                    M.add(rhs, k, s * c)
            if lhs != rhs:
                bad += 1
    return bad

if __name__ == "__main__":
    for p in [3, 5, 7]:
        for seed in range(3):
            M = Model(p, seed)
            print(p, seed, "chain-map failures:", check_chain(M))
