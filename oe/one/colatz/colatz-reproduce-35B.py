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
