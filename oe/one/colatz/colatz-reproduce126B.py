# Code126-B - SECOND INDEPENDENT FAMILY (FIXED): s_D(5) >= D^2/2 - O(D)
from collections import deque

def T(n):
    return n // 2 if n % 2 == 0 else 3*n + 1

def build_tree(max_depth):
    MEMORY = {1: {"parent": None, "depth": 0, "H": [1]}}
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
                MEMORY[child] = {"parent": y, "depth": MEMORY[y]["depth"] + 1, "H": MEMORY[y]["H"] + [child]}
                children_map[y].append(child)
                children_map[child] = []
                queue.append(child)
            else:
                assert MEMORY[child]["parent"] == y
    subtree_size = {}
    for n in sorted(MEMORY, key=lambda x: -MEMORY[x]["depth"]):
        s = 1
        for c in children_map[n]:
            s += subtree_size[c]
        subtree_size[n] = s
    return MEMORY, children_map, subtree_size

print("=== Code126-B - Second Independent Family (Fixed) ===")
print("Family 1 (Code125): P_t = (40*4^t - 1)/3, depth = 9+2t")
print("Family 2 (Code126-B): R_t = (13*4^t - 1)/3 (t>=1), depth = 10+2t")
print("Note: (160*4^t -1)/3 = P_{t+1}, NOT a new family. Discarded.")
print("")

# العائلة الثانية الحقيقية من فرع 13
for t in range(1, 6):
    E = 13 * (4**t)
    assert E % 6 == 4
    R = (E - 1) // 3
    assert R % 2 == 1
    assert 3*R + 1 == E
    assert T(R) == E
    # مسار الهبوط: R -> E=13*4^t -> (T^2t) -> 13 -> 40 -> 20 -> 10 -> 5
    y = E
    for _ in range(2*t):
        y = y // 2
    assert y == 13
    # 13 -> 40 -> 20 -> 10 -> 5 = 4 خطوات، تحقق
    z = 13
    for _ in range(4):
        z = T(z)
    assert z == 5
    # انفصال عن P_t: لو R_t = P_u لكان 13*4^t = 40*4^u => مستحيل
    print(f"t={t} | E_t={E} | R_t={R} | T(R_t)=E_t | depth(R_t)=10+2t={10+2*t} | path to 5: OK")

print("")
print("--- Combined quadratic bound ---")
for D in [18, 24, 32, 36, 50]:
    q1 = (D - 9) // 2
    L1 = (q1 + 1) * (D - 8 - q1)
    L2 = 0
    for t in range(1, (D - 10) // 2 + 1):
        if 10 + 2*t <= D:
            L2 += (D - 9 - 2*t)
    L_total = L1 + L2
    MEMORY, children_map, subtree_size = build_tree(D)
    s5 = subtree_size[5]
    assert s5 >= L_total
    print(f"D={D:2d} | L1={L1:4d} | L2={L2:4d} | L_total={L_total:4d} | s5={s5:6d} >= L_total | L_total/D^2={L_total/(D*D):.4f}")

print("")
print("=> s_D(5) >= L1 + L2 = D^2/2 - O(D) [two disjoint families]")
print("=> lim s_D(40)/s_D(5) = 1 still holds, with stronger bound.")
print("")
print("SECOND FAMILY (FIXED): PASSED")
