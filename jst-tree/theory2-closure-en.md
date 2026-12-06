# Theory 2 — Closing the Link to s_D(5) | From the Original v9.3.0 File
## Source: jabri-v930-ar.tex — Frozen draft, 4 December 2026

## 1. The Missing Definition — Now Received from the Original File

```
V = the inverse connected component with root 1
d(1) = 0 ,  d(x) = d(y) + 1  when x is a child of y
B_D(m) = { n ∈ V : d(n) ≤ D , m ancestor of n }   — ancestor inclusive, includes m itself
s_D(m) = |B_D(m)|
```

This is the definition of $s_D$ the audit requested. It closes the pending part.

## 2. The Link Between the Four Families and s_D(5) — Proved in the Original File

- **Lemma 3 (Validity):** Every vertex in F_a(D) is a descendant of its seed a, at forward distance $s + 2t + 1$.
- **Seeds in basin 5:** Seeds 40, 13, 37, 61 all pass through 5 (explicit ancestor paths in Appendix A), hence belong to $B_D(5)$ whenever $d(a) \le D$.
- **Hence:** Every vertex in F_a(D) belongs to $B_D(5)$.
- **Lemma 4 (Pairwise disjointness):** The four families are pairwise disjoint via oddpart: 5, 13, 37, 61 distinct.
- **Result:**
```
s_D(5) ≥ Σ L_a(D) = L_total(D)
```

## 3. What the Corrected Derivation Adds to the Original File

The original file says in Lemma 5: $L_a(D) = D^2/4 + O(D)$, hence $s_D(5) \ge D^2 - C\cdot D$.
The corrected derivation (theory2-corrected.md) strengthens this to an exact formula:

```
L_total(D) = D² - 29.5·D + 258    if D even
L_total(D) = D² - 29.5·D + 257.5  if D odd
L_total(D) ≥ D² - 29.5·D + 257.5  for all D
```

Hence $C = 29.5$ suffices in Theory 2, and the constant K is rejected.

## 4. Verification: Families Are Part of the Basin, Not the Whole Basin

| D | s_5 (from Code132-B) | L_total (exact) | Difference |
|---|---|---|---|
| 24 | 440 | 126 | 314 — families are part only |
| 32 | 2861 | 338 | 2523 |
| 36 | 7303 | 492 | 6811 |

This is expected: L_total is a lower bound, not an equality.

## 5. Updated Theory 2 Decision

| Item | Status |
|---|---|
| Definition of s_D | Proved — from the original file |
| Link of families to B_D(5) | Proved — Lemma 3 + ancestor paths |
| Pairwise disjointness | Proved — Lemma 4 |
| Exact formula for L_total | Proved — corrected derivation |
| s_D(5) ≥ D² - 29.5·D + 257.5 | **Proved** — after closing the link |
| lim s_D(40)/s_D(5) = 1 | Proved — from Theorem 1 + Theorem 2 inside V |
| V = ℕ⁺ | OPEN — not proved |

**The transition from L_total to s_D(5) is no longer OPEN. It is closed by the s_D definition from the original file + validity and disjointness lemmas.**
