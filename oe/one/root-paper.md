# ============================================================
# Code 35-B — Multiple Receivers
# R(v) in {Q1, Q2, G_H}
# ============================================================
import itertools
from collections import Counter, defaultdict

F = {
    0: 0, 'N1': 0, 'N2': 'N1', 'N3': 'N2',
    'Q1': 'N3', 'Q2': 'N3',
    'A1': 'Q1', 'A2': 'A1', 'B1': 'Q1',
    'C1': 'Q2', 'C2': 'C1', 'D1': 'Q2', 'D2': 'D1',
}
all_nodes = list(F.keys())
members = ['A2', 'B1', 'C2', 'D2']  # الأوراق فقط

paths = {}
for m in all_nodes:
    p = [m]; x = m
    while x != 0:
        x = F[x]; p.append(x)
    paths[m] = p

dist = {m: len(p)-1 for m, p in paths.items()}
W = Counter(dist.values())
L = 0
while W.get(L, 0) == 1:
    L += 1
nodes_by_d = defaultdict(list)
for x, d in dist.items():
    nodes_by_d[d].append(x)
N = [nodes_by_d[d][0] for d in range(L)]
N_set = set(N)

Mstar = set()
for a, b in itertools.combinations(members, 2):
    p1, p2 = paths[a], paths[b]
    pos2 = {x: i for i, x in enumerate(p2)}
    best, best_sum = None, None
    for i, x in enumerate(p1):
        if x in pos2:
            s = i + pos2[x]
            if best_sum is None or s < best_sum:
                best, best_sum = x, s
    Mstar.add(best)
    print(f"({a},{b}) -> {best}  d={dist[best]}")

V_all = set()
for p in paths.values():
    V_all.update(p)
V_out = V_all - Mstar - N_set

print(f"\nW={dict(sorted(W.items()))}  L={L}  N={N}")
print(f"M*={sorted(Mstar, key=lambda x: dist[x])}")
print(f"V_out={sorted(V_out, key=lambda x: dist[x])}\n")

for v in sorted(V_out, key=lambda x: dist[x]):
    pv = paths[v]
    first, k = None, None
    for i, x in enumerate(pv[1:], start=1):
        if x in Mstar:
            first, k = x, i
            break
    typ = "DIRECT" if k < 2 else "INDIRECT"
    S = dist[v] - k
    ok = dist[first] >= L-1
    print(f"{v} -> R={first} k={k} {typ} S={S} ok={ok}")

print("\n=== DONE Code 35-B ===")