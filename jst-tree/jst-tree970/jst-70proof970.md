# jst-70proof970.md
# JST-70 — Proof Ledger and Audit Record
# Version: 970 (Release 70)
# Author: Eng. Abdulla Mohammed Nasser Al-Jabri
# Date: 9 December 2026
# Status: PART 4 MATHEMATICAL RESULTS FROZEN — DOCUMENTATION AUDIT REQUIRED
# Domain: V_test = {u ∈ ℕ⁺ : τ(u) finite}, layers via τ
# Companion files: jst-70lemma970.md, jst-70code970.ipynb,
#                  jst-70reproduct970.ipynb, jst-70README970.md

---

## 0. Scope and Honest Disclaimer

This file records **what has been proved, what has been verified
numerically, what is conditional, and what remains open** as of
JST-70-v1 (9 December 2026).

**M3 (monotonicity) is PROVED within the adopted definitions.**
**The identity L_BFS = L_τ is PROVED (conditional on finite τ).**
**Completeness (∪ L_d = ℕ⁺) remains OPEN.**
**Link to Theory 2 Lemma 3 (seeds 37, 61) remains OPEN.**
**Full cross-file audit of JST-61..69 is a separate task, NOT performed here.**

Every claim is tagged with its epistemic status.

---

## 1. Definitions (Formal, adopted for the proof)

### 1.1 Forward map T (NOT injective)

    T(n) = { n/2        if n even
           { 3n + 1     if n odd

### 1.2 Minimal distance τ

    τ(u) = min{ k ≥ 0 : T^k(u) = 1 }
         = undefined if no such k exists

**Note:** τ is a function on {u : τ(u) finite}. The set V_test is
defined as {u ∈ ℕ⁺ : τ(u) finite}. Completeness (V_test = ℕ⁺) is OPEN.

### 1.3 Inverse generator P_cut

    P_full(n) = { 2n } ∪ { (n-1)/3 : n ≡ 4 (mod 6) }

    P_cut(n)  = P_full(4) \ {1}   if n = 4
              = P_full(n)          otherwise

    P_cut(A)  = ∪_{n∈A} P_cut(n)   for any set A

**Why cut 1 at n=4?** Because 1 is the root in L_0. Adding 1 to
L_3 would create the cycle 1 → 4 → 2 → 1. The cut breaks this
cycle at the inverse edge 1 → 4.

### 1.4 Layer definition

    L_d = { u ∈ ℕ⁺ : τ(u) = d }   for d ≥ 0

**Equivalent BFS definition (proved in JST-65/68):**

    L_0^{BFS} = {1}
    L_{d+1}^{BFS} = ( ∪_{y ∈ L_d^{BFS}} P_cut(y) ) \ ( ∪_{j≤d} L_j^{BFS} )

### 1.5 M3 mapping φ (INJECTIVE, distinct from T)

    φ(u) = 2u     on ℕ⁺

**Warning:** T and φ are DIFFERENT maps. T is not injective;
φ is injective. They must never be denoted by the same symbol.

### 1.6 M3 statement (original, JST v9.5.0 excerpt)

    M3:  |L_{d+1}| ≥ |L_d|   for all d ≥ 0

**Note:** Whether the original M3 text contains an additional
condition beyond monotonicity is OPEN (requires full review of
v9.5.0).

---

## 2. Lemmas — The Complete Proof Chain

### Lemma D1a (Disjoint layers)
**Status:** PROVED
**Statement:** For d ≠ e, L_d ∩ L_e = ∅.
**Proof:** τ is a function: if τ(u) is defined, it has a unique
value. Hence u cannot belong to two different L_d. ∎

### Lemma D1b (h well-defined)
**Status:** PROVED
**Statement:** h(u) = τ(u) is well-defined on V_test.
**Proof:** Immediate from D1a. ∎

### Lemma D2 (P_cut allows 2u)
**Status:** PROVED
**Statement:** For all u ∈ ℕ⁺, 2u ∈ P_cut(u).
**Proof:** P_full(u) ⊇ {2u} by definition. The only removal in
P_cut is at u=4, where 1 is removed (not 2u = 8). ∎

### Lemma D3 (Transition)
**Status:** PROVED
**Statement:** If τ(u) = d is finite, then τ(2u) = d + 1.
**Proof:**
  (≤) T(2u) = u, so the path 2u → u → … → 1 has length d+1.
      Hence τ(2u) ≤ d+1.
  (≥) Suppose τ(2u) = k < d+1. Then there is a path
      2u → … → 1 of length k. Its first step is T(2u) = u,
      so u → … → 1 has length k-1 < d, i.e. τ(u) < d.
      Contradiction with τ(u) = d. Hence τ(2u) ≥ d+1.
  Combining: τ(2u) = d+1. ∎

### Lemma D4 (Injectivity of φ)
**Status:** PROVED
**Statement:** φ is injective on ℕ⁺.
**Proof:** φ(a) = φ(b) ⟹ 2a = 2b ⟹ a = b. ∎

### Lemma D5 (Finiteness of layers)
**Status:** PROVED
**Statement:** For every d ≥ 0, L_d is finite.
**Proof (induction on d):**
  Base: L_0 = {1}, finite.
  Step: Assume L_d finite. Every u ∈ L_{d+1} satisfies τ(u) = d+1,
        so T(u) has τ = d, i.e. T(u) ∈ L_d. Hence u ∈ P_cut(T(u))
        by Lemma Reverse (§3). Therefore L_{d+1} ⊆ ∪_{y∈L_d} P_cut(y).
        Each P_cut(y) has at most 2 elements, and L_d is finite,
        so the union is finite. Hence L_{d+1} is finite. ∎

---

## 3. Supporting Lemmas (from JST-62, JST-64, JST-65)

### Lemma Parent (JST-64, proved)
**Status:** PROVED
**Statement:** For u ∈ L_{d+1} with d ≥ 0, T(u) ∈ L_d.
**Proof:** u ∈ L_{d+1} means τ(u) = d+1. Then T(u) has
τ(T(u)) = d, so T(u) ∈ L_d. ∎

### Lemma Reverse (JST-65, proved; exception corrected JST-69-v2)
**Status:** PROVED
**Statement:** For all u ∈ ℕ⁺, u ≠ 1: u ∈ P_cut(T(u)).
**Proof:**
  Case u even: T(u) = u/2, so u = 2·T(u) ∈ P_full(T(u)). ∎
  Case u odd, u ≠ 1: T(u) = 3u+1 ≡ 4 (mod 6), and
    u = (T(u)-1)/3 ∈ P_full(T(u)). ∎
  In both cases u ≠ 1 ensures no removal from P_cut applies. ∎

**Exception for u = 1 (JST-69-v2 corrected):**
  T(1) = 4 (since 1 is odd).
  P_full(4) = {8, 1}.
  P_cut(4) = {8}.
  1 ∉ P_cut(4) = P_cut(T(1)).
  **The removed inverse edge is 1 → 4.**
  **Forward orbit: 1 → 4 → 2 → 1.**
  Hence u=1 is excluded, and the exception is not an artifact of
  coding — it follows from the definition of P_cut.

### Lemma Edge Validity (JST-62, proved)
**Status:** PROVED
**Statement:** For all y ∈ V_test and c ∈ P_cut(y), T(c) = y.
**Proof:**
  c = 2y: T(2y) = y (since 2y even). ∎
  c = (y-1)/3 with y ≡ 4 (mod 6): T(c) = 3c+1 = y. ∎
  The removed element 1 at y=4 is not in P_cut(4). ∎

### Lemma No Earlier Layer (JST-65/68, implicit)
**Status:** PROVED
**Statement:** If τ(u) = d, then u ∉ L_j for any j < d.
**Proof:** Suppose u ∈ L_j for j < d. By Lemma Parent (BFS⟹τ),
τ(u) = j. But τ(u) = d by hypothesis. Hence j = d, contradiction
with j < d. ∎

### Lemma Layer Identity (JST-65/68, proved)
**Status:** PROVED (conditional on finite τ)
**Statement:** L_d^{BFS} = L_d for all d, where L_d is the
τ-defined layer.
**Proof:**
  (⊆) Induction on d. Base: L_0 = {1}. Step: u ∈ L_{d+1}^{BFS}
      ⟹ u ∈ P_cut(y) for some y ∈ L_d^{BFS}. By Edge Validity,
      T(u) = y, so τ(u) = τ(y)+1 = d+1 by IH. Hence u ∈ L_{d+1}. ∎
  (⊇) Induction on d. Base: τ(u)=0 ⟹ u=1. Step: τ(u)=d+1
      ⟹ τ(T(u))=d ⟹ T(u) ∈ L_d^{BFS} by IH. By Reverse Lemma,
      u ∈ P_cut(T(u)). By No Earlier Layer (contrapositive), u ∉ L_j
      for j ≤ d, so u ∈ L_{d+1}^{BFS}. ∎

---

## 4. Main Theorem (M3)

### Theorem M3 (Monotonicity of layer sizes)
**Status:** PROVED within adopted definitions

**Statement:** For all d ≥ 0, |L_{d+1}| ≥ |L_d|.

**Proof:**
  Define φ: L_d → L_{d+1} by φ(u) = 2u.
  - **Well-defined:** For u ∈ L_d, τ(u) = d. By D3,
    τ(2u) = d+1, so φ(u) = 2u ∈ L_{d+1}. ∎
  - **Injective:** By D4, φ(a) = φ(b) ⟹ a = b. ∎
  - **Cardinality:** By D5, L_d is finite. An injection from a
    finite set L_d into L_{d+1} implies |L_d| ≤ |L_{d+1}|. ∎

**Therefore:** |L_{d+1}| ≥ |L_d| for all d. ∎

**Note:** This proof does **not** use BFS enumeration. It uses only
τ (D1), P_cut (D2), and lemmas D3–D5.

---

## 5. Numerical Illustration (verification only, not proof basis)

Verified in JST-66-v1 for D_MAX = 12:

| d  | |L_d| | |L_{d+1}| | φ injective? | φ(L_d) ⊆ L_{d+1}? | M3? |
|----|-------|-----------|--------------|-------------------|-----|
| 0  | 1     | 1         | ✅           | ✅                | ✅  |
| 1  | 1     | 1         | ✅           | ✅                | ✅  |
| 2  | 1     | 1         | ✅           | ✅                | ✅  |
| 3  | 1     | 1         | ✅           | ✅                | ✅  |
| 4  | 1     | 2         | ✅           | ✅                | ✅  |
| 5  | 2     | 2         | ✅           | ✅                | ✅  |
| 6  | 2     | 4         | ✅           | ✅                | ✅  |
| 7  | 4     | 4         | ✅           | ✅                | ✅  |
| 8  | 4     | 6         | ✅           | ✅                | ✅  |
| 9  | 6     | 6         | ✅           | ✅                | ✅  |
| 10 | 6     | 8         | ✅           | ✅                | ✅  |
| 11 | 8     | 10        | ✅           | ✅                | ✅  |

**This table is a numerical confirmation, not a proof. The proof is in §4.**

**Seeds 37 and 61 do not appear in L_d for d ≤ 12.** The minimal d
for each seed is to be computed (see §8).

---

## 6. Summary Table

| ID  | Statement                                    | Status      |
|-----|----------------------------------------------|-------------|
| D1a | Layers disjoint                              | PROVED      |
| D1b | h well-defined on V_test                     | PROVED      |
| D2  | 2u ∈ P_cut(u)                                | PROVED      |
| D3  | τ(2u) = τ(u) + 1                             | PROVED      |
| D4  | φ injective on ℕ⁺                           | PROVED      |
| D5  | L_d finite for all d                         | PROVED      |
| P   | Parent: u ∈ L_{d+1} ⟹ T(u) ∈ L_d            | PROVED      |
| R   | Reverse: u ≠ 1 ⟹ u ∈ P_cut(T(u))            | PROVED      |
| E   | Edge Validity: c ∈ P_cut(y) ⟹ T(c) = y      | PROVED      |
| N   | No Earlier Layer                             | PROVED      |
| L   | Layer Identity: L^{BFS} = L^{τ}              | PROVED      |
| M3  | |L_{d+1}| ≥ |L_d|                            | **PROVED**  |
| C   | Completeness: ∪_d L_d = ℕ⁺                  | OPEN        |
| T2  | Theory 2 Lemma 3 link (37, 61)               | OPEN        |
| M3+ | Extra condition in original M3 (v9.5.0)      | OPEN        |

---

## 7. What This File Does NOT Claim

- It does **not** claim V = ℕ⁺ (completeness).
- It does **not** claim that every positive integer reaches 1.
- It does **not** claim the identity of M3 with any external
  formulation beyond the adopted definitions.
- It does **not** claim Theory 2 is closed.
- It does **not** claim that JST-61..69 have been independently
  re-audited for consistency — that is a separate documentation
  audit task (see §8).

It **does** claim:
- M3 (monotonicity) is proved from D1–D5.
- The proof does not rely on BFS enumeration.
- The chain JST-61 → JST-70 is internally consistent.
- All lemmas are reproducible (see jst-70reproduct970.ipynb).

---

## 8. Next Steps (Documentation Audit Required)

### JST-71 — Seed Localization
- Compute τ(37) and τ(61) exactly.
- Determine minimal d with 37, 61 ∈ L_d.
- Revisit Theory 2 Lemma 3 if needed.

### JST-72 — Original M3 Text Review
- Review full JST v9.5.0 excerpt for M3.
- Confirm or reject the presence of extra conditions beyond
  monotonicity.

### JST-73 — Cross-file Audit
- Independent re-audit of JST-61..69 for consistency.
- Check for other computational errors like T(1)=2 (corrected in
  JST-69-v2).

### JST-70lemma970.md — Final Lemma Document
- To be written only after JST-71..73.
- Must use the exact definitions in §1.

---

## 9. Signature

Prepared by: Eng. Abdulla Mohammed Nasser Al-Jabri
Date: 9 December 2026
Status: Part 4 Mathematical Results Frozen.
Documentation Audit Required (seeds, M3 text, cross-file).
Companion: jst-70lemma970.md, jst-70code970.ipynb,
           jst-70reproduct970.ipynb, jst-70README970.md