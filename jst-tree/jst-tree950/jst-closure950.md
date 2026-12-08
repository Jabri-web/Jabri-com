# JST — Closing Statement
## Version v9.5.0 + JST-43.1 — Final Closure

**Date:** 7 December 2026
**Author:** Eng. Abdulla Mohammed Nasser Al-Jabri
**File:** `jst-50rproduct-v950.py` — ALL PASSED

---

## What Was Proved

| # | Result | Status |
|---|--------|--------|
| 1 | M1 — Predecessor Characterisation: \|P_full(n)\| = 2 ⟺ n ≡ 4 (mod 6) | PROVED |
| 2 | M2 — Branching Bound: \|L_d\| ≤ 2^d | PROVED |
| 3 | M4 — Height Equals Depth: h(v) = d on the basin B₁ | PROVED |
| 4 | JST Lemma 1 — Mirror Identity: g(f(x)) = x, f(g(y)) = y on the controlled domain | PROVED |
| 5 | JST Lemma 2 — Exact Coverage: ⋃_{d≥0} L_d = B₁ | PROVED |
| 6 | Separation Theorem: 𝒯_cut = ℕ⁺ ⟺ Collatz ⟺ ∃h total | PROVED as Equivalence |
| 7 | JST-43.1 — Theorem 0: T^j(2^k v) = 2^{k−j} v for 0 ≤ j ≤ k | PROVED |
| 8 | JST-43.1 — Theorem 1: h(r) = ∞ for all r ∈ ℕ⁺ | PROVED |
| 9 | JST-43.1 — Theorem 2: τ_r(2^k v) = k + τ_r(v) for odd r | PROVED |
| 10 | JST-43.1 — Theorem 3: General min Formula for even r | PROVED |
| 11 | JST-43.1 — Exception Criterion: τ_r(2^k v) ≠ k + τ_r(v) ⟺ ∃a : r = 2^a v | PROVED |
| 12 | JST-45 — Dyadic Membership Transfer: 2^k v ∈ B(r) ⟺ ∃a : r = 2^a v ∨ v ∈ B(r) | PROVED |
| 13 | JST-46 — General Ancestor Transfer: u ∈ B(r) ⟺ J_r(u,v) ≠ ∅ ∨ v ∈ B(r) | PROVED |
| 14 | JST-47 — Ancestor Convergence Lemma: P₁[i₁:] = P₂[i₂:] | PROVED |
| 15 | JST-48 — Fiber Partition: A(v) \ {v} = ⊔ M_x | PROVED |
| 16 | JST-49 — Laminar Family: B(r₁) ⊆ B(r₂) ∨ B(r₂) ⊆ B(r₁) ∨ B(r₁) ∩ B(r₂) = ∅ | PROVED |
| 17 | JST-50 — Union Characterisation, Corrected Difference, ∅ vs 0 | PROVED |

---

## What Was Rejected

| Result | Status |
|--------|--------|
| τ_r(2^k v) = k + τ_r(v) for **all** r | **FALSE** — rejected by counterexample (r=2, v=1, k=1) |
| Q(d) = N₀ · \|L_d\| · η^d (old physical model) | **REJECTED** — violates photon conservation |

---

## What Remains Open

| # | Open Question |
|---|---------------|
| 1 | Closed formula for τ_r(v) for arbitrary v without computing its path |
| 2 | ⋃_{d≥0} L_d = ℕ⁺ (basin completeness) |
| 3 | ∀n ∃k : T^k(n) = 1 (Collatz conjecture) |
| 4 | ∃h : ℕ⁺ → ℕ total |
| 5 | Uniqueness of the cycle 1 → 4 → 2 → 1 |
| 6 | Completeness of general basins B(r) = ℕ⁺ |

---

## What Was Suspended

| Result | Status |
|--------|--------|
| M3 — Level Monotonicity: \|L_{d+1}\| ≥ \|L_d\| | **SUSPENDED** — pending logical dependency order: h → M4 → φ → injectivity → M3 |

---

## Reproduction Status
