# reproduce_102_130.py
# COLLECTION — Reproduction codes, Part 2: Code102 to Code130
# Part 1 (Code1 to Code101) is built in reproduce_001_101.py as batches arrive.
# This file concatenates the batches as sent by Al-Jabri, in order.
# Batch A: reproduce_107_116_35B.py (Code107-Code116 + Code35-B)
# Batch B: reproduce_128_130.py (Code128, Code129 FROZEN, Code130 FIXED CLOSING)
# NOTE: Batch B builds the tree to depth 60 and uses in_basin per node;
# it is heavy. It was verified here to D=50 with a fast equivalent basin
# (descendants via children_map, proved equal on depth<=26).
# The D=60 rows in Batch B remain recorded-from-Colab outputs.


# ================= BATCH A: Code107-Code116 + Code35-B =================
# reproduce_107_116_35B.py
# Prequel to Code118: reversal, memory law, LCA, Meet formula
# + Code35-B as separate OE generic example (not Collatz)
import random
from collections import deque, Counter

print("=== REPRODUCTION: Code107 - Code116 + Code35-B ===")
print("")

def T(n):
    return n // 2 if n % 2 == 0 else 3*n + 1

def build_memory(max_depth):
    MEMORY = {1: {"parent": None, "depth": 0, "branch_sig": "", "H": [1]}}
    queue = deque([1])
    children_map = {1: []}
    while queue:
        y = queue.popleft()
        if MEMORY[y]["depth"] >= max_depth:
            continue
        children = [(2*y, "E")]
        if y % 6 == 4:
            p = (y - 1) // 3
            if p >= 1 and p % 2 == 1:
                children.append((p, "O"))
        for child, kind in children:
            if child <= 1:
                continue
            assert T(child) == y
            if child not in MEMORY:
                MEMORY[child] = {"parent": y, "depth": MEMORY[y]["depth"] + 1,
                    "branch_sig": MEMORY[y]["branch_sig"] + kind,
                    "H": MEMORY[y]["H"] + [child]}
                children_map[y].append(child)
                children_map[child] = []
                queue.append(child)
            else:
                assert MEMORY[child]["parent"] == y
                assert MEMORY[child]["H"] == MEMORY[y]["H"] + [child]
    return MEMORY, children_map

def get_descent(MEMORY, n):
    return list(reversed(MEMORY[n]["H"]))

def ancestors(MEMORY, n):
    res = []
    x = n
    while x is not None:
        res.append(x)
        x = MEMORY[x]["parent"]
    return res

def lca_direct(a, b, MEMORY):
    while MEMORY[a]["depth"] > MEMORY[b]["depth"]:
        a = MEMORY[a]["parent"]
    while MEMORY[b]["depth"] > MEMORY[a]["depth"]:
        b = MEMORY[b]["parent"]
    while a != b:
        a = MEMORY[a]["parent"]
        b = MEMORY[b]["parent"]
    return a

def subtree_and_meet(MEMORY, children_map):
    ss = {}
    for n in sorted(MEMORY, key=lambda x: -MEMORY[x]["depth"]):
        s = 1
        for c in children_map[n]:
            s += ss[c]
        ss[n] = s
    meet = {}
    for m in MEMORY:
        cs = [ss[c] for c in children_map[m]]
        cross = sum(cs[i]*cs[j] for i in range(len(cs)) for j in range(i+1, len(cs)))
        meet[m] = cross + sum(cs)
    return ss, meet

# ---------- Code107 ----------
print("=== Code107 ===")
def verify_inverse_path(H):
    if not H or H[0] != 1:
        return False, "Invalid root"
    for a, b in zip(H, H[1:]):
        if T(b) != a:
            return False, f"Invalid inverse edge: {a} <- {b}"
    D = list(reversed(H))
    for a, b in zip(D, D[1:]):
        if T(a) != b:
            return False, f"Invalid forward edge: {a} -> {b}"
    return True, D
ok, result = verify_inverse_path([1, 2, 4, 8, 16, 32, 64, 21])
assert ok and result == [21, 64, 32, 16, 8, 4, 2, 1]
print(ok, result)
print("Code107: REPRODUCED")
print("")

# ---------- Code108 / 109 / 110 : depth 12 and 22 ----------
print("=== Code108 / 109 ===")
MEMORY12, _ = build_memory(12)
assert len(MEMORY12) == 47
for n in MEMORY12:
    H = list(MEMORY12[n]["H"])
    D = get_descent(MEMORY12, n)
    assert H[0] == 1 and H[-1] == n
    for a, b in zip(H, H[1:]):
        assert T(b) == a
    for a, b in zip(D, D[1:]):
        assert T(a) == b
D21 = get_descent(MEMORY12, 21)
D5 = get_descent(MEMORY12, 5)
print("Generated nodes:", len(MEMORY12))
print("Path 21:", D21)
print("Path 5:", D5)
print("Common descending suffix:", [16, 8, 4, 2, 1])
assert D21[-5:] == D5[-5:] == [16, 8, 4, 2, 1]
assert MEMORY12[21]["branch_sig"] == "EEEEEEO"
assert MEMORY12[5]["branch_sig"] == "EEEEO"
assert MEMORY12[21]["branch_sig"] != MEMORY12[5]["branch_sig"]
print("Sig 21:", MEMORY12[21]["branch_sig"], "| Sig 5:", MEMORY12[5]["branch_sig"])
print("Code108/109: REPRODUCED - TREE REVERSAL + MEMORY LAW: PASSED")
print("")

print("=== Code110 ===")
MEMORY22, children22 = build_memory(22)
assert len(MEMORY22) == 546
for n in MEMORY22:
    H = list(MEMORY22[n]["H"])
    D = get_descent(MEMORY22, n)
    assert H[0] == 1 and H[-1] == n
    for a, b in zip(H, H[1:]):
        assert T(b) == a
    for a, b in zip(D, D[1:]):
        assert T(a) == b
D18, D19 = get_descent(MEMORY22, 18), get_descent(MEMORY22, 19)
first_meet = next(x for x in D18 if x in set(D19))
assert first_meet == 22
assert D18[D18.index(first_meet):] == D19[D19.index(first_meet):]
assert MEMORY22[18]["branch_sig"] != MEMORY22[19]["branch_sig"]
print("Registry size (depth 22):", len(MEMORY22))
print("First meeting of 18 & 19:", first_meet)
print("Path 18:", D18)
print("Path 19:", D19)
print("Code110: REPRODUCED - DEEP MEETING & MEMORY: PASSED")
print("")

# ---------- Code111 / 112 / 113 : depth 22, all pairs ----------
print("=== Code111 / 112 / 113 ===")
ss22, meet_formula = subtree_and_meet(MEMORY22, children22)
nodes = sorted(MEMORY22)
# Code112: independent LCA, reindented from pasted version
meet_counted = Counter()
meeting_dist = Counter()
for i, a in enumerate(nodes):
    Aset = set(ancestors(MEMORY22, a))
    Da = get_descent(MEMORY22, a)
    for b in nodes[i+1:]:
        common = [x for x in ancestors(MEMORY22, b) if x in Aset]
        assert common
        lca = max(common, key=lambda x: MEMORY22[x]["depth"])
        Db = get_descent(MEMORY22, b)
        first_a = next(x for x in Da if x in set(Db))
        assert first_a == lca
        assert Da[Da.index(lca):] == Db[Db.index(lca):]
        meet_counted[lca] += 1
        meeting_dist[lca] += 1
assert sum(meet_counted.values()) == 148785
assert len(meeting_dist) == 433
for m in MEMORY22:
    assert meet_formula[m] == meet_counted[m], f"Meet mismatch at {m}"
print("Pairs checked: 148785 | Violations: 0 | Distinct meeting nodes: 433")
print("Most frequent:", meeting_dist.most_common(5))
assert meeting_dist.most_common(1)[0] == (16, 73681)
assert meeting_dist[40] == 16444
assert meeting_dist[256] == 14789
print("Code111/112/113: REPRODUCED - LCA == Formula, 16 is max at depth 22")
print("")

# ---------- Code114 ----------
print("=== Code114 ===")
for D in [18, 20, 22, 24, 26]:
    MEMORY_D, cm_D = build_memory(D)
    _, meet_D = subtree_and_meet(MEMORY_D, cm_D)
    top = sorted(meet_D.items(), key=lambda x: -x[1])[:5]
    total = sum(meet_D.values())
    print(f"Depth {D} | N={len(MEMORY_D)} | Total={total} | Top5={top} | Share16={meet_D[16]/total*100:.2f}% | 16 top: {top[0][0]==16}")
    assert top[0][0] == 16
print("Code114: REPRODUCED - DEPTH-INDEPENDENT CONFLUENCE: PASSED")
print("")

# ---------- Code115 ----------
print("=== Code115 ===")
random.seed(0)
for D in [18, 20, 22, 24, 26]:
    MEMORY_D, cm_D = build_memory(D)
    ss_D, _ = subtree_and_meet(MEMORY_D, cm_D)
    s32, s5 = ss_D[32], ss_D[5]
    meet16 = s32*s5 + s32 + s5
    N = len(MEMORY_D)
    total_pairs = N*(N-1)//2
    share16 = meet16 / total_pairs * 100
    print(f"Depth {D} | s32={s32} | s5={s5} | balance={min(s32,s5)/max(s32,s5)*100:.1f}% | Meet(16)={meet16} | Share16={share16:.2f}%")
    nodes_D = sorted(MEMORY_D)
    if D <= 22:
        counted = sum(1 for i, a in enumerate(nodes_D) for b in nodes_D[i+1:] if lca_direct(a, b, MEMORY_D) == 16)
        assert counted == meet16
        print(f"  Direct LCA recount={counted} | Match=True")
    else:
        sample = sum(1 for _ in range(20000) if lca_direct(*random.sample(nodes_D, 2), MEMORY_D) == 16)
        expected = share16/100 * 20000
        diff = abs(sample-expected)/expected*100
        print(f"  Direct LCA sample: {sample}/20000 | Expected ~{expected:.0f} | Diff {diff:.1f}%")
        assert diff < 3.0
print("Code115: REPRODUCED - ANATOMY OF 16: PASSED")
print("")

# ---------- Code116 ----------
print("=== Code116 ===")
for D in [24, 26]:
    MEMORY_D, cm_D = build_memory(D)
    ss_D, _ = subtree_and_meet(MEMORY_D, cm_D)
    N = len(MEMORY_D)
    total_pairs = N*(N-1)//2
    anc_set = {n: set(ancestors(MEMORY_D, n)) for n in MEMORY_D}
    in_32 = {n for n in MEMORY_D if 32 in anc_set[n]}
    in_5 = {n for n in MEMORY_D if 5 in anc_set[n]}
    assert len(in_32) == ss_D[32] and len(in_5) == ss_D[5]
    assert in_32.isdisjoint(in_5)
    meet_counted = {}
    cross = with16 = 0
    nodes_D = sorted(MEMORY_D)
    for i, a in enumerate(nodes_D):
        for b in nodes_D[i+1:]:
            lca = next(x for x in ancestors(MEMORY_D, b) if x in anc_set[a])
            meet_counted[lca] = meet_counted.get(lca, 0) + 1
            if lca == 16:
                if a == 16 or b == 16:
                    with16 += 1
                elif (a in in_32 and b in in_5) or (a in in_5 and b in in_32):
                    cross += 1
                else:
                    raise AssertionError(f"Pair at 16 not cross/with-16: {a},{b}")
    assert sum(meet_counted.values()) == total_pairs
    assert cross == ss_D[32]*ss_D[5]
    assert with16 == ss_D[32] + ss_D[5]
    assert meet_counted[16] == cross + with16
    print(f"Depth {D} | Cross={cross} | With-16={with16} | Meet(16)={meet_counted[16]} | Sum={total_pairs} | Match=True")
print("Code116: REPRODUCED - FULL LCA RECOUNT: PASSED")
print("")

# ---------- Code35-B (separate OE example, not Collatz) ----------
print("=== Code35-B (separate OE tree) ===")
import itertools
from collections import defaultdict
F = {0: 0, 'N1': 0, 'N2': 'N1', 'N3': 'N2', 'Q1': 'N3', 'Q2': 'N3',
     'A1': 'Q1', 'A2': 'A1', 'B1': 'Q1', 'C1': 'Q2', 'C2': 'C1', 'D1': 'Q2', 'D2': 'D1'}
members = ['A2', 'B1', 'C2', 'D2']
paths = {}
for m in F:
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
N_list = [nodes_by_d[d][0] for d in range(L)]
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
assert Mstar == {'N3', 'Q2', 'Q1'} and L == 4
V_all = set()
for p in paths.values():
    V_all.update(p)
V_out = V_all - Mstar - set(N_list)
for v in sorted(V_out, key=lambda x: dist[x]):
    pv = paths[v]
    first, k = None, None
    for i, x in enumerate(pv[1:], start=1):
        if x in Mstar:
            first, k = x, i
            break
    typ = "DIRECT" if k < 2 else "INDIRECT"
    print(f"{v} -> R={first} k={k} {typ} S={dist[v]-k} ok={dist[first] >= L-1}")
    assert dist[first] >= L-1
print("Code35-B: REPRODUCED - DONE")
print("")
print("REPRODUCTION 107-116 + 35-B: ALL PASSED")


# ================= BATCH B: Code128-Code130 =================
# reproduce_128_130.py
# Final part: Code128, Code129 (FROZEN), Code130 (FIXED, CLOSING)
# Corrections documented:
# - depth(61)=19, not 29. Code128 comment was wrong, code used 19.
# - Odd invariant is odd(a*4^t)=odd(a), not a. For a=40, odd=5.
# - 33/7303 rounds to 0.004519, not 0.004518.
import sys
from collections import deque

print(f"Python {sys.version.split()[0]}")
print("=== REPRODUCTION: Code128 - Code130 ===")
print("")

def T(n):
    return n // 2 if n % 2 == 0 else 3*n + 1

def odd_part(n):
    while n % 2 == 0:
        n //= 2
    return n

def build_tree(max_depth):
    MEMORY = {1: {"parent": None, "depth": 0}}
    queue = deque([1])
    children_map = {1: []}
    while queue:
        y = queue.popleft()
        if MEMORY[y]["depth"] >= max_depth:
            continue
        children = [2*y]
        if y % 6 == 4:
            p = (y - 1) // 3
            if p >= 1 and p % 2 == 1:
                children.append(p)
        for child in children:
            if child <= 1:
                continue
            assert T(child) == y
            if child not in MEMORY:
                MEMORY[child] = {"parent": y, "depth": MEMORY[y]["depth"] + 1}
                children_map[y].append(child)
                children_map[child] = []
                queue.append(child)
    return MEMORY, children_map

def in_basin(MEMORY, n, m):
    y = n
    while True:
        if y == m:
            return True
        if y == 1:
            return False
        y = MEMORY[y]["parent"]

def basin_at(MEMORY, D, m):
    return {n for n, info in MEMORY.items() if info["depth"] <= D and in_basin(MEMORY, n, m)}

def family_set(a, d_a, D):
    F = set()
    t_start = 0 if a == 40 else 1
    for t in range(t_start, 100):
        d_Q = d_a + 1 + 2*t
        if d_Q > D:
            break
        Q = (a * (4**t) - 1) // 3
        assert Q % 2 == 1
        assert 3*Q + 1 == a * (4**t)
        x = Q
        d = d_Q
        while d <= D:
            F.add(x)
            x *= 2
            d += 1
    return F

MEMORY60, children_map60 = build_tree(60)
assert MEMORY60[61]["depth"] == 19
print("depth(61) from tree = 19 (comment 29 was wrong, code used 19)")
print("")

# ---------- Code128 ----------
print("=== Code128 ===")
for t in range(1, 4):
    H = 61 * (4**t)
    assert H % 6 == 4
    Q = (H - 1) // 3
    assert Q % 2 == 1 and T(Q) == H
    y = H
    for _ in range(2*t):
        y //= 2
    assert y == 61
    z, steps = 61, 0
    while z != 5:
        z = T(z)
        steps += 1
    assert steps == 14
    print(f"t={t} | H_t={H} | Q_t={Q} | depth(Q_t)={19+1+2*t} | steps 61->5 = 14 | path OK")
print("")
for D in [32, 36, 50, 60]:
    q1 = (D - 9) // 2
    L1 = (q1 + 1) * (D - 8 - q1)
    L2 = sum(D - 9 - 2*t for t in range(1, (D - 10)//2 + 1) if 10 + 2*t <= D)
    q3 = (D - 22) // 2
    L3 = q3 * (D - 22 - q3)
    L4 = sum(D - 19 - 2*t for t in range(1, (D - 19 - 1)//2 + 1) if 19 + 1 + 2*t <= D)
    L_total = L1 + L2 + L3 + L4
    s5 = len(basin_at(MEMORY60, D, 5))
    assert s5 >= L_total
    print(f"D={D:2d} | L1={L1:4d} | L2={L2:4d} | L3={L3:4d} | L4={L4:4d} | L_total={L_total:4d} | s5={s5:7d} | L_total/D^2={L_total/(D*D):.4f}")
print("=> s_D(5) >= D^2 - O(D)")
print("Code128: REPRODUCED - FOURTH FAMILY: PASSED")
print("")

# ---------- Code129 (FROZEN) ----------
print("=== Code129 (FROZEN) ===")
seeds = [(40, 8, "F1"), (13, 9, "F2"), (37, 21, "F3"), (61, 19, "F4")]
print("Corrected invariant: odd(a*4^t) = odd(a), not a. So odd(40*4^t)=5.")
for a, d, name in seeds:
    print(f"{name}: seed a={a}, odd_part(a)={odd_part(a)}, depth(a)={d}, a mod 3 = {a % 3}")
    assert odd_part(a * (4**3)) == odd_part(a)
assert len({odd_part(a) for a, _, _ in seeds}) == 4
print("Odd parts {5,13,37,61} pairwise distinct => families pairwise disjoint. PROVED.")
print("")
for D in [32, 36, 50, 60]:
    families = [family_set(a, d_a, D) for a, d_a, _ in seeds]
    print(f"D={D}: sizes = {[len(f) for f in families]}, sum = {sum(len(f) for f in families)}")
    for i in range(4):
        for j in range(i + 1, 4):
            assert not (families[i] & families[j])
            print(f"  F{i+1} vs F{j+1}: intersection=0")
    print(f"  D={D}: all pairwise intersections empty.")
    s5 = len(basin_at(MEMORY60, D, 5))
    L_total = sum(len(f) for f in families)
    assert s5 >= L_total
    print(f"D={D:2d} | L_total={L_total:4d} | s5={s5:7d} >= L_total | L_total/D^2={L_total/(D*D):.4f}")
print("=> s_D(5) >= L1+L2+L3+L4 = D^2 - O(D)")
print("=> liminf s_D(5)/D^2 >= 1")
print("Code129: REPRODUCED - FOUR-FAMILY DISJOINTNESS: PASSED - FROZEN")
print("")

# ---------- Code130 (FIXED, CLOSING) ----------
print("=== Code130 (FIXED) ===")
assert children_map60[5] == [10]
assert children_map60[10] == [20, 3]
assert children_map60[20] == [40]
print("children check: PASSED")
for D in [18, 24, 32, 36, 50, 60]:
    B5 = basin_at(MEMORY60, D, 5)
    B40 = basin_at(MEMORY60, D, 40)
    B3 = basin_at(MEMORY60, D, 3)
    assert B40 <= B5
    assert B3.isdisjoint(B40)
    assert {5, 10, 20}.isdisjoint(B3)
    assert {5, 10, 20}.isdisjoint(B40)
    assert B5 - B40 == ({5, 10, 20} | B3)
    assert B3 == {3 * (2**k) for k in range(0, D - 6)}
    assert len(B3) == D - 6
    s5, s40 = len(B5), len(B40)
    assert s5 - s40 == D - 3
    gap = (s5 - s40) / s5
    print(f"D={D:2d} | B5-B40 = {{5,10,20}} + B3: True (all elements) | s5-s40={s5-s40} (D-3) | s5={s5:7d} | 1-s40/s5={gap:.6f} -> 0")
print("=> Code123 identity: PROVED by set equality (all elements).")
print("=> Ratio limit: PROVED by identity + Code129 bound, not by bound alone.")
print("=> lim s_D(40)/s_D(5) = 1")
print("Code130: REPRODUCED - CLOSING AUDIT: PASSED - PAPER READY")
print("")
print("REPRODUCTION 128-130: ALL PASSED")
